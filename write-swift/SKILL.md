---
name: write-swift
description: How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protocols and generics (some vs any), API design, performance and ARC, Swift Testing, macros, and the modern language features agents don't know about yet. Use when writing, reviewing, or migrating Swift, or when a concurrency error, a hang, a data race, a retain cycle, or a performance problem needs fixing.
---

# Write Swift

## Initial Response

If the user runs this skill on its own, with no request attached, reply only with:

> I'm ready to help you write modern Swift, the way the language wants to be written.

Otherwise, start on the request.

How to write Swift the way the language wants to be written, current through Swift 6.4.

**Toolchain baseline: Swift 6.3.** Check `swift --version`. Everything here compiles on 6.3 unless marked ⚠, which flags unreleased Swift 6.4 features. Concurrency guidance assumes the Swift 6.2 model — if the project is on 6.1 or earlier, §3's rules about `async` and `@concurrent` do not apply.

The through-line: **Swift is a progressive-disclosure language. Start with the simplest, most static, most single-threaded thing that works, and buy dynamism — concurrency, reference semantics, existentials, unsafe pointers — only where you can point at the reason.** Every rule below is an application of that.

Model this hierarchy of defaults. Move down a level only with a reason you can state:

| Need         | Reach for               | Move down only when                                        |
| ------------ | ----------------------- | ---------------------------------------------------------- |
| Data         | `struct` / `enum`       | you need identity, sharing, or inheritance                 |
| Abstraction  | concrete type           | you have repeated code across types                        |
| Polymorphism | `some P` (generic)      | you need heterogeneous storage → `any P`                   |
| Execution    | main actor, synchronous | profiling shows a hang → `async` → `@concurrent` → `actor` |
| Memory       | `Array`, `String`       | profiling shows the cost → `InlineArray`, `Span`           |
| Safety       | safe API                | C interop or a measured hot path → `Unsafe*`               |

---

## Data modeling and failure paths

**Before writing or reviewing Swift data types, ownership, copy-on-write, noncopyable values, errors, optionals, or typed throws, read [`swift-data-and-errors.md`](swift-data-and-errors.md) in full.** It contains the complete rules and examples for those choices.

---

## Concurrency and isolation

**Before writing, reviewing, or migrating `async` code, actors, `Sendable` types, tasks, continuations, SwiftUI isolation, hangs, or data-race fixes, read [`swift-concurrency.md`](swift-concurrency.md) in full.** It defines the required progression, isolation rules, and failure boundaries.

---

## Abstractions, API design, and performance

**Before choosing protocols, generics, `some`/`any`, public API shape, or a Swift performance change, read [`swift-abstractions-and-performance.md`](swift-abstractions-and-performance.md) in full.** It gives the concrete decision rules and profiling-first limits.

---

## Runtime, testing, and language tooling

**Before changing object lifetime, tests, macros, logging, unsafe or interop code, or adopting newer Swift syntax, read [`swift-runtime-and-tooling.md`](swift-runtime-and-tooling.md) in full.** It contains the required safety and toolchain guidance.

---

## Migrating to Swift 6

**Before planning or changing a Swift 6 migration, read [`swift-6-migration.md`](swift-6-migration.md) in full and follow its order.**

---

## Quick Reference

| Need                               | Reach for                       | Not                                       |
| ---------------------------------- | ------------------------------- | ----------------------------------------- |
| A data type                        | `struct` / `enum`               | `class` without identity or sharing       |
| Shared mutable state               | `actor`, or `@MainActor` class  | `class` + a lock you must remember        |
| Move work off the main thread      | `@concurrent func … async`      | `Task.detached`, `DispatchQueue.global()` |
| A library API's isolation          | `nonisolated`                   | `@MainActor`, `@concurrent`               |
| Fixed number of parallel jobs      | `async let`                     | N unstructured `Task`s                    |
| Dynamic number of parallel jobs    | `withTaskGroup` (bounded)       | one task per element, unbounded           |
| Children that return nothing       | `withDiscardingTaskGroup`       | `withTaskGroup` you never drain           |
| Work tied to a UI event            | `Task { }` inside the callback  | making the callback `async`               |
| Fixing a data race                 | stop sharing the object         | `@unchecked Sendable`                     |
| A shared model class               | non-`Sendable`, or `@MainActor` | `Sendable` + manual locking               |
| Blocking primitive across `await`  | nothing — restructure           | `DispatchSemaphore`, `NSCondition`        |
| Polymorphism                       | `some P`                        | `any P` unless you need storage           |
| Heterogeneous collection           | `[any P]`                       | a class hierarchy                         |
| Shared behavior, no customization  | constrained `extension`         | a new protocol                            |
| A customization point              | protocol **requirement**        | a method only in an extension             |
| Breaking a reference cycle         | restructure to a tree           | `weak` + `withExtendedLifetime`           |
| Removing matching elements         | `removeAll(where:)` — O(n)      | `remove(at:)` in a loop — O(n²)           |
| Direct access to contiguous memory | `.span`                         | `withUnsafeBufferPointer`                 |
| Fixed-size buffer in a hot path    | `InlineArray<N, T>`             | `Array`                                   |
| A new test                         | `@Test` + `#expect`             | `XCTestCase` + `XCTAssertEqual`           |
| The same test over many inputs     | `@Test(arguments:)`             | a `for` loop, or copy-paste               |
| Halting a test on failure          | `try #require`                  | `continueAfterFailure = false`            |
| A temporarily broken test          | `withKnownIssue`                | `.disabled`, or commenting it out         |
| Diagnostics in shipping code       | `Logger` + a correlation ID     | `print`                                   |
| Deciding to optimize               | Instruments on a profiled test  | intuition                                 |

