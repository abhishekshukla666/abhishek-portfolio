---
title: "SwiftUI questions"
topic: swiftui
build:
  render: never
  list: never
---

From the basics to how SwiftUI works underneath. Read the question, answer it out loud, then open the answer.

## State and ownership

{{< qa q="Why are SwiftUI views structs rather than classes?" level="Junior" >}}
A SwiftUI view is a lightweight **description** of UI, not the UI itself. Structs are cheap to
create and compare, so SwiftUI can rebuild the description whenever data changes and diff it against
the previous one.

The real, long-lived things — the rendered views, `@State` storage, animations — live inside
SwiftUI's own graph, keyed by each view's identity. That is why a view struct can be thrown away and
recreated many times a second without losing its state.
{{< /qa >}}

{{< qa q="What is the difference between `@State` and `@Binding`?" level="Junior" >}}
`@State` **owns** a value: SwiftUI stores it outside the struct and keeps it for as long as the view
keeps its identity. `@Binding` **borrows** a value someone else owns: it reads and writes through to
the owner's storage.

```swift
struct Settings: View {
    @State private var isOn = false          // owner
    var body: some View { Row(isOn: $isOn) } // pass a binding down
}

struct Row: View {
    @Binding var isOn: Bool                  // borrower
    var body: some View { Toggle("Alerts", isOn: $isOn) }
}
```

Keep `@State` private: it is meant to be initialised and owned by the view itself.
{{< /qa >}}

{{< qa q="When do you use `@StateObject` and when `@ObservedObject`?" level="Mid" >}}
It comes down to **who creates the object**.

- `@StateObject` — the view creates and owns the object. SwiftUI makes it once and keeps it alive
  across re-renders.
- `@ObservedObject` — the object is created elsewhere and passed in; the view only watches it.

The classic bug is creating an object with `@ObservedObject`:

```swift
@ObservedObject var model = ProfileModel()   // recreated every time the parent re-renders
```

Each time the parent's `body` runs, a new `ProfileModel` is made and its state is lost. With
`@StateObject` it is created once.
{{< /qa >}}

{{< qa q="What is the difference between `@Observable` and `ObservableObject` in SwiftUI?" level="Senior" >}}
Both let SwiftUI views react to changes in a reference-type model. The difference is **how precisely**
SwiftUI knows what changed.

**`ObservableObject` (Combine, iOS 13+)** — the object has one publisher, `objectWillChange`.
Each `@Published` property sends on it just before it changes. A view that observes the object
(`@StateObject`, `@ObservedObject`, `@EnvironmentObject`) subscribes to that single publisher, so
**any** published change invalidates **every** observing view — even views that never read the property
that changed.

```swift
final class ProfileModel: ObservableObject {
    @Published var name = "Abhishek"
    @Published var unreadCount = 0
}

struct NameLabel: View {
    @ObservedObject var model: ProfileModel
    var body: some View { Text(model.name) }   // re-runs when unreadCount changes too
}
```

**`@Observable` (Observation framework, iOS 17+)** — the macro rewrites each stored property so that
reads and writes go through an `ObservationRegistrar`. SwiftUI runs `body` inside
`withObservationTracking`, which records exactly which properties were **read**. Only a later write to
one of *those* properties invalidates the view.

```swift
@Observable
final class ProfileModel {
    var name = "Abhishek"
    var unreadCount = 0
}

struct NameLabel: View {
    let model: ProfileModel
    var body: some View { Text(model.name) }   // ignores unreadCount changes
}
```

| | `ObservableObject` | `@Observable` |
| --- | --- | --- |
| Granularity | Whole object | Per property read in `body` |
| Marking properties | `@Published` on each | Automatic; opt out with `@ObservationIgnored` |
| Owning it in a view | `@StateObject` | `@State` |
| Passing it down | `@ObservedObject` | Plain `let` (`@Bindable` when you need `$bindings`) |
| Environment | `.environmentObject` / `@EnvironmentObject` | `.environment(model)` / `@Environment(Model.self)` |
| Nested models, arrays of models | Changes inside don't propagate | Tracked, as long as they are `@Observable` too |
| Availability | iOS 13+ | iOS 17+ |

