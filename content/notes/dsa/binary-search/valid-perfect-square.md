---
{
 "title": "Valid Perfect Square",
 "lc": 367,
 "difficulty": "Easy",
 "tags": [
  "Search a number",
  "Newton"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 2,
 "technique": "Binary search on the root",
 "description": "Is num a perfect square? Don't use a built-in square root.",
 "problem": [
  "Is <code>num</code> a perfect square? Don't use a built-in square root.",
  "Like guessing a side length: try a middle value, square it, and halve the range of possible sides until one fits exactly or none can."
 ],
 "constraints": [
  "1 ≤ num ≤ 2³¹ − 1."
 ],
 "example": "16 → true   (4 × 4)\n14 → false\n1  → true",
 "exampleNote": "The search space is the answer itself: 1…num.",
 "approachCount": 3,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Binary Search",
  "url": "/notes/dsa/binary-search/binary-search/"
 },
 "next": {
  "title": "Search Insert Position",
  "url": "/notes/dsa/binary-search/search-insert-position/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try roots upward" time="O(√n)" space="O(1)" >}}
<p><b>Idea.</b> increase i until i · i reaches num.</p>

<ol><li>While i · i &lt; num: i += 1.</li><li>Equal → true.</li></ol>

```swift
func isPerfectSquare(_ num: Int) -> Bool {
    var i = 1
    while i * i < num { i += 1 }
    return i * i == num
}
```

<p class="dsa-note">About 46,000 steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Binary search on the root" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> mid · mid grows with mid, so binary search for a mid whose square is exactly num.</p>

<ol><li>lo = 1, hi = num.</li><li>Square equal → true; too small → lo = mid + 1; too big → hi = mid − 1.</li></ol>

```swift
func isPerfectSquare(_ num: Int) -> Bool {
    var lo = 1, hi = num
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        let square = mid * mid  // ≤ 2^62: fits a 64-bit Int
        if square == num { return true }
        if square < num { lo = mid + 1 } else { hi = mid - 1 }
    }
    return false
}
```

<p class="dsa-note">Searching a number range, not an array.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Newton's method" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> start at x = num and repeatedly replace x with (x + num / x) / 2, the average of x and num / x. It drops toward √num very quickly; stop when x · x ≤ num.</p>

<ol><li>x = num.</li><li>While x · x &gt; num: x = (x + num / x) / 2.</li><li>x · x == num?</li></ol>

```swift
func isPerfectSquare(_ num: Int) -> Bool {
    var x = num
    while x * x > num {
        x = (x + num / x) / 2
    }
    return x * x == num
}
```

<p class="dsa-note">Integer division makes it settle on ⌊√num⌋.</p><p class="dsa-why"><b>Overflow note:</b> with num up to 2³¹ − 1, mid · mid and x · x stay below 2⁶² in Swift's 64-bit Int. In Java or C++ with int, compare mid with num / mid instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">num = <code>16</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>x · x &gt; 16?</th><th>Next x = (x + 16 / x) / 2</th></tr></thead><tbody><tr><td>16</td><td>yes</td><td>(16 + 1) / 2 = 8</td></tr><tr><td>8</td><td>yes</td><td>(8 + 2) / 2 = 5</td></tr><tr><td>5</td><td>yes</td><td>(5 + 3) / 2 = 4</td></tr><tr class="hit"><td>4</td><td>no (16)</td><td>stop → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Four steps; binary search would take about four as well, but Newton converges much faster on large numbers.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Try roots</td><td>O(√n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Newton</td><td>O(log n)</td><td>O(1)</td><td>Fast follow-up</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Find an integer x with a monotone property" → <b>binary search on the value</b>, not on an array.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>num = 1 · large num (overflow in 32-bit) · just below / above a square.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#69 Sqrt(x) · #633 Sum of Square Numbers · #441 Arranging Coins</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Binary search mid in 1…num on mid · mid; or Newton: x = (x + num / x) / 2 while x · x > num.</p></div></div>
