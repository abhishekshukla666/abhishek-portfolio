---
{
 "title": "LFU Cache",
 "lc": 460,
 "difficulty": "Hard",
 "tags": [
  "Hash map",
  "Linked list per frequency"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Cache design",
 "weight": 10,
 "technique": "One recency list per use count, plus minFreq",
 "description": "Like LRU Cache, but when full, evict the least frequently used key; among keys with the same count, the least recently used. get and put count as uses and ",
 "problem": [
  "Like LRU Cache, but when full, evict the least <b>frequently</b> used key; among keys with the same count, the least recently used. get and put count as uses and must be O(1).",
  "Group nodes by use count: lists[f] is a recency list of keys used f times. A use moves a node from list f to list f + 1. Track minFreq, the smallest non-empty count; eviction takes the oldest node of lists[minFreq]."
 ],
 "constraints": [
  "1 ≤ capacity ≤ 10⁴; up to 2 · 10⁵ calls."
 ],
 "example": "LFUCache(2)\nput(1, 1); put(2, 2)\nget(1) → 1\nput(3, 3)   // evicts 2\nget(2) → −1; get(3) → 3\nput(4, 4)   // evicts 1\nget(1) → −1; get(3) → 3; get(4) → 4",
 "exampleNote": "Keys 1 and 3 both have count 2 before put(4); 1 was used longer ago.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(capacity)"
 },
 "prev": {
  "title": "LRU Cache",
  "url": "/notes/dsa/data-structure-design/lru-cache/"
 },
 "next": {
  "title": "Maximum Frequency Stack",
  "url": "/notes/dsa/data-structure-design/maximum-frequency-stack/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Store (value, count, last use); scan to evict" time="get O(1), put O(n)" space="O(capacity)" >}}
<p><b>Idea.</b> keep each key's count and last-use tick. Eviction finds the minimum (count, tick).</p>

<ol><li>Use: count += 1; tick += 1; used = tick.</li><li>Full put of a new key: remove min (count, used).</li><li>Insert (value, 1, tick).</li></ol>

```swift
class LFUCache {
    private var entry: [Int: (val: Int, freq: Int, used: Int)] = [:]
    private var tick = 0
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }
    func get(_ key: Int) -> Int {
        guard var e = entry[key] else { return -1 }
        tick += 1; e.freq += 1; e.used = tick; entry[key] = e
        return e.val
    }
    func put(_ key: Int, _ value: Int) {
        tick += 1
        if var e = entry[key] {
            e.val = value; e.freq += 1; e.used = tick
            entry[key] = e; return
        }
        if entry.count == cap {  // rarest, then least recent
            let victim = entry.min {
                ($0.value.freq, $0.value.used) < ($1.value.freq, $1.value.used)
            }!.key
            entry[victim] = nil
        }
        entry[key] = (value, 1, tick)
    }
}
```

<p class="dsa-note">Simple and correct, but eviction is linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Map of nodes + a linked list per frequency" time="O(1)" space="O(capacity)" >}}
<p><b>Idea.</b> nodes[key] finds the node; lists[f] holds nodes used f times, newest first. bump moves a node from f to f + 1 and raises minFreq if list f just emptied. A new key always has count 1, so minFreq resets to 1.</p>

<ol><li>get / update: bump(node).</li><li>New key, full: remove lists[minFreq].oldest.</li><li>Insert into lists[1]; minFreq = 1.</li></ol>

```swift
final class Node {
    let key: Int
    var val: Int, freq = 1
    var next: Node?
    weak var prev: Node?
    init(_ key: Int, _ val: Int) { self.key = key; self.val = val }
}

final class List {  // doubly linked, newest at the front
    let head = Node(0, 0), tail = Node(0, 0)
    var count = 0
    init() { head.next = tail; tail.prev = head }
    var oldest: Node { tail.prev! }
    func pushFront(_ n: Node) {
        n.next = head.next; n.prev = head
        head.next?.prev = n; head.next = n; count += 1
    }
    func remove(_ n: Node) {
        n.prev?.next = n.next; n.next?.prev = n.prev; count -= 1
    }
}

class LFUCache {
    private var nodes: [Int: Node] = [:]
    private var lists: [Int: List] = [:]  // use count → nodes
    private var minFreq = 0
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }

    func get(_ key: Int) -> Int {
        guard let n = nodes[key] else { return -1 }
        bump(n); return n.val
    }
    func put(_ key: Int, _ value: Int) {
        if let n = nodes[key] { n.val = value; bump(n); return }
        if nodes.count == cap {  // oldest of the rarest
            let victim = lists[minFreq]!.oldest
            lists[minFreq]!.remove(victim); nodes[victim.key] = nil
        }
        let n = Node(key, value)
        nodes[key] = n
        list(1).pushFront(n); minFreq = 1
    }
    private func bump(_ n: Node) {  // count f → f + 1
        let old = lists[n.freq]!
        old.remove(n)
        if old.count == 0 && minFreq == n.freq { minFreq += 1 }
        n.freq += 1
        list(n.freq).pushFront(n)
    }
    private func list(_ f: Int) -> List {
        if let l = lists[f] { return l }
        let l = List(); lists[f] = l; return l
    }
}
```

<p class="dsa-note">Each list reuses the sentinel trick from LRU Cache.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">capacity 2 · approach 2 (lists newest first)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>lists[1]</th><th>lists[2]</th><th>minFreq</th><th>Note</th></tr></thead><tbody><tr><td>put(1), put(2)</td><td>2 1</td><td></td><td>1</td><td></td></tr><tr><td>get(1)</td><td>2</td><td>1</td><td>1</td><td>1 bumped</td></tr><tr><td>put(3)</td><td>3</td><td>1</td><td>1</td><td>evict 2 (oldest in [1])</td></tr><tr><td>get(3)</td><td></td><td>3 1</td><td>2</td><td>list 1 emptied</td></tr><tr><td>put(4)</td><td>4</td><td>3</td><td>1</td><td>evict 1 (oldest in [2])</td></tr><tr class="hit"><td>get(1), get(3), get(4)</td><td></td><td></td><td></td><td>−1, 3, 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan on evict</td><td>O(n) put</td><td>O(capacity)</td><td>Clear baseline</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Lists per count</td><td>O(1)</td><td>O(capacity)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Evict by <b>count, then recency</b> in O(1) → map of nodes + one LRU list per count + minFreq.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Capacity 1 · updating an existing key also bumps it · ties within the minimum count.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a> · <a href="/notes/dsa/data-structure-design/all-o-one-data-structure/">#432 All O`one Data Structure</a> · <a href="/notes/dsa/data-structure-design/maximum-frequency-stack/">#895 Maximum Frequency Stack</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>bump: move f → f + 1, raise minFreq if f emptied; evict lists[minFreq].oldest; new key → list 1, minFreq = 1.</p></div></div>
