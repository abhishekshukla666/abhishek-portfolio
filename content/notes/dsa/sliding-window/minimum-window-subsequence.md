---
{
 "title": "Minimum Window Subsequence",
 "lc": 727,
 "difficulty": "Hard",
 "tags": [
  "Forward + backward",
  "DP"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (shortest window)",
 "weight": 18,
 "technique": "Match forward, tighten backward",
 "description": "Return the shortest substring W of s1 such that s2 is a subsequence of W (in order, gaps allowed). On ties, return the leftmost; if none, \"\".",
 "problem": [
  "Return the shortest substring W of <code>s1</code> such that <code>s2</code> is a <b>subsequence</b> of W (in order, gaps allowed). On ties, return the leftmost; if none, \"\".",
  "Like spotting a word written in order across a long banner: find where the last letter completes it, then walk back to the latest possible first letter."
 ],
 "constraints": [
  "1 ≤ |s1| ≤ 2 × 10⁴; 1 ≤ |s2| ≤ 100; lowercase.",
  "LeetCode Premium."
 ],
 "example": "s1 = \"abcdebdde\", s2 = \"bde\"\n→ \"bcde\"\n  (\"bdde\" is the same length but later)",
 "exampleNote": "Order matters, unlike Minimum Window Substring.",
 "approachCount": 3,
 "best": {
  "time": "O(n · m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Window Substring",
  "url": "/notes/dsa/sliding-window/minimum-window-substring/"
 },
 "next": {
  "title": "Subarray Product Less Than K",
  "url": "/notes/dsa/sliding-window/subarray-product-less-than-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Match forward from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each position holding s2[0], walk forward matching s2 greedily; the first full match gives the shortest window starting there.</p>

<ol><li>Skip starts that aren't s2[0].</li><li>Greedy match forward.</li><li>Keep the shortest (strict &lt; keeps the leftmost).</li></ol>

```swift
func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8)
    var bestL = 0, bestLen = Int.max
    for i in s.indices where s[i] == t[0] {
        var k = 0, j = i
        while j < s.count {
            if s[j] == t[k] {
                k += 1
                if k == t.count { break }
            }
            j += 1
        }
        if k == t.count && j - i + 1 < bestLen {
            bestL = i; bestLen = j - i + 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">Quadratic in |s1|.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="DP: latest start for each prefix of s2" time="O(n · m)" space="O(m)" >}}
<p><b>Idea.</b> start[j] = the latest index where a window ending here can start and still contain s2[0..&lt;j] in order. When s[r] == s2[j − 1], start[j] inherits start[j − 1].</p>

<ol><li>Before processing r, start[0] = r.</li><li>For j from m down to 1: on a match, start[j] = start[j − 1].</li><li>start[m] ≠ −1 → window start[m]…r.</li></ol>

```swift
func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8), m = t.count
    var start = [Int](repeating: -1, count: m + 1)
    var bestL = 0, bestLen = Int.max
    start[0] = 0
    for r in s.indices {
        for j in stride(from: m, through: 1, by: -1)
        where s[r] == t[j - 1] {
            start[j] = start[j - 1]
        }
        start[0] = r + 1
        if start[m] != -1 && r - start[m] + 1 < bestLen {
            bestL = start[m]; bestLen = r - start[m] + 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">One row of the 2D table, updated right to left.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Forward to match, backward to tighten" time="O(n · m)" space="O(1)" >}}
<p><b>Idea.</b> scan forward until all of s2 is matched (that fixes the end). Then scan backward from the end matching s2 in reverse; this finds the latest start for that end. Resume just after that start.</p>

<ol><li>Forward: advance k on matches until k == m.</li><li>Backward from end: match s2 right to left → start.</li><li>Record; continue from start + 1.</li></ol>

```swift
func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8)
    var bestL = 0, bestLen = Int.max, i = 0
    while i < s.count {
        var k = 0
        while i < s.count {  // forward: complete the match
            if s[i] == t[k] {
                k += 1
                if k == t.count { break }
            }
            i += 1
        }
        if i == s.count { break }
        let end = i
        k = t.count - 1
        while k >= 0 {  // backward: latest possible start
            if s[i] == t[k] { k -= 1 }
            i -= 1
        }
        i += 1
        if end - i + 1 < bestLen { bestL = i; bestLen = end - i + 1 }
        i += 1  // look for windows starting after this one
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">No extra memory; usually much faster than the worst case.</p><p class="dsa-why"><b>Why scan backwards?</b> The forward pass finds the earliest end but not the best start: greedy forward matching can start too early. Matching s2 backwards from the end picks the latest start for that end, which is the shortest window ending there.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s1 = <code>"abcdebdde"</code>, s2 = <code>"bde"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Round</th><th>Forward ends at</th><th>Backward start</th><th>Window</th><th>best</th></tr></thead><tbody><tr><td>1</td><td class=mono>4 (e)</td><td class=mono>1 (b)</td><td class=mono>bcde (4)</td><td class=mono>bcde</td></tr><tr><td>2</td><td class=mono>8 (e)</td><td class=mono>5 (b)</td><td class=mono>bdde (4)</td><td class=mono>bcde (tie keeps leftmost)</td></tr><tr class="hit"><td>3</td><td class=mono>no full match</td><td class=mono>—</td><td class=mono>—</td><td class=mono>"bcde" ✓</td></tr></tbody></table></div>

<p class="dsa-note">Strict &lt; on the length keeps the earlier of two equal windows.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Forward from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>DP (latest start)</td><td>O(n · m)</td><td>O(m)</td><td>Systematic</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Forward + backward</td><td>O(n · m)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest window containing a pattern <b>as a subsequence</b> → match forward to an end, then backward to the latest start.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No match → "" · ties → leftmost · s2 of length 1 → that character · repeated letters in s2.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a> · <a href="/notes/dsa/two-pointers/is-subsequence/">#392 Is Subsequence</a> · <a href="/notes/dsa/hashing-and-frequency-counting/number-of-matching-subsequences/">#792 Number of Matching Subsequences</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Forward until s2 is fully matched (end). Backward from end matching s2 in reverse (start). Record; resume at start + 1.</p></div></div>
