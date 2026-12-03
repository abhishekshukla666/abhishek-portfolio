---
title: "Swift Concurrency questions"
topic: swift-concurrency
build:
  render: never
  list: never
---

From the basics to senior-level depth. Read the question, answer it out loud, then open the answer.

## Tasks and structured concurrency

{{< qa q="What is the difference between structured and unstructured concurrency?" level="Mid" >}}
In **structured** concurrency, a child task's lifetime is bound to the scope that created it. `async let` and task groups are structured: the parent cannot return until every child has finished, cancelling the parent cancels the children, and errors propagate up.

An **unstructured** task — `Task { }` or `Task.detached { }` — has no parent scope. It lives until its work finishes, and nothing cancels it unless you keep the handle and call `cancel()` yourself.

Rule of thumb: reach for structured concurrency first; use `Task { }` only to bridge from synchronous code into async code.

Deep dive: [Swift Task Lifecycle Management]({{< relref "swift-task-life-cycle.md" >}}).
{{< /qa >}}

{{< qa q="What does `Task { }` inherit from its context, and what does `Task.detached { }` drop?" level="Mid" >}}
`Task { }` inherits the **actor isolation**, **priority** and **task-local values** of the context it is created in. Created inside a `@MainActor` view model, its body runs on the main actor.

`Task.detached { }` inherits none of these. It runs on the global concurrent executor with no actor isolation, which is why touching `self`'s main-actor state from inside it needs an `await`.

```swift
@MainActor
final class ProfileViewModel {
    var name = ""

    func load() {
        Task {
            name = await api.fetchName()      // fine: still on the main actor
        }
        Task.detached {
            let name = await api.fetchName()
            await MainActor.run { self.name = name }  // has to hop back
        }
    }
}
```
{{< /qa >}}

{{< qa q="Is cancellation in Swift Concurrency preemptive? How does a task actually stop?" level="Mid" >}}
No — cancellation is **cooperative**. Calling `cancel()` only sets a flag. The task keeps running until its own code checks the flag:

- `try Task.checkCancellation()` throws `CancellationError` — use it in throwing code.
- `Task.isCancelled` returns a `Bool` — use it when you need to clean up or return a partial result.

Many system APIs, such as `URLSession` and `Task.sleep`, check for you and throw when cancelled. A tight CPU loop that never checks will run to completion.
{{< /qa >}}

## Actors

{{< qa q="What is actor reentrancy? Explain with an example." level="Senior" >}}
An actor runs one piece of its code at a time. But it is **reentrant**: when an actor method reaches an
`await`, it suspends and the actor is free to run **other** calls. When the first call resumes, the
actor's state may have changed underneath it.

Apple made actors reentrant on purpose: a non-reentrant actor that waited for something which, in turn,
needed the same actor would deadlock.

**Example — an image cache that downloads the same image twice:**

```swift
actor ImageCache {
    private var cache: [URL: Image] = [:]

    func image(for url: URL) async throws -> Image {
        if let cached = cache[url] { return cached }   // 1. miss
        let image = try await download(url)            // 2. suspends: actor is released
        cache[url] = image                             // 3. resumes later
        return image
    }
}
```

Two views ask for the same URL at once:

| Time | Call A | Call B |
| --- | --- | --- |
| t1 | Checks cache: miss | — |
| t2 | `await download` — suspends | Enters the actor, checks cache: still a miss |
| t3 | — | `await download` — second download starts |
| t4 | Resumes, stores image | — |
| t5 | — | Resumes, stores image again |

No data race happened — the actor protected `cache` the whole time — but the logic is wrong: two
downloads, wasted data and battery.

**Fix — cache the in-flight work, not just the result**, and record it *before* the first `await`:

```swift
actor ImageCache {
    private var tasks: [URL: Task<Image, Error>] = [:]

    func image(for url: URL) async throws -> Image {
        if let task = tasks[url] { return try await task.value }  // join the running download
        let task = Task { try await download(url) }
        tasks[url] = task                                         // set before any await
        do {
            return try await task.value
        } catch {
            tasks[url] = nil                                      // allow a retry after failure
            throw error
        }
    }
}
```

The rules that follow:

- Treat every `await` inside an actor as a point where **any** of the actor's state may change.
- Check a condition and act on it **in the same synchronous stretch**, with no `await` in between.
- After an `await`, **re-check** anything you relied on before it.
- Actor isolation prevents data races; it does not make a multi-step operation atomic.

Deep dive: [Understanding Actor Reentrancy in Swift]({{< relref "swift-actor-reentrancy.md" >}}).
{{< /qa >}}

{{< qa q="When would you mark an actor method `nonisolated`?" level="Mid" >}}
When it does not touch the actor's mutable state — for example, a computed property over `let` constants, or a conformance to a synchronous protocol such as `CustomStringConvertible` or `Hashable`.

A `nonisolated` member can be called synchronously from outside without an `await`. The compiler stops you from reading isolated `var`s inside it.
{{< /qa >}}

{{< qa q="What does `@MainActor` guarantee, and what does it not?" level="Mid" >}}
It guarantees that the annotated code runs on the main actor (and therefore the main thread), and the compiler enforces it: callers from other isolation domains must `await`.

It does **not** make the code fast, and it does not stop reentrancy — a `@MainActor` method that `await`s can see main-actor state change before it resumes, exactly like any other actor.
{{< /qa >}}

## Sendable and data-race safety

