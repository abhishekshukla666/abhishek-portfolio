---
{
 "title": "Snapshot Array",
 "lc": 1146,
 "difficulty": "Medium",
 "tags": [
  "Binary search",
  "Versioning"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Key-Value stores",
 "weight": 4,
 "technique": "Store changes per index, not copies of the array",
 "description": "An array of length n starts as zeros. set(index, val) writes; snap() takes a snapshot and returns its id (0, 1, 2, …); get(index, snap_id) returns the valu",
 "problem": [
  "An array of length n starts as zeros. set(index, val) writes; snap() takes a snapshot and returns its id (0, 1, 2, …); get(index, snap_id) returns the value at index when that snapshot was taken.",
  "Copying the whole array on each snap wastes memory when few cells change. Instead, each index keeps a list of (snap id, value) changes; a lookup is \"the last change made at or before snap_id\"."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 · 10⁴; up to 5 · 10⁴ calls in total."
 ],
 "example": "SnapshotArray(3)\nset(0, 5)\nsnap()    → 0\nset(0, 6)\nget(0, 0) → 5",
 "exampleNote": "The later set(0, 6) belongs to snapshot 1.",
 "approachCount": 2,
 "best": {
  "time": "set/snap O(1), get O(log k)",
  "space": "O(n + sets)"
 },
 "prev": {
  "title": "Time Based Key-Value Store",
  "url": "/notes/dsa/data-structure-design/time-based-key-value-store/"
 },
 "next": {
  "title": "Encode and Decode Strings",
  "url": "/notes/dsa/data-structure-design/encode-and-decode-strings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Copy the array on every snap" time="snap O(n), get O(1)" space="O(n · snaps)" >}}
<p><b>Idea.</b> keep the live array; snap appends a full copy.</p>

<ol><li>set writes into cur.</li><li>snap: snaps.append(cur); return the index.</li><li>get: snaps[id][index].</li></ol>

```swift
class SnapshotArray {
    private var cur: [Int], snaps: [[Int]] = []
    init(_ length: Int) {
        cur = [Int](repeating: 0, count: length)
    }
    func set(_ index: Int, _ val: Int) { cur[index] = val }
    func snap() -> Int { snaps.append(cur); return snaps.count - 1 }
    func get(_ index: Int, _ snap_id: Int) -> Int {
        snaps[snap_id][index]
    }
}
```

<p class="dsa-note">Up to 5 · 10⁴ × 5 · 10⁴ cells in the worst case.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Per-index change history + binary search" time="set/snap O(1), get O(log k)" space="O(n + sets)" >}}
<p><b>Idea.</b> history[i] lists (snap, value), starting with (0, 0). A set in the current snap overwrites the last entry if it's from this snap; otherwise it appends. get finds the last entry with snap ≤ snap_id.</p>

<ol><li>set: last.snap == snapId → overwrite, else append.</li><li>snap: snapId += 1; return old id.</li><li>get: upper bound on snap, take the entry before.</li></ol>

```swift
class SnapshotArray {
    private var history: [[(snap: Int, val: Int)]]
    private var snapId = 0
    init(_ length: Int) {
        history = Array(repeating: [(snap: 0, val: 0)], count: length)
    }
    func set(_ index: Int, _ val: Int) {
        if history[index].last!.snap == snapId {  // same snap
            history[index][history[index].count - 1].val = val
        } else {
            history[index].append((snapId, val))
        }
    }
    func snap() -> Int { snapId += 1; return snapId - 1 }
    func get(_ index: Int, _ snap_id: Int) -> Int {
        let h = history[index]
        var lo = 0, hi = h.count  // first entry with snap > id
        while lo < hi {
            let mid = (lo + hi) / 2
            if h[mid].snap <= snap_id { lo = mid + 1 } else { hi = mid }
        }
        return h[lo - 1].val  // (0, 0) guarantees lo ≥ 1
    }
}
```

<p class="dsa-note">k = number of changes to that index.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (history[0])</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>snapId</th><th>history[0]</th><th>Returns</th></tr></thead><tbody><tr><td>init</td><td>0</td><td>(0, 0)</td><td></td></tr><tr><td>set(0, 5)</td><td>0</td><td>(0, 5) overwrite</td><td></td></tr><tr><td>snap()</td><td>1</td><td>(0, 5)</td><td>0</td></tr><tr><td>set(0, 6)</td><td>1</td><td>(0, 5) (1, 6)</td><td></td></tr><tr class="hit"><td>get(0, 0)</td><td>1</td><td>last snap ≤ 0 → (0, 5)</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Copy on snap</td><td>O(n) snap</td><td>O(n · snaps)</td><td>Tiny arrays</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Change history</td><td>O(log k) get</td><td>O(n + sets)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Versioned values where few things change per version → store <b>changes with version ids</b>, binary-search by version.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>get before any set → 0 · several sets in one snap · snap with no changes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/time-based-key-value-store/">#981 Time Based Key-Value Store</a> · #1157 Online Majority Element In Subarray · <a href="/notes/dsa/binary-tree/stock-price-fluctuation/">#2034 Stock Price Fluctuation</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>history[i] = [(snap, val)]; overwrite within the same snap; get = upper bound − 1.</p></div></div>
