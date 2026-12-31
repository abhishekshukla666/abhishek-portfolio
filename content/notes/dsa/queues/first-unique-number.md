---
{
 "title": "First Unique Number",
 "lc": 1429,
 "difficulty": "Medium",
 "tags": [
  "Queue",
  "Hash map",
  "Lazy deletion"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 6,
 "technique": "Pop non-unique values lazily from the front",
 "description": "Build a structure from an initial list with showFirstUnique() (the first value, in order, that appears exactly once, or −1) and add(value).",
 "problem": [
  "Build a structure from an initial list with showFirstUnique() (the first value, in order, that appears exactly once, or −1) and add(value).",
  "Values only ever become non-unique, never unique again. So keep a queue of candidates and throw away stale ones from the front when you look."
 ],
 "constraints": [
  "Up to 10⁵ values and 5 · 10⁴ calls.",
  "LeetCode Premium problem."
 ],
 "example": "init [2, 3, 5]\nshow → 2\nadd(5); show → 2\nadd(2); show → 3\nadd(3); show → -1",
 "exampleNote": "After adding 3, every value is duplicated.",
 "approachCount": 2,
 "best": {
  "time": "Amortised O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Find the Winner of the Circular Game",
  "url": "/notes/dsa/queues/find-the-winner-of-the-circular-game/"
 },
 "next": {
  "title": "Design Circular Queue",
  "url": "/notes/dsa/queues/design-circular-queue/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Counts + scan the whole history" time="O(n) per show" space="O(n)" >}}
<p><b>Idea.</b> keep all values in order and a count per value; scan for the first count of 1.</p>

<ol><li>add: append, count += 1.</li><li>show: first value with count 1.</li></ol>

```swift
class FirstUnique {
    private var all: [Int] = [], count: [Int: Int] = [:]
    init(_ nums: [Int]) { for x in nums { add(x) } }
    func showFirstUnique() -> Int {
        all.first { count[$0] == 1 } ?? -1
    }
    func add(_ value: Int) {
        all.append(value); count[value, default: 0] += 1
    }
}
```

<p class="dsa-note">Each show can scan everything again.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Queue of first appearances, lazy removal" time="Amortised O(1)" space="O(n)" >}}
<p><b>Idea.</b> only the first occurrence of a value is queued. show() pops from the front while the front's count has gone above 1; such a value never becomes unique again, so it's safe to drop.</p>

<ol><li>add: count += 1; first time → enqueue.</li><li>show: pop stale fronts; return the front or −1.</li></ol>

```swift
class FirstUnique {
    private var q: [Int] = [], head = 0
    private var count: [Int: Int] = [:]
    init(_ nums: [Int]) { for x in nums { add(x) } }
    func showFirstUnique() -> Int {
        while head < q.count && count[q[head]]! > 1 {
            head += 1  // no longer unique: never again
        }
        return head < q.count ? q[head] : -1
    }
    func add(_ value: Int) {
        count[value, default: 0] += 1
        if count[value] == 1 { q.append(value) }
    }
}
```

<p class="dsa-note">Each value is popped at most once in total.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Queue (live part)</th><th>Returns</th></tr></thead><tbody><tr><td>init</td><td>2 3 5</td><td></td></tr><tr><td>show</td><td>2 3 5</td><td>2</td></tr><tr><td>add 5; show</td><td>2 3 5 (5 stale, not at front)</td><td>2</td></tr><tr><td>add 2; show</td><td>pop 2 → 3 5</td><td>3</td></tr><tr class="hit"><td>add 3; show</td><td>pop 3, 5 → empty</td><td>−1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan history</td><td>O(n) / show</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Lazy queue</td><td>O(1) amortised</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"First item still satisfying X" when items only ever stop satisfying X → <b>queue with lazy removal</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All duplicates (−1) · adding a brand-new value · repeated shows.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/first-unique-character-in-a-string/">#387 First Unique Character in a String</a> · <a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Enqueue on first sight; show pops fronts with count &gt; 1.</p></div></div>
