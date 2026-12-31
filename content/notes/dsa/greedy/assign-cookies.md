---
{
 "title": "Assign Cookies",
 "lc": 455,
 "difficulty": "Easy",
 "tags": [
  "Sorting",
  "Two pointers"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Sort and match",
 "weight": 1,
 "technique": "Smallest cookie that satisfies the least greedy child",
 "description": "Child i is content with a cookie of size at least g[i]; each child gets at most one cookie. Return the most children that can be made content.",
 "problem": [
  "Child i is content with a cookie of size at least <code>g[i]</code>; each child gets at most one cookie. Return the most children that can be made content.",
  "Sort both lists. The least greedy child is the easiest to please, and the smallest cookie that pleases them is the one we lose least by spending. Walking cookies in order, give each to the next child if it is big enough."
 ],
 "constraints": [
  "1 ≤ g.length ≤ 3 · 10⁴; 0 ≤ s.length ≤ 3 · 10⁴; values up to 2³¹ − 1."
 ],
 "example": "g = [1, 2, 3], s = [1, 1] → 1\ng = [1, 2], s = [1, 2, 3] → 2",
 "exampleNote": "Two cookies of size 1 can only please the child with greed 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n log n + m log m)",
  "space": "O(n + m) for the sorted copies"
 },
 "prev": null,
 "next": {
  "title": "Apple Redistribution into Boxes",
  "url": "/notes/dsa/greedy/apple-redistribution-into-boxes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="For each child, take the smallest cookie that fits" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> go through children from least greedy, and remove the first sorted cookie that is big enough.</p>

<ol><li>Sort cookies and children.</li><li>For each child: <code>firstIndex</code> of a cookie ≥ greed; remove it and count.</li></ol>

```swift
func findContentChildren(_ g: [Int], _ s: [Int]) -> Int {
    var cookies = s.sorted(), count = 0
    for greed in g.sorted() {
        if let i = cookies.firstIndex(where: { $0 >= greed }) {
            cookies.remove(at: i)
            count += 1
        }
    }
    return count
}
```

<p class="dsa-note">Correct, but each search and removal is linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort both, two pointers" time="O(n log n + m log m)" space="O(n + m) for the sorted copies" >}}
<p><b>Idea.</b> walk cookies from small to large. If the current cookie pleases the current child, both move on; if not, that cookie is too small for every remaining child, so skip it.</p>

<ol><li>Sort g and s.</li><li>For each cookie: if <code>cookie ≥ g[child]</code>, child += 1.</li><li>Return child.</li></ol>

```swift
func findContentChildren(_ g: [Int], _ s: [Int]) -> Int {
    let g = g.sorted(), s = s.sorted()
    var child = 0
    for cookie in s where child < g.count && cookie >= g[child] {
        child += 1                      // this cookie pleases them
    }
    return child
}
```

<p class="dsa-note">Each cookie and child is looked at once after sorting.</p><p class="dsa-why"><b>Why is this optimal?</b> Swapping any assignment to give the smallest sufficient cookie to the least greedy child never lowers the count.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">g = [1, 2], s = [1, 2, 3] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Cookie</th><th>Child needs</th><th>Fits?</th><th>child</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>yes</td><td>1</td></tr><tr><td>2</td><td>2</td><td>yes</td><td>2</td></tr><tr class="hit"><td>3</td><td>—</td><td>no child left</td><td>2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Search per child</td><td>O(n·m)</td><td>O(m)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + two pointers</td><td>O(n log n)</td><td>O(n + m)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Match items to requirements, <b>one each</b>, to maximise matches → sort both, pair the smallest sufficient item with the smallest need.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No cookies → 0 · all cookies too small → 0 · more cookies than children → at most n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/boats-to-save-people/">#881 Boats to Save People</a> · <a href="/notes/dsa/greedy/most-profit-assigning-work/">#826 Most Profit Assigning Work</a> · #2410 Maximum Matching of Players With Trainers</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort both; for each cookie, if it covers g[child], child += 1.</p></div></div>