**When to choose which:** use `@Observable` for new code on iOS 17+. Keep `ObservableObject` when you
support older versions or rely on Combine pipelines built from `$property` publishers.
{{< /qa >}}

{{< qa q="What happens when you update a `@Published` property in a view model?" level="Senior" >}}
Step by step, for `model.unreadCount = 5`:

1. **`willSet` fires.** `@Published` is a property wrapper. Before the new value is stored, it calls
   `objectWillChange.send()` on the enclosing `ObservableObject` (the publisher is synthesised for
   you).
2. **`$unreadCount` emits, then the value is stored.** The property's own publisher also fires
   before the store, which is why a `sink` that reads `model.unreadCount` instead of the value it
   receives still sees the old number.
3. **SwiftUI marks views dirty.** Every view subscribed to `objectWillChange` is marked as needing an
   update. Nothing is redrawn yet.
4. **Changes coalesce.** Several changes in the same run-loop turn produce **one** update, not one per
   property.
5. **`body` re-runs.** On the next render pass, SwiftUI calls `body` on each invalidated view, builds the
   new view description, diffs it against the old one, and updates only what differs on screen.

```swift
@MainActor
final class InboxModel: ObservableObject {
    @Published var unreadCount = 0
}

// objectWillChange fires before the store:
// model.objectWillChange.sink { print("will change; still \(model.unreadCount)") }
// prints the OLD value — SwiftUI reads the new one later, when it re-runs body.

struct InboxView: View {
    @StateObject private var model = InboxModel()
    var body: some View {
        let _ = Self._printChanges()          // logs "InboxView: _model changed."
        Button("Unread: \(model.unreadCount)") { model.unreadCount += 1 }
    }
}
```

Things that follow from this:

- **Why "will" change?** SwiftUI is told before the change so it can capture the old state for
  animations and diffing.
- **Main thread only.** Publishing from a background thread triggers the runtime warning
  *"Publishing changes from background threads is not allowed"*. Mark the view model `@MainActor`.
- **Don't publish inside `body`.** Changing a `@Published` value while a view is updating triggers
  *"Modifying state during view update"* and can loop.
- **Cost:** every observing view re-runs `body`, whichever property changed — the reason
  `@Observable` exists.
{{< /qa >}}

## Identity and rendering

{{< qa q="What is a view's identity, and why does it matter?" level="Senior" >}}
Identity is how SwiftUI knows that the view it sees now is "the same" view it saw before. It has two
kinds:

- **Structural identity** — the view's type and position in the view tree.
- **Explicit identity** — an id you give it: `.id(_:)`, or the ids in a `ForEach`.

State, animations and transitions are tied to identity. If identity changes, SwiftUI treats the view
as new: its `@State` is reset and an insertion/removal transition runs. That is why unstable
`ForEach` ids (such as indices or `UUID()` created on the fly) cause flicker and lost state, and why
`.id(someValue)` is a deliberate way to reset a view.
{{< /qa >}}

{{< qa q="Why can `if` / `else` around two views behave differently from a ternary inside one modifier?" level="Senior" >}}
An `if`/`else` produces two **different** views in the tree (`_ConditionalContent`), so toggling the
condition destroys one and inserts the other: state resets and it animates as a removal and an
insertion.

```swift
// Two identities: the text is replaced, not changed
if isError { Text(message).foregroundStyle(.red) }
else       { Text(message).foregroundStyle(.primary) }

// One identity: only the colour changes, and it animates smoothly
Text(message).foregroundStyle(isError ? .red : .primary)
```

Use branches when the content is genuinely different; use a ternary when only a value differs.
{{< /qa >}}

{{< qa q="When does SwiftUI re-run a view's `body`?" level="Mid" >}}
When something the view **depends on** changes: its own `@State`, a binding, an observed property it
read, an environment value it reads, or the inputs its parent passes in.

Ways to keep that cheap:

