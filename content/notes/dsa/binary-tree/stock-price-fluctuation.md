---
{
 "title": "Stock Price Fluctuation",
 "lc": 2034,
 "difficulty": "Medium",
 "tags": [
  "Ordered multiset",
  "Hash map",
  "Design"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Ordered set applications",
 "weight": 67,
 "technique": "Map for prices, sorted store for min / max",
 "description": "update(timestamp, price) records a price (or corrects an earlier one at that timestamp). current() returns the price at the latest timestamp; maximum() and",
 "problem": [
  "update(timestamp, price) records a price (or corrects an earlier one at that timestamp). current() returns the price at the latest timestamp; maximum() and minimum() the extremes over all current records.",
  "A dictionary handles updates and corrections. For max and min you need the current prices kept in order, with corrections removing the old price."
 ],
 "constraints": [
  "1 ≤ timestamp, price ≤ 10⁹; up to 10⁵ calls.",
  "Swift has no sorted multiset or heap built in."
 ],
 "example": "update(1, 10), update(2, 5)\ncurrent() → 5, maximum() → 10\nupdate(1, 3)  // correction\nmaximum() → 5\nupdate(4, 2), minimum() → 2",
 "exampleNote": "After the correction, 10 is gone.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) search, O(n) shift",
  "space": "O(n)"
 },
 "prev": {
  "title": "My Calendar II",
  "url": "/notes/dsa/binary-tree/my-calendar-ii/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary + scan for min / max" time="O(n) for max / min" space="O(n)" >}}
<p><b>Idea.</b> store price per timestamp and the latest timestamp; scan the values when asked for an extreme.</p>

<ol><li>update: price[t] = p; latest = max(latest, t).</li><li>maximum / minimum: scan values.</li></ol>

```swift
class StockPrice {
    private var price: [Int: Int] = [:], latest = 0
    func update(_ timestamp: Int, _ p: Int) {
        price[timestamp] = p
        latest = max(latest, timestamp)
    }
    func current() -> Int { price[latest]! }
    func maximum() -> Int { price.values.max()! }
    func minimum() -> Int { price.values.min()! }
}
```

<p class="dsa-note">Updates are O(1); queries are slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dictionary + sorted array of prices" time="O(log n) search, O(n) shift" space="O(n)" >}}
<p><b>Idea.</b> keep every current price in a sorted array. A correction removes the old price (found by binary search) before inserting the new one. Max and min are the ends.</p>

<ol><li>Old price at t → remove it.</li><li>Insert p at its lower bound.</li><li>first / last for min / max.</li></ol>

```swift
class StockPrice {
    private var price: [Int: Int] = [:], latest = 0
    private var sorted: [Int] = []  // current prices, ascending
    func update(_ timestamp: Int, _ p: Int) {
        if let old = price[timestamp] {  // a correction
            sorted.remove(at: lowerBound(old))
        }
        sorted.insert(p, at: lowerBound(p))
        price[timestamp] = p
        latest = max(latest, timestamp)
    }
    func current() -> Int { price[latest]! }
    func maximum() -> Int { sorted.last! }
    func minimum() -> Int { sorted.first! }
    private func lowerBound(_ x: Int) -> Int {  // first >= x
        var lo = 0, hi = sorted.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if sorted[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
}
```

<p class="dsa-note">Two heaps with lazy deletion would give O(log n) updates; this keeps O(1) queries.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>sorted</th><th>Returns</th></tr></thead><tbody><tr><td>update 1 → 10, 2 → 5</td><td>5 10</td><td></td></tr><tr><td>current, maximum</td><td></td><td>5, 10</td></tr><tr><td>update 1 → 3</td><td>3 5 (10 removed)</td><td></td></tr><tr><td>maximum</td><td></td><td>5</td></tr><tr class="hit"><td>update 4 → 2; minimum</td><td>2 3 5</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan</td><td>O(n) queries</td><td>O(n)</td><td>Few queries</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sorted array</td><td>O(1) queries</td><td>O(n)</td><td>Default here</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Updates with corrections + min / max queries → <b>map + ordered multiset</b> (or heaps with lazy deletion).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Correcting the latest timestamp · correcting to the same price · out-of-order timestamps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/my-calendar-i/">#729 My Calendar I</a> · <a href="/notes/dsa/heaps-and-priority-queues/find-median-from-data-stream/">#295 Find Median from Data Stream</a> · <a href="/notes/dsa/data-structure-design/time-based-key-value-store/">#981 Time Based Key-Value Store</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>price[t] = p (remove the old one from the sorted store first); max / min at the ends.</p></div></div>
