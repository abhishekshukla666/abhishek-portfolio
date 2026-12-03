---
title: "How SwiftUI Works Out What Changed: Diffing, Explained Simply"
date: 2026-12-03T00:00:00+05:30
draft: false
tags: ["Swift", "SwiftUI", "Diffing", "Internals"]
categories: ["SwiftUI"]
keyPoints:
  - "When state changes, SwiftUI compares the old and new `body` and changes only what differs on screen. That comparison is called diffing."
  - "SwiftUI uses the view's static type to tell \"this text changed\" apart from \"this view was replaced\" — no ids needed for most views."
  - "Only four things can change the shape of the view tree: an `if`/`else` switching branch, an `if` appearing or disappearing, `ForEach` data changing, and `AnyView` getting a new type."
  - "You can never add or remove a modifier, or move a view to another parent, at runtime: the type fixes the structure."
  - "`ForEach` is the exception: its data isn't in the type, so it needs identifiers to tell insertions from changes."
  - "A `List` can stay lazy only when each row's type tells it how many rows it makes; an `if` in a row's body forces SwiftUI to evaluate every row up front."
ShowReadingTime: true
ShowToc: true
TocOpen: false
---

Every time a `@State` value changes, SwiftUI builds a brand-new description of your screen. It
then has to answer one question: **what actually changed?** Which views are new, which are gone,
and which just need a new value. That process is called **diffing**, and the way SwiftUI does it
explains a lot of SwiftUI's behaviour — including why `if` and a ternary can behave differently.

This post walks through it step by step, in plain words, with a tiny Swift model you can run in a
playground.

