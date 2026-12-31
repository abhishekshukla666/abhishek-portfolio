---
{
 "title": "LRU Cache",
 "lc": 146,
 "difficulty": "Medium",
 "tags": [
  "Hash map",
  "Doubly linked list"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Cache design",
 "weight": 9,
 "technique": "Map for lookup, list for recency order",
 "description": "A cache with a fixed capacity. get(key) returns the value or −1; put(key, value) inserts or updates. Both count as a use. When full, put evicts the least r",
 "problem": [
  "A cache with a fixed capacity. get(key) returns the value or −1; put(key, value) inserts or updates. Both count as a use. When full, put evicts the least recently used key. Both must run in O(1).",
  "Two jobs, two structures: a dictionary finds a key's node in O(1), and a doubly linked list keeps nodes in recency order so a node can be moved to the front, or the oldest removed from the back, in O(1)."
 ],
 "constraints": [
  "1 ≤ capacity ≤ 3000; up to 2 · 10⁵ calls."
 ],
 "example": "LRUCache(2)\nput(1, 1); put(2, 2)\nget(1) → 1\nput(3, 3)   // evicts 2\nget(2) → −1\nput(4, 4)   // evicts 1\nget(1) → −1; get(3) → 3; get(4) → 4",
 "exampleNote": "get(1) made key 1 recent, so key 2 was the one to go.",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(capacity)"
 },
 "prev": {
  "title": "Design a Text Editor",
  "url": "/notes/dsa/data-structure-design/design-a-text-editor/"
 },
 "next": {
  "title": "LFU Cache",
  "url": "/notes/dsa/data-structure-design/lfu-cache/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary + array of keys in use order" time="O(n) per call" space="O(n)" >}}
<p><b>Idea.</b> order lists keys from least to most recent. A use moves the key to the end; eviction removes the first.</p>

<ol><li>get: missing → −1; else touch(key).</li><li>put: new key and full → evict order.removeFirst().</li><li>touch: remove the key from order, append it.</li></ol>

```swift
class LRUCache {
    private var vals: [Int: Int] = [:]
    private var order: [Int] = []  // least recent first
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }
    func get(_ key: Int) -> Int {
        guard let v = vals[key] else { return -1 }
        touch(key); return v
    }
    func put(_ key: Int, _ value: Int) {
        if vals[key] == nil && vals.count == cap {
            vals[order.removeFirst()] = nil  // evict the LRU key
        }
        vals[key] = value; touch(key)
    }
    private func touch(_ key: Int) {
        if let i = order.firstIndex(of: key) { order.remove(at: i) }
        order.append(key)
    }
}
```

<p class="dsa-note">firstIndex(of:) and removal shift the array: O(capacity).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dictionary + doubly linked list with sentinels" time="O(1)" space="O(capacity)" >}}
<p><b>Idea.</b> head.next is the most recent node, tail.prev the least recent. A use unlinks the node and pushes it after head; eviction unlinks tail.prev and deletes its key from the map.</p>

<ol><li>get: node → move to front → value.</li><li>put existing: update, move to front.</li><li>put new: full → drop tail.prev; then insert at front.</li></ol>

```swift
final class Node {
    let key: Int
    var val: Int
    var next: Node?
    weak var prev: Node?  // weak: no reference cycles
    init(_ key: Int, _ val: Int) { self.key = key; self.val = val }
}

class LRUCache {
    private var map: [Int: Node] = [:]
    private let head = Node(0, 0), tail = Node(0, 0)  // sentinels
    private let cap: Int
    init(_ capacity: Int) {
        cap = capacity
        head.next = tail; tail.prev = head
    }
    func get(_ key: Int) -> Int {
        guard let node = map[key] else { return -1 }
        unlink(node); pushFront(node)
        return node.val
    }
    func put(_ key: Int, _ value: Int) {
        if let node = map[key] {
            node.val = value; unlink(node); pushFront(node)
            return
        }
        if map.count == cap, let lru = tail.prev {  // evict
            unlink(lru); map[lru.key] = nil
        }
        let node = Node(key, value)
        map[key] = node; pushFront(node)
    }
    private func unlink(_ n: Node) {
        n.prev?.next = n.next; n.next?.prev = n.prev
    }
    private func pushFront(_ n: Node) {  // most recent
        n.next = head.next; n.prev = head
        head.next?.prev = n; head.next = n
    }
}
```

<p class="dsa-note">Nodes store their key so eviction can delete it from the map.</p><p class="dsa-why"><b>Why sentinels:</b> the dummy head and tail mean every real node always has a prev and a next, so unlink and pushFront need no special cases for an empty list or the ends.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">capacity 2 · approach 2 (list from most recent)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>List</th><th>Evicted</th><th>Returns</th></tr></thead><tbody><tr><td>put(1), put(2)</td><td>2 1</td><td></td><td></td></tr><tr><td>get(1)</td><td>1 2</td><td></td><td>1</td></tr><tr><td>put(3)</td><td>3 1</td><td>2</td><td></td></tr><tr><td>get(2)</td><td>3 1</td><td></td><td>−1</td></tr><tr><td>put(4)</td><td>4 3</td><td>1</td><td></td></tr><tr class="hit"><td>get(1), get(3), get(4)</td><td>4 3</td><td></td><td>−1, 3, 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Map + key array</td><td>O(n)</td><td>O(n)</td><td>Small capacity</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Map + linked list</td><td>O(1)</td><td>O(capacity)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>O(1) lookup <b>and</b> O(1) reordering → hash map pointing into a <b>doubly linked list</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Capacity 1 · put on an existing key (no eviction) · get of a missing key.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/lfu-cache/">#460 LFU Cache</a> · <a href="/notes/dsa/data-structure-design/all-o-one-data-structure/">#432 All O`one Data Structure</a> · <a href="/notes/dsa/data-structure-design/design-browser-history/">#1472 Design Browser History</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>map key → node; use = unlink + push front; evict tail.prev and delete its key.</p></div></div>
