---
{
 "title": "Reorganize String",
 "lc": 767,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Max-heap",
  "Greedy"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 14,
 "technique": "Fill even slots first",
 "description": "Rearrange s so that no two adjacent characters are equal. Return any valid result, or \"\" if it's impossible.",
 "problem": [
  "Rearrange <code>s</code> so that <b>no two adjacent characters are equal</b>. Return any valid result, or <code>\"\"</code> if it's impossible.",
  "Like seating guests so nobody sits next to someone wearing the same colour: seat the biggest group first, in every other chair."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; lowercase letters.",
  "Possible exactly when the most frequent letter appears at most ⌈n / 2⌉ times."
 ],
 "example": "Input:  \"aab\"  → \"aba\"\nInput:  \"aaab\" → \"\"",
 "exampleNote": "Three a's can't be separated by one b.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Task Scheduler",
  "url": "/notes/dsa/heaps-and-priority-queues/task-scheduler/"
 },
 "next": {
  "title": "Longest Happy String",
  "url": "/notes/dsa/heaps-and-priority-queues/longest-happy-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Most frequent letter that isn't the last one" time="O(26 · n)" space="O(1)" >}}
<p><b>Idea.</b> at each step, place the letter with the highest remaining count that differs from the previous letter. Using up the biggest group early is what keeps the rest placeable.</p>

<ol><li>Scan 26 counts for the largest, skipping the last letter.</li><li>None available → "".</li><li>Place it, decrement.</li></ol>

```swift
func reorganizeString(_ s: String) -> String {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var out: [UInt8] = []
    var last = -1
    for _ in 0..<s.utf8.count {
        var best = -1
        for c in 0..<26 where c != last && count[c] > 0 {
            if best == -1 || count[c] > count[best] { best = c }
        }
        if best == -1 { return "" }  // only the last letter left
        out.append(UInt8(97 + best))
        count[best] -= 1
        last = best
    }
    return String(decoding: out, as: UTF8.self)
}
```

<p class="dsa-note">The same choice a max-heap makes, with a 26-slot scan instead.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Max-heap: place the two most frequent" time="O(n log 26)" space="O(26)" >}}
<p><b>Idea.</b> pop the two letters with the most copies, write both, and push them back with one fewer. Two different letters per round can't be adjacent within the pair, and ties broken by letter keep the next pair from starting with the previous pair's second letter.</p>

<ol><li>Heap of (count, letter): bigger count first, tie → smaller letter.</li><li>While 2+: pop a, b; write a b; push back if copies remain.</li><li>One left: count 1 → write it; more → "".</li></ol>

```swift
func reorganizeString(_ s: String) -> String {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var h = Heap<(Int, Int)> { a, b in  // (count, letter)
        a.0 != b.0 ? a.0 > b.0 : a.1 < b.1
    }
    for (c, k) in count.enumerated() where k > 0 { h.push((k, c)) }
    var out: [UInt8] = []
    while h.count >= 2 {
        let a = h.pop()!, b = h.pop()!
        out += [UInt8(97 + a.1), UInt8(97 + b.1)]
        if a.0 > 1 { h.push((a.0 - 1, a.1)) }
        if b.0 > 1 { h.push((b.0 - 1, b.1)) }
    }
    if let last = h.pop() {
        if last.0 > 1 { return "" }  // can't separate the copies
        out.append(UInt8(97 + last.1))
    }
    return String(decoding: out, as: UTF8.self)
}
```

<p class="dsa-note">The heap version generalises to "k apart" (#358).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Fill even indices first" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> if the most frequent letter fits in the even slots (0, 2, 4, …), place it there first. Then pour every other letter into the remaining even slots and then the odd ones. Equal letters always land two apart.</p>

<ol><li>Most frequent count &gt; (n + 1) / 2 → "".</li><li>Place it at 0, 2, 4, ….</li><li>Continue with the others; past the end, wrap to index 1.</li></ol>

```swift
func reorganizeString(_ s: String) -> String {
    let n = s.utf8.count
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    let top = count.indices.max { count[$0] < count[$1] }!
    guard count[top] <= (n + 1) / 2 else { return "" }
    var out = [UInt8](repeating: 0, count: n)
    var i = 0
    func place(_ c: Int) {
        while count[c] > 0 {
            if i >= n { i = 1 }  // evens full → odd slots
            out[i] = UInt8(97 + c)
            count[c] -= 1
            i += 2
        }
    }
    place(top)  // the biggest group goes first
    for c in 0..<26 { place(c) }
    return String(decoding: out, as: UTF8.self)
}
```

<p class="dsa-note">Linear and easy to prove.</p><p class="dsa-why"><b>Why the top letter must go first:</b> it needs every other slot. Placing it first in the evens guarantees its copies are never adjacent; every later letter fills a run of slots two apart, and it can only wrap from evens to odds once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"aab"</code>, n = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Letter</th><th>Slots filled</th><th>out</th></tr></thead><tbody><tr><td>check</td><td class=mono>a × 2 ≤ (3 + 1) / 2 = 2</td><td class=mono>—</td><td class=mono>—</td></tr><tr><td>place top</td><td class=mono>a</td><td class=mono>0, 2</td><td class=mono>a _ a</td></tr><tr class="hit"><td>place others</td><td class=mono>b</td><td class=mono>i = 4 ≥ 3 → wrap to 1</td><td class=mono>a b a ✓</td></tr></tbody></table></div>

<p class="dsa-note">With "aaab", the check fails: 3 > 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>26-slot scan</td><td>O(26 · n)</td><td>O(1)</td><td>Greedy, no heap</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Max-heap pairs</td><td>O(n log 26)</td><td>O(26)</td><td>Generalises to k apart</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Even indices first</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"No two equal neighbours" → feasible iff max count ≤ ⌈n / 2⌉; place the <b>most frequent first</b>, every other slot.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Impossible input → "" · a single letter → itself · all letters different · ties for the most frequent letter.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/task-scheduler/">#621 Task Scheduler</a> · #358 Rearrange String k Distance Apart · #1054 Distant Barcodes</p></div><div class="tk hue-green"><span class="num">In one line</span><p>If max count > (n + 1) / 2 → "". Put the top letter at 0, 2, 4…, then the rest, wrapping to 1. O(n).</p></div></div>
