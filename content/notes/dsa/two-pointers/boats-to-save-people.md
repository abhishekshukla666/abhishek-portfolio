---
{
 "title": "Boats to Save People",
 "lc": 881,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Opposite ends"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 9,
 "technique": "Heaviest + lightest if it fits",
 "description": "Each boat carries at most two people with total weight ≤ limit. Return the minimum number of boats to carry everyone.",
 "problem": [
  "Each boat carries <b>at most two people</b> with total weight ≤ <code>limit</code>. Return the <b>minimum</b> number of boats to carry everyone.",
  "Like a lift that takes two at most: the heaviest person always needs a ride, so let them take the lightest person along whenever there's room."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; 1 ≤ people[i] ≤ limit ≤ 3 × 10⁴."
 ],
 "example": "people = [1, 2], limit = 3       → 1\npeople = [3, 2, 2, 1], limit = 3 → 3\npeople = [3, 5, 3, 4], limit = 5 → 4",
 "exampleNote": "[3, 2, 2, 1]: (1, 2), (2), (3).",
 "approachCount": 3,
 "best": {
  "time": "O(n + limit)",
  "space": "O(limit)"
 },
 "prev": {
  "title": "4Sum",
  "url": "/notes/dsa/two-pointers/4sum/"
 },
 "next": {
  "title": "Valid Triangle Number",
  "url": "/notes/dsa/two-pointers/valid-triangle-number/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Heaviest picks the heaviest partner that fits" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> take the heaviest person; pair them with the heaviest remaining person who still fits, removing both from a sorted list.</p>

<ol><li>Sort.</li><li>Pop the heaviest.</li><li>Remove the heaviest partner with weight ≤ limit − heavy, if any.</li></ol>

```swift
func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    var a = people.sorted()
    var boats = 0
    while let heavy = a.popLast() {
        // heaviest remaining person who fits alongside
        if let k = a.lastIndex(where: { $0 + heavy <= limit }) {
            a.remove(at: k)
        }
        boats += 1
    }
    return boats
}
```

<p class="dsa-note">Correct, but each removal is O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sort, then two pointers" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the heaviest always boards. If even the lightest can't fit with them, nobody can, so they go alone. Otherwise put the lightest in too.</p>

<ol><li>Sort; i = lightest, j = heaviest.</li><li>a[i] + a[j] ≤ limit → i += 1.</li><li>j −= 1; boats += 1.</li></ol>

```swift
func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    let a = people.sorted()
    var i = 0, j = a.count - 1, boats = 0
    while i <= j {
        if a[i] + a[j] <= limit { i += 1 }  // lightest joins
        j -= 1                              // heaviest boards
        boats += 1
    }
    return boats
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Counting sort + the same greedy" time="O(n + limit)" space="O(limit)" >}}
<p><b>Idea.</b> weights are at most 3 × 10⁴, so count people by weight instead of sorting. Then run the same heaviest-plus-lightest greedy over the counts.</p>

<ol><li>count[w] = people of weight w.</li><li>hi = heaviest left boards; lo = lightest left joins if lo + hi ≤ limit.</li><li>Repeat until nobody is left.</li></ol>

```swift
func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    var count = [Int](repeating: 0, count: limit + 1)
    for w in people { count[w] += 1 }
    var lo = 1, hi = limit, left = people.count, boats = 0
    while left > 0 {
        while count[hi] == 0 { hi -= 1 }
        count[hi] -= 1; left -= 1              // heaviest
        while lo <= limit && count[lo] == 0 { lo += 1 }
        if left > 0 && lo + hi <= limit {      // lightest
            count[lo] -= 1; left -= 1
        }
        boats += 1
    }
    return boats
}
```

<p class="dsa-note">Linear when limit is small compared with n log n.</p><p class="dsa-why"><b>Why the greedy is optimal:</b> the heaviest person needs a boat anyway. If anyone can share it, the lightest can; and using the lightest leaves heavier people as free as possible for later boats. An exchange argument turns any optimal plan into this one.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">people = <code>[3, 2, 2, 1]</code>, limit = 3 · approach 2 (sorted: 1, 2, 2, 3)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>j</th><th>a[i] + a[j]</th><th>Boat</th><th>Boats</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>1 + 3 = 4 &gt; 3</td><td>3 alone</td><td>1</td></tr><tr><td>0</td><td>2</td><td>1 + 2 = 3</td><td>1 and 2</td><td>2</td></tr><tr class="hit"><td>1</td><td>1</td><td>same person</td><td>2 alone</td><td>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">When i = j, the last person rides alone.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Heaviest partner, list</td><td>O(n²)</td><td>O(n)</td><td>Shows the greedy</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Sort + two pointers</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counting + greedy</td><td>O(n + limit)</td><td>O(limit)</td><td>Small weight range</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pair items under a <b>capacity</b>, at most two per group → sort; the largest always goes, add the smallest if it fits.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Everyone at exactly limit → n boats · everyone tiny → ⌈n / 2⌉ · a single person · i = j at the end.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1877 Minimize Maximum Pair Sum in Array · #2410 Maximum Matching of Players With Trainers · <a href="/notes/dsa/greedy/assign-cookies/">#455 Assign Cookies</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; i = lightest, j = heaviest. If a[i] + a[j] ≤ limit, i++. Always j−−, boats++. O(n log n).</p></div></div>
