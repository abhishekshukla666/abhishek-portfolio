---
{
 "title": "Design HashMap",
 "lc": 706,
 "difficulty": "Easy",
 "tags": [
  "Design",
  "Chaining"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Implementation",
 "weight": 1,
 "technique": "Buckets with chaining",
 "description": "Build a hash map without the built-in Dictionary: put(key, value), get(key) returning −1 when absent, and remove(key).",
 "problem": [
  "Build a hash map without the built-in Dictionary: <code>put(key, value)</code>, <code>get(key)</code> returning −1 when absent, and <code>remove(key)</code>.",
  "Like a cloakroom with numbered hooks: the ticket number picks the hook, and several coats can share a hook if you check the ticket on each one."
 ],
 "constraints": [
  "0 ≤ key, value ≤ 10⁶.",
  "At most 10⁴ calls in total."
 ],
 "example": "put(1, 1); put(2, 2)\nget(1)    → 1\nget(3)    → -1\nput(2, 1) // update\nget(2)    → 1\nremove(2)\nget(2)    → -1",
 "exampleNote": "put on an existing key replaces its value.",
 "approachCount": 3,
 "best": {
  "time": "O(1) avg",
  "space": "O(n)"
 },
 "prev": null,
 "next": {
  "title": "Two Sum",
  "url": "/notes/dsa/hashing-and-frequency-counting/two-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Direct address" hue="blue" title="One slot per possible key" time="O(1)" space="O(10⁶)" >}}
<p><b>Idea.</b> keys are at most 10⁶, so use an array with one slot per key; −1 means empty.</p>

<ol><li><code>table[key] = value</code>.</li><li>Read or reset the slot.</li></ol>

```swift
class MyHashMap {
    private var table = [Int](repeating: -1, count: 1_000_001)
    init() {}
    func put(_ key: Int, _ value: Int) { table[key] = value }
    func get(_ key: Int) -> Int { table[key] }
    func remove(_ key: Int) { table[key] = -1 }
}
```

<p class="dsa-note">Fast, but allocates a million slots for at most 10⁴ keys.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fixed buckets with chaining" time="O(n / b) avg" space="O(n + b)" >}}
<p><b>Idea.</b> <code>key % 1009</code> picks one of 1009 buckets; each bucket is a short list of (key, value) pairs. Colliding keys share a bucket.</p>

<ol><li>Bucket = <code>key % size</code>.</li><li>put: update the pair if present, else append.</li><li>get / remove: scan that one bucket.</li></ol>

```swift
class MyHashMap {
    private static let size = 1009  // prime
    private var buckets = [[(key: Int, value: Int)]](
        repeating: [], count: MyHashMap.size)

    init() {}

    func put(_ key: Int, _ value: Int) {
        let b = key % Self.size
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b][i].value = value
        } else {
            buckets[b].append((key, value))
        }
    }

    func get(_ key: Int) -> Int {
        let b = key % Self.size
        return buckets[b].first { $0.key == key }?.value ?? -1
    }

    func remove(_ key: Int) {
        buckets[key % Self.size].removeAll { $0.key == key }
    }
}
```

<p class="dsa-note">A prime bucket count spreads keys evenly.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Chaining that grows (load factor)" time="O(1) avg" space="O(n)" >}}
<p><b>Idea.</b> keep the average bucket short by doubling the bucket count when entries exceed 0.75 × buckets, then rehash everything. This is how real hash tables stay O(1).</p>

<ol><li>Hash with <code>key.hashValue</code>, reduced as an unsigned value.</li><li>After an insert, load &gt; 0.75 → double and rehash.</li><li>Each resize is O(n), but they happen rarely: amortised O(1).</li></ol>

```swift
class MyHashMap {
    typealias Entry = (key: Int, value: Int)
    private var buckets = [[Entry]](repeating: [], count: 8)
    private var count = 0

    init() {}

    private func slot(_ key: Int, _ n: Int) -> Int {
        Int(UInt(bitPattern: key.hashValue) % UInt(n))
    }

    func put(_ key: Int, _ value: Int) {
        let b = slot(key, buckets.count)
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b][i].value = value
            return
        }
        buckets[b].append((key, value))
        count += 1
        if count * 4 > buckets.count * 3 { grow() }  // > 0.75
    }

    func get(_ key: Int) -> Int {
        let b = slot(key, buckets.count)
        return buckets[b].first { $0.key == key }?.value ?? -1
    }

    func remove(_ key: Int) {
        let b = slot(key, buckets.count)
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b].remove(at: i)
            count -= 1
        }
    }

    private func grow() {
        let old = buckets
        buckets = [[Entry]](repeating: [], count: old.count * 2)
        for (k, v) in old.joined() {
            buckets[slot(k, buckets.count)].append((k, v))
        }
    }
}
```

<p class="dsa-note">Works for any number of keys.</p><p class="dsa-why"><b>Why <code>UInt(bitPattern:)</code>?</b> <code>hashValue</code> can be negative, and <code>abs(Int.min)</code> traps. Reinterpreting the bits as unsigned keeps the modulo safe. <b>Alternative design:</b> open addressing (linear probing) stores entries in one array and needs tombstones for deletes.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">approach 2 with 1009 buckets · the example calls, plus one collision</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Bucket</th><th>Bucket after</th><th>Returns</th></tr></thead><tbody><tr><td>put(1, 1)</td><td class=mono>1</td><td class=mono>[(1, 1)]</td><td class=mono>—</td></tr><tr><td>put(2, 2)</td><td class=mono>2</td><td class=mono>[(2, 2)]</td><td class=mono>—</td></tr><tr><td>put(1010, 5)</td><td class=mono>1010 % 1009 = 1</td><td class=mono>[(1, 1), (1010, 5)]</td><td class=mono>—</td></tr><tr><td>get(1)</td><td class=mono>1</td><td class=mono>scan finds key 1</td><td class=mono>1</td></tr><tr><td>get(3)</td><td class=mono>3</td><td class=mono>[] (empty)</td><td class=mono>−1</td></tr><tr><td>put(2, 1)</td><td class=mono>2</td><td class=mono>[(2, 1)] (updated)</td><td class=mono>—</td></tr><tr><td>remove(2)</td><td class=mono>2</td><td class=mono>[]</td><td class=mono>—</td></tr><tr class="hit"><td>get(2)</td><td class=mono>2</td><td class=mono>[]</td><td class=mono>−1 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Keys 1 and 1010 collide in bucket 1; the chain keeps both.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Direct address</td><td>O(1)</td><td>O(10⁶)</td><td>Tiny fixed key range</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Fixed buckets</td><td>O(n / b) avg</td><td>O(n + b)</td><td>Known, small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Growing buckets</td><td>O(1) amortised</td><td>O(n)</td><td>General answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Implement a hash map / set" → hash to a bucket, <b>chain</b> collisions, <b>resize</b> when the load factor passes ~0.75.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>put on an existing key updates it · remove of a missing key does nothing · negative hash values · many keys in one bucket (worst case O(n)).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#705 Design HashSet · <a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a> · <a href="/notes/dsa/data-structure-design/insert-delete-getrandom-o-1/">#380 Insert Delete GetRandom O(1)</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Bucket = hash % capacity; each bucket a list of (key, value). Update in place or append. Double and rehash past load 0.75. O(1) amortised.</p></div></div>