- Keep `body` fast and side-effect free — it can run often.
- Split large views so that a change only invalidates the small subview that reads it.
- Pass subviews only the values they need, not a whole model.
- With `ObservableObject`, prefer `@Observable`, which narrows updates to the properties read.
{{< /qa >}}

{{< qa q="How does a `@State` change redraw a SwiftUI view? Explain with an example." level="Senior" >}}
A SwiftUI view struct is a short-lived description. `@State` storage does **not** live inside it:
SwiftUI keeps it in its own graph, keyed by the view's **identity**. The struct only holds a handle to
that storage.

```swift
struct CounterScreen: View {
    @State private var count = 0
    @State private var note = ""

    var body: some View {
        let _ = Self._printChanges()
        VStack {
            Text("Count: \(count)")
            Button("Add") { count += 1 }
            Footer(title: "Tap to count")      // doesn't depend on count
        }
    }
}

struct Footer: View {
    let title: String
    var body: some View {
        let _ = Self._printChanges()
        Text(title).font(.footnote)
    }
}
```

What happens when you tap **Add**:

1. **First appearance.** SwiftUI creates storage for `count` and `note` with their initial values. On
   later re-creations of `CounterScreen`, the `= 0` is ignored — the stored value wins.
2. **Dependency recorded.** While `body` ran, SwiftUI recorded that it **read** `count`. It never read
   `note`.
3. **The write.** `count += 1` writes to SwiftUI's storage, not the struct.
4. **Invalidation.** SwiftUI marks every view that read `count` — here only `CounterScreen` — as needing
   an update, and schedules one for the next frame.
5. **`body` re-runs.** `CounterScreen.body` produces a new description: a `Text` with a new string, the
   same `Button`, a `Footer` with the same `title`.
6. **Diff.** SwiftUI compares it with the previous description. `Footer`'s input (`title`) is
   unchanged, so **its `body` is not called again**. Only the `Text` string changed.
7. **Render.** SwiftUI updates just that text on screen. With `withAnimation { count += 1 }`, the change
   happens inside an animated transaction instead.

The console shows `CounterScreen: _count changed.` and nothing from `Footer`. And because `body` never
reads `note`, changing `note` would not re-run `body` at all.
{{< /qa >}}

{{< qa q="How do you stop a view's `body` re-running on every property update? Explain with an example." level="Senior" >}}
Start by **measuring**: add `let _ = Self._printChanges()` at the top of `body` to log what triggered
each update. Then apply these, roughly in order of impact.

**1. Use `@Observable` instead of `ObservableObject` (iOS 17+).** Views then update only for the
properties they read.

**2. Split large views, and give each subview only what it needs.** This is the most important habit.
SwiftUI skips a child's `body` when the child's inputs are equal to last time.

```swift
// Before: every model change re-runs this whole body, including the expensive chart.
struct DashboardView: View {
    @ObservedObject var model: DashboardModel        // has `title`, `points`, `lastSynced`
    var body: some View {
        VStack {
            Text(model.title)
            ExpensiveChart(points: model.points)
            Text("Synced \(model.lastSynced.formatted())")   // changes every few seconds
        }
    }
}

// After: the frequently changing value is read in its own small view,
// and the chart receives only its points.
struct DashboardView: View {
    @ObservedObject var model: DashboardModel
    var body: some View {
        VStack {
            Text(model.title)
            ChartSection(points: model.points)
            SyncStatus(model: model)
        }
    }
}

struct ChartSection: View, Equatable {
    let points: [Double]
    var body: some View { ExpensiveChart(points: points) }
}

struct SyncStatus: View {
    @ObservedObject var model: DashboardModel
    var body: some View { Text("Synced \(model.lastSynced.formatted())") }
}
```

With `ObservableObject`, `DashboardView` still re-runs when `lastSynced` changes — but its `body` is now
cheap, and `ChartSection` is skipped because its `points` are equal. With `@Observable`,
`DashboardView` would not re-run for `lastSynced` at all, because only `SyncStatus` reads it.

**3. Make comparisons cheap and explicit.** Conforming a view to `Equatable` (and, where needed,
applying `.equatable()`) lets SwiftUI use your `==` to decide whether the inputs changed — useful when
inputs include closures or reference types it can't compare.