{{< qa q="What is `Sendable`, and why does the compiler care about it?" level="Mid" >}}
`Sendable` marks a type whose values can be safely passed across concurrency domains — between tasks or into and out of actors. The compiler uses it to prove, at compile time, that no two domains can mutate the same memory at once.

- Value types whose stored properties are all `Sendable` are implicitly `Sendable`.
- A `final class` with only immutable, `Sendable` stored properties can conform.
- Actors are always `Sendable` — they protect their own state.

Deep dive: [Understanding Sendable in Swift]({{< relref "sendable-explained.md" >}}).
{{< /qa >}}

{{< qa q="When is `@unchecked Sendable` acceptable?" level="Senior" >}}
Only when the type *is* thread-safe but the compiler cannot prove it — typically a class that guards all of its mutable state with a lock or a serial queue.

`@unchecked` turns off the check; it does not add safety. Treat every use as a promise you have to defend in code review, and prefer an actor or `Mutex` (Swift 6, `Synchronization` module) where you can.
{{< /qa >}}

{{< qa q="In Swift 6, what is region-based isolation, and what problem does `sending` solve?" level="Senior" >}}
Region-based isolation lets the compiler track whether a non-`Sendable` value is still reachable from the code that created it. If it is not — the value was created locally and handed off — it can safely cross into another domain even though its type is not `Sendable`.

The `sending` keyword on a parameter or result states that contract in an API: the caller gives up access to the value, so the callee may move it to another isolation domain.
{{< /qa >}}

## Under the hood

{{< qa q="How does Swift Concurrency's cooperative thread pool work, in detail?" level="Senior" >}}
**The problem it solves.** With GCD, a queue blocked on I/O makes the system create another thread to
keep work moving. Many blocked queues meant **thread explosion**: hundreds of threads, each with its
own stack and kernel scheduling cost, and constant context switching.

**The pool.** Swift Concurrency runs tasks on a **cooperative thread pool** with a fixed width — about
**one thread per CPU core**. It never grows to compensate for blocked threads. Code isolated to
`@MainActor` is the exception: it runs on the main thread, not in the pool.

**Tasks are split into jobs at suspension points.** The compiler splits every `async` function at each
`await`. The pieces between suspension points become **jobs** that an executor schedules. A task's
local variables that must survive a suspension live in an **async frame on the heap**, not on the
thread's stack.

**What happens at an `await`:**

1. The task reaches `await fetch()`. If `fetch` needs to wait (for the network, another actor, a
   timer), the task **suspends**: its continuation — "the rest of this function" — is saved.
2. The thread is **returned to the pool** and immediately picks up another ready job. No thread sits
   blocked waiting.
3. When `fetch` completes, the continuation is enqueued as a new job on the right executor: the global
   concurrent pool, an actor's serial executor, or the main actor.
4. Any free thread in the pool runs it. The task may **resume on a different thread** than it started
   on — which is why thread-local assumptions break in async code.

```swift
func loadProfile() async throws -> Profile {
    let data = try await api.fetch("/me")      // suspension point: the thread goes back to the pool
    let profile = try decode(data)             // this job may run on a different thread
    await cache.store(profile)                 // hop to the `cache` actor's executor
    return profile
}
```

Switching between tasks this way costs about as much as a function call, instead of a full thread
context switch.

**Actors on the pool.** An actor has a serial executor but no thread of its own. Its jobs run on pool
threads one at a time. Calling into an actor from outside is an "actor hop": the caller's continuation
is enqueued on that actor's executor.

**Priorities.** Jobs carry a priority (`.userInitiated`, `.utility`, `.background`, …). When
higher-priority work waits on lower-priority work — for example, awaiting a `Task` or a busy actor —
the runtime **escalates** the lower priority to avoid inversion.

**The contract: always make forward progress.** Because the pool can't add threads, blocking one
starves everyone. Never, inside async code:

- wait on a semaphore or `DispatchGroup.wait()`;
- hold a lock across an `await`;
- call blocking synchronous I/O or long `sleep`s.

```swift
// ❌ Blocks a pool thread until the task finishes; with enough of these, the whole pool deadlocks.
let semaphore = DispatchSemaphore(value: 0)
Task { await work(); semaphore.signal() }
semaphore.wait()

// ✅ Stay async all the way up.
await work()
```

For long CPU-bound loops, call `await Task.yield()` now and then so other jobs get a turn, and check
`Task.isCancelled`. For genuinely blocking work, such as a legacy synchronous API, run it outside the
pool — on a dedicated `DispatchQueue` bridged with a continuation.
{{< /qa >}}

## Putting it together

{{< qa q="You need to download 20 images concurrently, but never more than 4 at a time. How would you do it?" level="Senior" >}}
Use a `TaskGroup` and keep only four children in flight: seed the group with four tasks, then add one new task each time one finishes.

```swift
func downloadAll(_ urls: [URL], limit: Int = 4) async throws -> [URL: Data] {
    try await withThrowingTaskGroup(of: (URL, Data).self) { group in
        var results: [URL: Data] = [:]
        var iterator = urls.makeIterator()

        for _ in 0..<limit {
            guard let url = iterator.next() else { break }
            group.addTask { (url, try await fetch(url)) }
        }
        while let (url, data) = try await group.next() {
            results[url] = data
            if let next = iterator.next() {
                group.addTask { (next, try await fetch(next)) }
            }
        }
        return results
    }
}
```

It stays structured: if the caller is cancelled, every in-flight download is cancelled too, and the first thrown error cancels the rest.
{{< /qa >}}
