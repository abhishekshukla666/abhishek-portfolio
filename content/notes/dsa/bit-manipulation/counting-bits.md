---
{
 "title": "Counting Bits",
 "lc": 338,
 "difficulty": "Easy",
 "tags": [
  "DP on bits",
  "Reuse answers"
 ],
 "chapter": "Bit Manipulation",
 "chapterNum": "10",
 "chapterSlug": "bit-manipulation",
 "hue": "teal",
 "subtopic": "Bit counting",
 "weight": 5,
 "technique": "ans[i] = ans[i >> 1] + (i & 1)",
 "description": "For every i from 0 to n, return how many 1 bits i has.",
 "problem": [
  "For every i from 0 to n, return how many 1 bits i has.",
  "Like filling in a times table: every row can be built from a smaller row you've already filled in."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁵.",
  "Follow-up: O(n) without a built-in popcount."
 ],
 "example": "Input:  n = 5\nOutput: [0, 1, 1, 2, 1, 2]",
 "exampleNote": "0 = 000, 1 = 001, 2 = 010, 3 = 011, 4 = 100, 5 = 101.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Number of 1 Bits",
  "url": "/notes/dsa/bit-manipulation/number-of-1-bits/"
 },
 "next": {
  "title": "Hamming Distance",
  "url": "/notes/dsa/bit-manipulation/hamming-distance/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Popcount each number" time="O(n log n)" space="O(1) extra" >}}
<p><b>Idea.</b> count the bits of every i separately with Kernighan's loop.</p>

<ol><li>For each i: clear bits until 0, counting.</li></ol>

```swift
func countBits(_ n: Int) -> [Int] {
    (0...n).map { i in
        var x = i, c = 0
        while x != 0 { x &= x - 1; c += 1 }
        return c
    }
}
```

<p class="dsa-note">Recomputes work shared between numbers.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Drop the last bit: i >> 1" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> i and i &gt;&gt; 1 share every bit except the last one. So <code>ans[i] = ans[i &gt;&gt; 1] + (i &amp; 1)</code>, and i &gt;&gt; 1 is already computed.</p>

<ol><li><code>ans[0] = 0</code>.</li><li><code>ans[i] = ans[i &gt;&gt; 1] + (i &amp; 1)</code>.</li></ol>

```swift
func countBits(_ n: Int) -> [Int] {
    var ans = [Int](repeating: 0, count: n + 1)
    for i in stride(from: 1, through: n, by: 1) {
        ans[i] = ans[i >> 1] + (i & 1)  // drop the last bit
    }
    return ans
}
```

<p class="dsa-note">Each answer is one lookup and one add.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Drop the lowest set bit: i & (i − 1)" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> <code>i &amp; (i − 1)</code> is i with its lowest 1 bit cleared: a smaller number with exactly one fewer 1 bit.</p>

<ol><li><code>ans[i] = ans[i &amp; (i - 1)] + 1</code>.</li></ol>

```swift
func countBits(_ n: Int) -> [Int] {
    var ans = [Int](repeating: 0, count: n + 1)
    for i in stride(from: 1, through: n, by: 1) {
        ans[i] = ans[i & (i - 1)] + 1  // one fewer set bit
    }
    return ans
}
```

<p class="dsa-note">Same O(n); a different recurrence worth knowing.</p><p class="dsa-why"><b>Swift trap:</b> <code>for i in 1...n</code> crashes when n = 0, because 1...0 is an invalid range. <code>stride(from: 1, through: n, by: 1)</code> is simply empty instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Binary</th><th>i &gt;&gt; 1</th><th>i &amp; 1</th><th>ans[i]</th></tr></thead><tbody><tr><td>0</td><td class=mono>000</td><td class=mono>—</td><td class=mono>—</td><td class=mono>0</td></tr><tr><td>1</td><td class=mono>001</td><td class=mono>0</td><td class=mono>1</td><td class=mono>0 + 1 = 1</td></tr><tr><td>2</td><td class=mono>010</td><td class=mono>1</td><td class=mono>0</td><td class=mono>1 + 0 = 1</td></tr><tr><td>3</td><td class=mono>011</td><td class=mono>1</td><td class=mono>1</td><td class=mono>1 + 1 = 2</td></tr><tr><td>4</td><td class=mono>100</td><td class=mono>2</td><td class=mono>0</td><td class=mono>1 + 0 = 1</td></tr><tr class="hit"><td>5</td><td class=mono>101</td><td class=mono>2</td><td class=mono>1</td><td class=mono>1 + 1 = 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each row only looks back at a row about half its size.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Popcount each</td><td>O(n log n)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>ans[i >> 1] + (i & 1)</td><td>O(n)</td><td>O(1) extra</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>ans[i & (i − 1)] + 1</td><td>O(n)</td><td>O(1) extra</td><td>Alternative recurrence</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Answers for every number 0…n → <b>DP</b> where i's answer comes from a smaller number (<code>i &gt;&gt; 1</code> or <code>i &amp; (i − 1)</code>).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → [0] (avoid <code>1...0</code>) · powers of two have 1 bit · the output array itself doesn't count as extra space.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/bit-manipulation/number-of-1-bits/">#191 Number of 1 Bits</a> · <a href="/notes/dsa/bit-manipulation/hamming-distance/">#461 Hamming Distance</a> · #1356 Sort Integers by The Number of 1 Bits</p></div><div class="tk hue-green"><span class="num">In one line</span><p>ans[0] = 0; ans[i] = ans[i >> 1] + (i & 1). O(n). Loop with stride so n = 0 is safe.</p></div></div>