**4. Pass values, not whole models.** A child that takes `model: Model` depends on the whole object; a
child that takes `title: String` only depends on the title.

**5. Don't read what you don't render.** Each value read in `body` is a dependency. Read timers,
scroll offsets and similar fast-changing values in the smallest view that displays them.

**6. Keep `body` cheap and avoid `AnyView`.** Sorting, filtering and formatting belong in the model or
in cached values, not in `body`. `AnyView` erases types and weakens SwiftUI's diffing.

**7. With Combine, publish less.** Split one large `ObservableObject` into smaller ones, or use
`.removeDuplicates()` before assigning to a `@Published` property, so equal values don't trigger
updates.
{{< /qa >}}

{{< qa q="Why is `AnyView` usually a bad idea?" level="Mid" >}}
`AnyView` erases the view's type, and SwiftUI relies on types to tell views apart. With `AnyView` it
can no longer diff efficiently, so it may rebuild more than necessary and lose identity across
updates.

Return `some View` with `@ViewBuilder`, use `Group`, or make the container generic over its content
instead. Reach for `AnyView` only for truly heterogeneous collections, where nothing else fits.
{{< /qa >}}

## Lifecycle, environment and interop

{{< qa q="When do you use `.task` instead of `.onAppear`?" level="Mid" >}}
Use `.task` for async work. It starts when the view appears and is **cancelled automatically when the
view disappears**. `.task(id:)` also cancels and restarts the work whenever the id changes — ideal for
reloading when a selection or search query changes.

A `Task { }` started in `onAppear` is unstructured: nothing cancels it, so it can finish after the
screen is gone and write stale results.
{{< /qa >}}

{{< qa q="What is the difference between `@Environment` and `@EnvironmentObject`?" level="Mid" >}}
`@Environment(\.key)` reads values SwiftUI or you put in the environment with keys — colour scheme,
locale, dismiss actions, your own `EnvironmentKey`s. Every key has a default value.

`@EnvironmentObject` reads an `ObservableObject` injected with `.environmentObject(_:)` by type. It
has no default, so a missing object **crashes at runtime**, often only on a screen you didn't test.

With `@Observable`, inject the object with `.environment(model)` and read it with
`@Environment(Model.self)`.
{{< /qa >}}

{{< qa q="How do you use a UIKit view inside SwiftUI?" level="Mid" >}}
Wrap it in a `UIViewRepresentable` (or `UIViewControllerRepresentable`):

- `makeUIView(context:)` creates the view once.
- `updateUIView(_:context:)` pushes new SwiftUI state into it on every update — keep it idempotent.
- A `Coordinator` (from `makeCoordinator()`) acts as the delegate or target and sends changes back
  through bindings.

```swift
struct SearchField: UIViewRepresentable {
    @Binding var text: String

    func makeUIView(context: Context) -> UISearchBar {
        let bar = UISearchBar()
        bar.delegate = context.coordinator
        return bar
    }
    func updateUIView(_ bar: UISearchBar, context: Context) { bar.text = text }
    func makeCoordinator() -> Coordinator { Coordinator(text: $text) }

    final class Coordinator: NSObject, UISearchBarDelegate {
        var text: Binding<String>
        init(text: Binding<String>) { self.text = text }
        func searchBar(_ bar: UISearchBar, textDidChange new: String) { text.wrappedValue = new }
    }
}
```
{{< /qa >}}

{{< qa q="How does `NavigationStack` support programmatic navigation?" level="Mid" >}}
`NavigationStack(path:)` binds the stack to a collection of values. Pushing is appending a value;
popping to root is emptying the path. `navigationDestination(for:)` maps each value type to the
screen it shows.

```swift
@State private var path: [Recipe] = []

NavigationStack(path: $path) {
    RecipeList(onSelect: { path.append($0) })
        .navigationDestination(for: Recipe.self) { RecipeDetail(recipe: $0) }
}
// Deep link: path = [dessert, cake]; back to root: path.removeAll()
```

Because the path is plain data, it can be restored, deep-linked and tested without the UI.
{{< /qa >}}
