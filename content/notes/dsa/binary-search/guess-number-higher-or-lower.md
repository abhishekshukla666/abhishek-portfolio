---
{
 "title": "Guess Number Higher or Lower",
 "lc": 374,
 "difficulty": "Easy",
 "tags": [
  "Interactive",
  "Three-way answer"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 5,
 "technique": "Narrow by the hint",
 "description": "A number was picked from 1…n. The API guess(num) returns −1 if num is higher than the pick, 1 if it's lower, and 0 if it's right. Find the pick.",
 "problem": [
  "A number was picked from 1…n. The API <code>guess(num)</code> returns −1 if num is higher than the pick, 1 if it's lower, and 0 if it's right. Find the pick.",
  "The classic party game: each answer of \"higher\" or \"lower\" throws away half of the remaining numbers."
 ],
 "constraints": [
  "1 ≤ pick ≤ n ≤ 2³¹ − 1.",
  "Careful: −1 means <b>your guess</b> is too high."
 ],
 "example": "n = 10, pick = 6\nguess(5) → 1   (go higher)\nguess(8) → -1  (go lower)\nguess(6) → 0\n→ 6",
 "exampleNote": "The sign describes the pick relative to your guess.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) calls",
  "space": "O(1)"
 },
 "prev": {
  "title": "First Bad Version",
  "url": "/notes/dsa/binary-search/first-bad-version/"
 },
 "next": {
  "title": "Find Smallest Letter Greater Than Target",
  "url": "/notes/dsa/binary-search/find-smallest-letter-greater-than-target/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Guess 1, 2, 3, …" time="O(n) calls" space="O(1)" >}}
<p><b>Idea.</b> ask every number in order until the API says 0.</p>

<ol><li>guess(v) == 0 → return v.</li></ol>

```swift
class Solution: GuessGame {
    func guessNumber(_ n: Int) -> Int {
        var v = 1
        while guess(v) != 0 { v += 1 }
        return v
    }
}
```

<p class="dsa-note">Wastes the higher/lower hints.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search with the hint" time="O(log n) calls" space="O(1)" >}}
<p><b>Idea.</b> guess the middle; the answer tells you which half to keep.</p>

<ol><li>0 → done.</li><li>−1 (too high) → hi = mid − 1.</li><li>1 (too low) → lo = mid + 1.</li></ol>

```swift
class Solution: GuessGame {
    func guessNumber(_ n: Int) -> Int {
        var lo = 1, hi = n
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            switch guess(mid) {
            case 0: return mid
            case -1: hi = mid - 1  // mid is too high
            default: lo = mid + 1  // mid is too low
            }
        }
        return -1  // unreachable: a pick always exists
    }
}
```

<p class="dsa-note">Store the API result once per step.</p><p class="dsa-why"><b>Why not ternary search?</b> Splitting into thirds needs two calls per step to cut the range to a third, which is more calls overall than binary search's one call per half.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 10, pick = 6 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>guess(mid)</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>10</td><td>5</td><td>1</td><td>lo = 6</td></tr><tr><td>6</td><td>10</td><td>8</td><td>−1</td><td>hi = 7</td></tr><tr class="hit"><td>6</td><td>7</td><td>6</td><td>0</td><td>→ 6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Three calls.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Guess in order</td><td>O(n) calls</td><td>O(1)</td><td>Never</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary search</td><td>O(log n) calls</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>An oracle that says <b>higher / lower / equal</b> → closed-interval binary search on its answer.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>pick = 1 or n · n = 1 · reading −1 the wrong way round.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/first-bad-version/">#278 First Bad Version</a> · #375 Guess Number Higher or Lower II · <a href="/notes/dsa/binary-search/binary-search/">#704 Binary Search</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 1, hi = n; switch guess(mid): 0 → mid, −1 → hi = mid − 1, 1 → lo = mid + 1.</p></div></div>
