---
{
 "title": "First Bad Version",
 "lc": 278,
 "difficulty": "Easy",
 "tags": [
  "First true",
  "API calls"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 4,
 "technique": "Boundary of false…true",
 "description": "Versions 1…n; once a version is bad, every later one is bad. Using the API isBadVersion(v), find the first bad version with as few calls as possible.",
 "problem": [
  "Versions 1…n; once a version is bad, every later one is bad. Using the API <code>isBadVersion(v)</code>, find the first bad version with as few calls as possible.",
  "Like finding when a bug crept into a codebase by testing builds: test the middle build, and keep the half that still contains the switch from good to bad."
 ],
 "constraints": [
  "1 ≤ bad ≤ n ≤ 2³¹ − 1.",
  "The answer always exists."
 ],
 "example": "n = 5, bad = 4\nisBadVersion(3) → false\nisBadVersion(5) → true\nisBadVersion(4) → true\n→ 4",
 "exampleNote": "This is \"find the first true\" on a sorted boolean array.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) calls",
  "space": "O(1)"
 },
 "prev": {
  "title": "Search Insert Position",
  "url": "/notes/dsa/binary-search/search-insert-position/"
 },
 "next": {
  "title": "Guess Number Higher or Lower",
  "url": "/notes/dsa/binary-search/guess-number-higher-or-lower/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Test versions in order" time="O(n) calls" space="O(1)" >}}
<p><b>Idea.</b> call the API on 1, 2, 3… until it says bad.</p>

<ol><li>First v with isBadVersion(v) → return it.</li></ol>

```swift
class Solution: VersionControl {
    func firstBadVersion(_ n: Int) -> Int {
        var v = 1
        while !isBadVersion(v) { v += 1 }
        return v
    }
}
```

<p class="dsa-note">Up to 2 × 10⁹ calls.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search for the first true" time="O(log n) calls" space="O(1)" >}}
<p><b>Idea.</b> the answer is in [lo, hi]. A bad mid could be the first, so keep it (hi = mid); a good mid can't, so drop it (lo = mid + 1).</p>

<ol><li>lo = 1, hi = n; while lo &lt; hi.</li><li>isBadVersion(mid) → hi = mid; else lo = mid + 1.</li><li>Return lo.</li></ol>

```swift
class Solution: VersionControl {
    func firstBadVersion(_ n: Int) -> Int {
        var lo = 1, hi = n
        while lo < hi {
            let mid = lo + (hi - lo) / 2
            if isBadVersion(mid) { hi = mid } else { lo = mid + 1 }
        }
        return lo  // lo == hi: the first bad version
    }
}
```

<p class="dsa-note">At most 31 calls for n = 2³¹ − 1.</p><p class="dsa-why"><b>Why <code>lo &lt; hi</code> and hi = mid?</b> The answer is always inside [lo, hi]; stopping when they meet means no extra API call to confirm it. With lo ≤ hi you'd need to track the answer separately.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5, first bad = 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>isBadVersion(mid)</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>5</td><td>3</td><td>false</td><td>lo = 4</td></tr><tr><td>4</td><td>5</td><td>4</td><td>true</td><td>hi = 4</td></tr><tr class="hit"><td>4</td><td>4</td><td>—</td><td>—</td><td>→ 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Two API calls.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Test in order</td><td>O(n) calls</td><td>O(1)</td><td>Never at this size</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>First true</td><td>O(log n) calls</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A <b>monotone yes/no</b> over a range (false…false true…true) → binary search for the first true.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>First version bad · last version bad · n = 1 · huge n (use lo + (hi − lo) / 2).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a> · <a href="/notes/dsa/binary-search/guess-number-higher-or-lower/">#374 Guess Number Higher or Lower</a> · <a href="/notes/dsa/binary-search/koko-eating-bananas/">#875 Koko Eating Bananas</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 1, hi = n; while lo < hi: bad(mid) ? hi = mid : lo = mid + 1. Return lo.</p></div></div>
