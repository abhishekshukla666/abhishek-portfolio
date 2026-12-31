---
{
 "title": "Longest Repeating Character Replacement",
 "lc": 424,
 "difficulty": "Medium",
 "tags": [
  "Variable window",
  "Max frequency"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 9,
 "technique": "len − maxFreq ≤ k",
 "description": "You may change at most k characters of s to any uppercase letter. Return the length of the longest substring of one repeated letter you can get.",
 "problem": [
  "You may change at most <b>k</b> characters of <code>s</code> to any uppercase letter. Return the length of the longest substring of one repeated letter you can get.",
  "Like repainting fence planks: keep the most common colour and repaint the rest. A stretch works if the planks to repaint are at most k."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; uppercase letters; 0 ≤ k ≤ n."
 ],
 "example": "\"ABAB\",    k = 2 → 4\n\"AABABBA\", k = 1 → 4   (\"AABA\" → \"AAAA\")",
 "exampleNote": "A window is fixable when length − (count of its most common letter) ≤ k.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Substring Without Repeating Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-without-repeating-characters/"
 },
 "next": {
  "title": "Max Consecutive Ones III",
  "url": "/notes/dsa/sliding-window/max-consecutive-ones-iii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every start, grow with counts" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend and keep counts plus the max count; the window is fixable while length − maxCount ≤ k.</p>

<ol><li>Reset counts per start.</li><li>Extend; update maxCount.</li><li>Fixable → record the length.</li></ol>

```swift
func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var count = [Int](repeating: 0, count: 26), maxF = 0
        for j in i..<a.count {
            let c = Int(a[j]) - 65
            count[c] += 1
            maxF = max(maxF, count[c])
            if (j - i + 1) - maxF <= k { best = max(best, j - i + 1) }
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shrink while not fixable" time="O(26 · n)" space="O(1)" >}}
<p><b>Idea.</b> grow r; while the window needs more than k changes, drop a[l]. Recompute the max count from the 26 counters.</p>

<ol><li>count[a[r]] += 1.</li><li>While len − count.max() &gt; k: drop a[l].</li><li>Record r − l + 1.</li></ol>

```swift
func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    var l = 0, best = 0
    for r in a.indices {
        count[Int(a[r]) - 65] += 1
        while (r - l + 1) - count.max()! > k {
            count[Int(a[l]) - 65] -= 1
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">The textbook variable window.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Never-shrinking window" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the answer only improves when the max count grows. So keep the window's size as the best so far: when it isn't fixable, slide it one step (l += 1) instead of shrinking. The final size is the answer.</p>

<ol><li>maxF = max(maxF, count[a[r]]).</li><li>len − maxF &gt; k → drop a[l], l += 1 (size stays).</li><li>Return n − l.</li></ol>

```swift
func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    var l = 0, maxF = 0
    for r in a.indices {
        let c = Int(a[r]) - 65
        count[c] += 1
        maxF = max(maxF, count[c])
        if (r - l + 1) - maxF > k {  // slide, don't shrink
            count[Int(a[l]) - 65] -= 1
            l += 1
        }
    }
    return a.count - l  // the window's final size
}
```

<p class="dsa-note">maxF may be stale (too high) after sliding; that's fine.</p><p class="dsa-why"><b>Why a stale maxF is safe:</b> a bigger window needs a bigger maxF. While maxF is unchanged, the window just slides at its best size; it grows only when some letter's count beats the old maxF.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"AABABBA"</code>, k = 1 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>c</th><th>maxF</th><th>Action</th><th>l</th><th>Size</th></tr></thead><tbody><tr><td>0–3</td><td>A A B A</td><td>3</td><td>grow</td><td>0</td><td>4</td></tr><tr><td>4</td><td>B</td><td>3</td><td>5 − 3 &gt; 1 → slide</td><td>1</td><td>4</td></tr><tr><td>5</td><td>B</td><td>3</td><td>slide</td><td>2</td><td>4</td></tr><tr class="hit"><td>6</td><td>A</td><td>3</td><td>slide</td><td>3</td><td>4 → 7 − 3 = 4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Once the size reaches 4 it never shrinks; it would grow only if a letter reached count 4.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shrink, max of 26</td><td>O(26 · n)</td><td>O(1)</td><td>Textbook window</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Never shrink</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest window after at most k changes" → valid when <b>length − maxFreq ≤ k</b>; the window can slide instead of shrink.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → longest run · k ≥ n → n · one letter only · ties for most frequent.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/max-consecutive-ones-iii/">#1004 Max Consecutive Ones III</a> · #2024 Maximize the Confusion of an Exam · <a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 Longest Substring with At Most K Distinct Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>count[a[r]]++, maxF = max; if len − maxF > k: drop a[l], l++. Answer n − l. O(n).</p></div></div>
