---
{
 "title": "Insert Delete GetRandom O(1)",
 "lc": 380,
 "difficulty": "Medium",
 "tags": [
  "Array + hash map",
  "Swap with last"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Randomized design",
 "weight": 6,
 "technique": "Array for random picks, map for positions, delete by swapping in the last",
 "description": "Design a set with insert(val), remove(val) and getRandom(), each in average O(1). getRandom returns every current element with equal probability.",
 "problem": [
  "Design a set with insert(val), remove(val) and getRandom(), each in average O(1). getRandom returns every current element with equal probability.",
  "An array gives a uniform random pick in O(1) but slow removal. A map from value to its array index finds it instantly; to remove without shifting, move the last element into the hole and drop the end."
 ],
 "constraints": [
  "Up to 2 · 10⁵ calls; getRandom only when the set is non-empty."
 ],
 "example": "insert(1) → true\nremove(2) → false\ninsert(2) → true\ngetRandom() → 1 or 2\nremove(1) → true\ninsert(2) → false\ngetRandom() → 2",
 "exampleNote": "After remove(1) the array holds just [2].",
 "approachCount": 2,
 "best": {
  "time": "O(1) average",
  "space": "O(n)"
 },
 "prev": {
  "title": "Encode and Decode Strings",
  "url": "/notes/dsa/data-structure-design/encode-and-decode-strings/"
 },
 "next": {
  "title": "Design Browser History",
  "url": "/notes/dsa/data-structure-design/design-browser-history/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set + randomElement()" time="insert/remove O(1), random O(n)" space="O(n)" >}}
<p><b>Idea.</b> a Set does insert and remove in O(1), but it can't jump to a random element: randomElement() walks to a random index.</p>

<ol><li>insert: set.insert(val).inserted.</li><li>remove: set.remove(val) != nil.</li><li>getRandom: set.randomElement()!.</li></ol>

```swift
class RandomizedSet {
    private var s: Set<Int> = []
    func insert(_ val: Int) -> Bool { s.insert(val).inserted }
    func remove(_ val: Int) -> Bool { s.remove(val) != nil }
    func getRandom() -> Int { s.randomElement()! }  // O(n) walk
}
```

<p class="dsa-note">Set indices aren't random access, so the random pick is O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Array + value → index map, swap-remove" time="O(1) average" space="O(n)" >}}
<p><b>Idea.</b> vals holds the elements; pos[v] is v's index. To remove v, copy the last value into v's slot, update its index, and pop the end.</p>

<ol><li>insert: pos[val] = count; append.</li><li>remove: i = pos[val]; vals[i] = last; pos[last] = i; removeLast; pos[val] = nil.</li><li>getRandom: vals.randomElement().</li></ol>

```swift
class RandomizedSet {
    private var vals: [Int] = []
    private var pos: [Int: Int] = [:]  // value → index in vals
    func insert(_ val: Int) -> Bool {
        guard pos[val] == nil else { return false }
        pos[val] = vals.count
        vals.append(val)
        return true
    }
    func remove(_ val: Int) -> Bool {
        guard let i = pos[val] else { return false }
        let last = vals.last!
        vals[i] = last; pos[last] = i  // fill the hole
        vals.removeLast(); pos[val] = nil
        return true
    }
    func getRandom() -> Int { vals.randomElement()! }  // O(1)
}
```

<p class="dsa-note">Order of updates matters when val is itself the last element: clearing pos[val] last keeps it correct.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>vals</th><th>pos</th><th>Returns</th></tr></thead><tbody><tr><td>insert(1)</td><td>[1]</td><td>1→0</td><td>true</td></tr><tr><td>remove(2)</td><td>[1]</td><td>1→0</td><td>false</td></tr><tr><td>insert(2)</td><td>[1, 2]</td><td>1→0, 2→1</td><td>true</td></tr><tr><td>remove(1)</td><td>[2]</td><td>2→0</td><td>true (2 moved to 0)</td></tr><tr><td>insert(2)</td><td>[2]</td><td>2→0</td><td>false</td></tr><tr class="hit"><td>getRandom</td><td>[2]</td><td></td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set</td><td>O(n) random</td><td>O(n)</td><td>No random needed</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Array + map</td><td>O(1)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>O(1) delete <b>and</b> O(1) random/indexed access → array + value-to-index map, <b>swap with the last</b> on delete.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Remove the last element itself · insert a duplicate · remove a missing value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#381 Insert Delete GetRandom O(1) - Duplicates allowed · #710 Random Pick with Blacklist · <a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>vals + pos; remove: vals[i] = last, pos[last] = i, pop, pos[val] = nil.</p></div></div>
