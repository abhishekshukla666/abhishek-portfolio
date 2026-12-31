---
{
 "title": "Queue Reconstruction by Height",
 "lc": 406,
 "difficulty": "Medium",
 "tags": [
  "Sorting",
  "Greedy insertion"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Sort and match",
 "weight": 4,
 "technique": "Tallest first, insert at index k",
 "description": "people[i] = [h, k]: a person of height h with exactly k people of height ≥ h in front. Rebuild the queue.",
 "problem": [
  "<code>people[i] = [h, k]</code>: a person of height h with exactly k people of height ≥ h in front. Rebuild the queue.",
  "Shorter people are invisible to taller ones. So place the tallest first: their k is exact among the people already placed. Every shorter person inserted later at their own index k doesn't change anyone's count."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; 0 ≤ h ≤ 10⁶; a valid queue exists."
 ],
 "example": "[[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]\n→ [[5,0], [7,0], [5,2], [6,1], [4,4], [7,1]]",
 "exampleNote": "[6,1]: only [7,0] in front is at least 6 tall.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Most Profit Assigning Work",
  "url": "/notes/dsa/greedy/most-profit-assigning-work/"
 },
 "next": {
  "title": "Jump Game",
  "url": "/notes/dsa/greedy/jump-game/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Slots" hue="blue" title="Shortest first, fill the k-th empty slot" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> the shortest person sees everyone else as taller or equal. Leaving exactly k empty slots in front of them reserves room for those people.</p>

<ol><li>Sort by height ascending; equal heights: larger k first.</li><li>For each person, skip k empty slots and take the next empty one.</li></ol>

```swift
func reconstructQueue(_ people: [[Int]]) -> [[Int]] {
    let order = people.sorted {            // short first, big k first
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var out = [[Int]?](repeating: nil, count: people.count)
    for p in order {
        var skip = p[1]                     // leave k empty slots
        for i in out.indices where out[i] == nil {
            if skip == 0 { out[i] = p; break }
            skip -= 1
        }
    }
    return out.map { $0! }
}
```

<p class="dsa-note">Equal heights with larger k go first so they don't steal slots the smaller k needs.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Tallest first, insert at index k" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> everyone already placed is at least as tall, so inserting at index k gives exactly k taller people in front. Shorter people added later never count for anyone placed before.</p>

<ol><li>Sort by height descending; equal heights: smaller k first.</li><li>Insert each person at index k.</li></ol>

```swift
func reconstructQueue(_ people: [[Int]]) -> [[Int]] {
    let order = people.sorted {            // tall first, small k first
        $0[0] != $1[0] ? $0[0] > $1[0] : $0[1] < $1[1]
    }
    var out: [[Int]] = []
    for p in order { out.insert(p, at: p[1]) }
    return out
}
```

<p class="dsa-note">Two lines of logic. An order-statistics tree makes it O(n log n), rarely worth it.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">sorted: [7,0] [7,1] [6,1] [5,0] [5,2] [4,4] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Insert</th><th>At</th><th>Queue</th></tr></thead><tbody><tr><td>[7,0]</td><td class=mono>0</td><td class=mono>[7,0]</td></tr><tr><td>[7,1]</td><td class=mono>1</td><td class=mono>[7,0] [7,1]</td></tr><tr><td>[6,1]</td><td class=mono>1</td><td class=mono>[7,0] [6,1] [7,1]</td></tr><tr><td>[5,0]</td><td class=mono>0</td><td class=mono>[5,0] [7,0] [6,1] [7,1]</td></tr><tr><td>[5,2]</td><td class=mono>2</td><td class=mono>[5,0] [7,0] [5,2] [6,1] [7,1]</td></tr><tr class="hit"><td>[4,4]</td><td class=mono>4</td><td class=mono>[5,0] [7,0] [5,2] [6,1] [4,4] [7,1] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Shortest, empty slots</td><td>O(n²)</td><td>O(n)</td><td>Same idea, mirrored</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Tallest, insert at k</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Each item states how many <b>bigger</b> items are before it → place the biggest first; smaller ones never disturb them.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All the same height → order by k · a single person · equal heights must be ordered by k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-data-structures/count-of-smaller-numbers-after-self/">#315 Count of Smaller Numbers After Self</a> · #1996 The Number of Weak Characters in the Game · #2179 Count Good Triplets in an Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort (h desc, k asc); insert each at index k.</p></div></div>