> SwiftUI is closed source, so nobody outside Apple can see its real code. What follows is a model
> that matches how SwiftUI behaves. It is based on Rens Breur's excellent investigation,
> [SwiftUI's diffing algorithm](https://rensbr.eu/blog/swiftui-diffing/), written while building
> SwiftTUI, a SwiftUI-style framework for the terminal.

---

## 1. Why a declarative framework needs diffing

In UIKit you change the screen yourself: `label.text = "Hi"`, `stackView.addArrangedSubview(…)`.
In SwiftUI you only change **state**, and SwiftUI rebuilds the description of the UI from it.

The obvious approach — throw away the old screen and draw the new one — doesn't work, for three
reasons:

1. **Child views have their own state.** A text field's cursor or a toggle's `@State` must survive
   when its parent redraws. SwiftUI needs to know whether a child is the *same* view as before
   (keep its state) or a *new* one (create fresh state).
2. **Containers need to know what changed.** A `VStack` re-lays-out its children; a `List` only
   cares about rows that are on screen. Both need to be told "row 3 was inserted", not "here is a
   whole new list".
3. **Animations need it.** To animate a view in or out, SwiftUI has to know that it was inserted or
   removed.

So SwiftUI compares the old description with the new one and works out the smallest set of changes.

## 2. The hard part: changes can be ambiguous

Suppose a list shows two labels, and after a state change it shows two different ones:

```text
Before:  "Apple"   "Banana"
After:   "Banana"  "Cherry"
```

What happened? There are two equally valid stories:

- **Story A:** "Apple" was removed from the top, and "Cherry" was added at the bottom.
- **Story B:** Nothing was added or removed — the first label's text changed to "Banana", and the
  second label's text changed to "Cherry".

The screen ends up the same, but the stories are very different. In story A, the "Banana" row keeps
its state and animates upward; in story B, both rows keep their state and just update their text.

Frameworks solve this in two usual ways: always prefer one kind of change, or ask you to give every
element an **id** (React's `key`) and then run an algorithm that finds the shortest list of
inserts and removals — an *edit script*, such as the Myers algorithm.

**SwiftUI usually needs neither.** For almost every view, the Swift type system already removes the
ambiguity.

## 3. One "view" can mean zero, one or many things on screen

Apple describes a view as "a part of your app's user interface". That's true for `Text` or `Color`,
but it hides something important:

- `ForEach` is one view that can put **hundreds** of rows on screen.
- `EmptyView` is a view that puts **nothing** on screen. A `List` containing only `EmptyView` has no
  cells.
- A view built with `@ViewBuilder` and an `if` puts **one thing or nothing** on screen, depending on
  the condition.

So it helps to separate two ideas: a **view** (the Swift value you write) and the **items** it
produces for its container — rows in a `List`, children in a `VStack`. A view can produce zero, one
or many items.

## 4. Composed views and primitive views

`View` is a protocol with one requirement — a `body` that is itself a view:

```swift
protocol View {
    associatedtype Body: View
    var body: Body { get }
}
```

That can't go on forever. At the bottom there must be views that are *not* made of other views:

- **Composed views** are the ones we write: `struct ProfileCard: View { var body: some View {…} }`.
  They have state and turn it into another view.
- **Primitive views** are SwiftUI's building blocks: `Text`, `Color`, `VStack`, `ForEach`,
  `TupleView`, modifiers… Their `body` type is `Never` — calling it would crash — and their real
  logic is hidden inside SwiftUI.

Diffing **starts** at a composed view: some state it depends on changed, so SwiftUI calls its `body`
again and now has an old body and a new body. Importantly, **both have exactly the same type** —
`some View` is one fixed type per view.

Diffing also **stops** at composed views. If the new body contains a child composed view whose
stored properties are equal to last time, SwiftUI skips calling that child's `body` entirely. This
is why splitting a big view into small ones makes updates cheaper.

So the real comparing happens between **primitive views**.

## 5. Four kinds of primitive views

When it comes to diffing, every primitive view falls into one of four groups:

| Kind | What it does with items | Examples |
| --- | --- | --- |
| **Leaf views** | Produce exactly one item | `Text`, `Image`, `Color`, shapes, `Button`, `Toggle` |
| **Structural views** | Combine other views' items; add none of their own | `TupleView`, `_ConditionalContent`, `Optional`, `Group`, `ForEach`, `EmptyView`, `AnyView` |
| **Containers** | Take another view's items and lay them out (or show them lazily) | `VStack`, `HStack`, `ZStack`, `List`, `LazyVStack` |
| **Modifiers** | Apply an effect to *each* item of the view they wrap | `.padding`, `.border`, `.frame`, `.foregroundStyle` (all `ModifiedContent`) |

`@ViewBuilder` creates the structural views for you:

- several lines in a row → a `TupleView`,
- an `if` without `else` → an `Optional` view (present or `nil`),
- an `if` with `else` → a `_ConditionalContent` with a *true* and a *false* branch.

Two details worth knowing:

- A container counts as **one item** to whatever is above it. A `VStack` with ten texts inside is
  still one child of its parent.
- A modifier works **per item**. `.border(.red)` on a `Group` of three texts gives you three
  bordered texts, not one border around the group.

## 6. The view graph: what SwiftUI keeps at runtime

Your `View` structs are thrown away and rebuilt all the time. To keep state alive, SwiftUI keeps a
long-lived structure — call it the **view graph** — with one node per view. Nodes hold the view's
state and point to the latest view value.

Take this view:

```swift
struct SecretView: View {
    @State private var revealed = false

    var body: some View {
        VStack {
            Group {
                Button("Reveal") { revealed.toggle() }
                if revealed {
                    Text("The cake is in the fridge")
                } else {
                    Color.gray
                }
            }
            .padding()
        }
    }
}
```

Its view graph looks roughly like this:

```text
SecretView                         (composed — holds @State revealed)
└── VStack                         (container)
    └── ModifiedContent .padding   (modifier)
        └── Group                  (structural)
            └── TupleView          (structural)
                ├── Button         (leaf)
                └── _ConditionalContent   (structural)
                    └── Color      (leaf)   ← becomes Text when revealed
```

It mirrors the view structs closely, with two differences: a composed view gets a child node for its
`body`, and views inside a lazy container may not have nodes yet if they were never needed.

> `.overlay` and `.background` are special: the overlaid view gets **separate state for every item**
> it is attached to, so their nodes grow one child per item.

## 7. The only four ways the graph can change shape

Because the types are fixed, the graph's shape can only change in four places:

1. **An `if`/`else` switches branch.** `_ConditionalContent` drops the subtree of the old branch and
   builds the subtree of the new one. *(This is what happens in `SecretView`.)*
2. **An `if` without `else` turns on or off.** The `Optional` view gains or loses its subtree.
3. **`ForEach` data changes.** Rows are inserted or removed. The row *type* never changes.
4. **`AnyView` wraps a different type.** The old content is removed and the new content inserted.

Everything else is fixed for the life of the view. That gives two rules you have probably bumped into:

- **You can't add or remove a modifier at runtime.** `Text("Hi").bold()` and `Text("Hi")` are
  different types. To turn bold on and off, keep one modifier and change its value:
  `.fontWeight(isBold ? .bold : .regular)`.
- **You can't move a view to a different parent** and have SwiftUI treat it as the same view. It
  will be removed in one place and inserted in the other, losing its state.

## 8. The layout tree is a simpler picture

The view graph says *what views exist*. Layout needs a different, simpler picture: *what items each
container holds*. For `SecretView`:

```text
VStack
├── Button  + padding
└── Color   + padding      (or Text + padding)
```

Notice what disappeared:

- **Structural views vanish.** `Group`, `TupleView` and `_ConditionalContent` produce no items of
  their own, so layout never sees them.
- **Modifiers move down.** In the view graph, `.padding` wraps the whole `Group`; in layout, padding
  is applied to *each* item separately.

Also, being in the layout tree doesn't mean getting a `UIView`. A `VStack` positions its children,
but SwiftUI may not create any `UIView` or `CALayer` for the stack itself.

## 9. Build a tiny diffing engine

Here is a small model of the idea that you can paste into a playground. Each view can list its
**items**, and can **compare itself with a new value of the same type** and report what changed. An
`offset` says where this view's first item sits inside its container.

```swift
protocol MiniView {
    var items: [String] { get }
    func diff(to new: Self, at offset: Int)
}
```

A **leaf** view has one item. It either changed or it didn't:

```swift
struct Label: MiniView {
    let text: String
    var items: [String] { [text] }

    func diff(to new: Label, at offset: Int) {
        if text != new.text { print("item \(offset): text changed to \"\(new.text)\"") }
    }
}
```

A **pair** of views (like a two-line `TupleView`) has no state of its own; only its children can
change. The second child starts after however many items the first one has:

```swift
struct Pair<A: MiniView, B: MiniView>: MiniView {
    let first: A
    let second: B
    var items: [String] { first.items + second.items }

    func diff(to new: Pair, at offset: Int) {
        first.diff(to: new.first, at: offset)
        second.diff(to: new.second, at: offset + first.items.count)
    }
}
```

So is a pair's size 2? Not necessarily. `Pair<Label, Label>` makes 2 items, but
`Pair<Pair<Label, Label>, Label>` makes 3. Size comes from the whole type.

An **if/else** view (like `_ConditionalContent`) is where things can be inserted and removed. If the
same branch is showing, only the child can have changed. If the branch flipped, the old content is
removed and the new content inserted:

```swift
enum Either<T: MiniView, F: MiniView>: MiniView {
    case whenTrue(T)
    case whenFalse(F)

    var items: [String] {
        switch self {
        case .whenTrue(let v): v.items
        case .whenFalse(let v): v.items
        }
    }

    func diff(to new: Either, at offset: Int) {
        switch (self, new) {
        case let (.whenTrue(old), .whenTrue(next)):   old.diff(to: next, at: offset)
        case let (.whenFalse(old), .whenFalse(next)): old.diff(to: next, at: offset)
        default:
            for i in items.indices     { print("item \(offset + i): removed") }
            for i in new.items.indices { print("item \(offset + i): inserted") }
        }
    }
}
```

### The experiment: `if`/`else` versus a ternary

Version 1 uses an `if`/`else`, so the second line is an `Either`:

```swift
func withIf(_ flag: Bool) -> Pair<Label, Either<Label, Label>> {
    Pair(first: Label(text: "Fruit:"),
         second: flag ? .whenTrue(Label(text: "Apple")) : .whenFalse(Label(text: "Banana")))
}

withIf(true).diff(to: withIf(false), at: 0)
// item 1: removed
// item 1: inserted
```

Version 2 uses one label with a ternary inside it:

```swift
func withTernary(_ flag: Bool) -> Pair<Label, Label> {
    Pair(first: Label(text: "Fruit:"), second: Label(text: flag ? "Apple" : "Banana"))
}

withTernary(true).diff(to: withTernary(false), at: 0)
// item 1: text changed to "Banana"
```

Same screen, different answers — and **no ambiguity in either case**. This is exactly the
"Apple/Banana" puzzle from section 2. The *type* tells the engine which story is true: in version 1
the label was replaced (its state is reset, and it animates out and in); in version 2 it's the same
label with new text (state kept, the text change animates in place).

That's why, in real SwiftUI:

```swift
// Replaces the view when the flag flips:
if isError { Text(message).foregroundStyle(.red) } else { Text(message) }

// Keeps the same view and changes only the colour:
Text(message).foregroundStyle(isError ? .red : .primary)
```

## 10. Turning "what changed" into real updates

The model above only prints what changed. Real SwiftUI also has to *act* on it:

- When a subtree is inserted or removed, it creates or destroys the matching **view graph nodes** —
  and with them, the views' `@State`.
- Each node knows its **container**, so it can tell the container "items 3–4 were removed" using the
  offsets, much like the model computes them. A `List` can turn that straight into
  `UITableView` row insertions and deletions.
- Leaf nodes keep hold of their on-screen item, so when only a `Text`'s string changes, that one item
  is updated in place. When a modifier's value changes, every item under it is updated.

## 11. The exception: `ForEach`

Everything so far worked because the structure was in the **type**. `ForEach` breaks that: its data
is an array, and arrays don't put their contents in the type. When the data goes from
`["Apple", "Banana"]` to `["Banana", "Cherry"]`, the type can't tell us which story is true.

That's exactly why `ForEach` requires `Identifiable` data or an `id:` key path. With ids, SwiftUI can
work out real insertions and removals with an edit-script algorithm. Swift even ships one:
`newArray.difference(from: oldArray)` returns a `CollectionDifference` of inserts and removals.

This also explains the classic bugs:

- `ForEach(items.indices, id: \.self)` uses **positions** as ids. Delete the first row and every row
  below it looks "changed", not moved — state and animations end up on the wrong rows.
- Making a new `UUID()` each time the data is built gives every row a **new** id on every update, so
  SwiftUI thinks all rows were removed and inserted.

Use ids that belong to the data itself and stay stable.

## 12. Laziness: why an `if` can make a `List` slow

A `List` is lazy: it only builds rows that are on screen or about to be. But under the hood it still
behaves like a table view, which must know **how many rows** there are and **where** changes happen.
How can it count rows without building them?

From the types, most of the time:

- A row whose body is `Text` always makes **1** item.
- A row whose body is a `TupleView` of a `Text`, a `Text` and a `Button` always makes **3**.

That size is known from the **type alone**, so SwiftUI can count rows without calling any `body`.

But a row whose body has an `if` without `else` — an `Optional` — makes **0 or 1** items depending on
the data. The type can't say which, so SwiftUI has to call that row's `body` to find out.

You can see the effect in practice:

```swift
List {
    ForEach(0..<1_000, id: \.self) { i in
        Row(index: i)
    }
}
```

- If `Row`'s body has a **fixed size** (say, just an `HStack`), SwiftUI calls `body` only for rows
  coming onto the screen.
- If `Row`'s body starts with `if i.isMultiple(of: 2) { … }` at the top level, SwiftUI calls **all
  1,000 bodies** up front to count the items.

The fix is to keep the top level of a row's body fixed — wrap conditional content inside a container
such as an `HStack` or `VStack`, so the row always counts as one item.

## 13. What this means for your code

- **Same view, different value? Use a ternary or a modifier's value, not `if`/`else`.** It keeps
  identity, state and smooth animations.
- **Use `if`/`else` when the content is genuinely different** — and expect the old view's state to
  reset.
- **Don't add and remove modifiers;** change their values instead.
- **Avoid `AnyView`.** Every time its wrapped type changes, the whole subtree is torn down and rebuilt,
  and SwiftUI loses the type information it uses to diff cheaply.
- **Give `ForEach` stable ids that come from your data,** never positions or fresh `UUID()`s.
- **Keep rows in big lists statically sized** — put conditionals inside a container, not at the top
  of the row's body.
- **Split large views into smaller ones.** Diffing stops at any child view whose inputs haven't
  changed.

## Further reading

- Rens Breur, [SwiftUI's diffing algorithm](https://rensbr.eu/blog/swiftui-diffing/) — the
  investigation this post is based on, and his SwiftTUI project, which implements these ideas.
- [SwiftUI questions: state, identity and rendering](/notes/swiftui/#questions)
- [Understanding Opaque Types in Swift and SwiftUI]({{< relref "swift-opaque-type.md" >}})
