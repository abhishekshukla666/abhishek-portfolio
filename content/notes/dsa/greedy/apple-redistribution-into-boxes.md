---
{
 "title": "Apple Redistribution into Boxes",
 "lc": 3074,
 "difficulty": "Easy",
 "tags": [
  "Sorting",
  "Counting"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Sort and match",
 "weight": 2,
 "technique": "Largest boxes first",
 "description": "Packs hold apple[i] apples and boxes hold up to capacity[j]. Apples from one pack may go into different boxes. Return the fewest boxes that hold all the ap",
 "problem": [
  "Packs hold <code>apple[i]</code> apples and boxes hold up to <code>capacity[j]</code>. Apples from one pack may go into different boxes. Return the fewest boxes that hold all the apples.",
  "Only the total number of apples matters, since packs can be split. To use the fewest boxes, take the biggest ones until their capacity covers the total."
 ],
 "constraints": [
  "1 ≤ n, m ≤ 50; 1 ≤ apple[i], capacity[i] ≤ 50.",
  "The input always has enough capacity."
 ],
 "example": "apple = [1, 3, 2], capacity = [4, 3, 1, 5, 2] → 2\napple = [5, 5, 5], capacity = [2, 4, 2, 7] → 4",
 "exampleNote": "Total 6: boxes 5 and 4 are enough.",
 "approachCount": 2,
 "best": {
  "time": "O(m + 50)",
  "space": "O(51)"
 },
 "prev": {
  "title": "Assign Cookies",
  "url": "/notes/dsa/greedy/assign-cookies/"
 },
 "next": {
  "title": "Most Profit Assigning Work",
  "url": "/notes/dsa/greedy/most-profit-assigning-work/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort capacities descending" time="O(m log m)" space="O(m)" >}}
<p><b>Idea.</b> subtract the largest capacities from the total until nothing is left.</p>

<ol><li>need = total apples.</li><li>For c in capacities, largest first: stop if need ≤ 0, else need −= c and count.</li></ol>

```swift
func minimumBoxes(_ apple: [Int], _ capacity: [Int]) -> Int {
    var need = apple.reduce(0, +), used = 0
    for c in capacity.sorted(by: >) {
        if need <= 0 { break }
        need -= c
        used += 1
    }
    return used
}
```

<p class="dsa-note">The obvious greedy; already fast enough.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Count capacities, take from 50 down" time="O(m + 50)" space="O(51)" >}}
<p><b>Idea.</b> capacities are at most 50, so count how many boxes have each size and take them from the top, with no sort.</p>

<ol><li><code>count[c]</code> boxes of size c.</li><li>From c = 50 down: take boxes while any are left and need &gt; 0.</li></ol>

```swift
func minimumBoxes(_ apple: [Int], _ capacity: [Int]) -> Int {
    var count = [Int](repeating: 0, count: 51)
    for c in capacity { count[c] += 1 }
    var need = apple.reduce(0, +), used = 0
    for c in stride(from: 50, through: 1, by: -1) {
        while count[c] > 0 && need > 0 {
            need -= c; count[c] -= 1; used += 1
        }
    }
    return used
}
```

<p class="dsa-note">Counting sort in place of a comparison sort.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">total 6, capacity [4, 3, 1, 5, 2] · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Box</th><th>need after</th><th>used</th></tr></thead><tbody><tr><td>5</td><td>1</td><td>1</td></tr><tr><td>4</td><td>−3</td><td>2</td></tr><tr class="hit"><td>(stop)</td><td>≤ 0</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort descending</td><td>O(m log m)</td><td>O(m)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counting</td><td>O(m + 50)</td><td>O(51)</td><td>Small value range</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fewest containers to reach a total when contents can be split → take the <b>largest first</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One box already big enough → 1 · every box needed → m.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1710 Maximum Units on a Truck · <a href="/notes/dsa/greedy/assign-cookies/">#455 Assign Cookies</a> · #2279 Maximum Bags With Full Capacity of Rocks</p></div><div class="tk hue-green"><span class="num">In one line</span><p>need = sum(apple); subtract capacities largest first; count until need ≤ 0.</p></div></div>
