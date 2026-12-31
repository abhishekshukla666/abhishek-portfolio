---
{
 "title": "Maximum Number of Vowels in a Substring of Given Length",
 "lc": 1456,
 "difficulty": "Medium",
 "tags": [
  "Fixed window",
  "Running count"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 2,
 "technique": "Count in, count out",
 "description": "Return the maximum number of vowels (a, e, i, o, u) in any substring of s of length k.",
 "problem": [
  "Return the maximum number of vowels (a, e, i, o, u) in any substring of <code>s</code> of length <b>k</b>.",
  "Like a window on a moving train: count the vowels you can see, add the one coming into view, subtract the one leaving."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; lowercase letters."
 ],
 "example": "\"abciiidef\", k = 3 → 3   (\"iii\")\n\"aeiou\",     k = 2 → 2\n\"leetcode\",  k = 3 → 2",
 "exampleNote": "Once the count reaches k you can stop early: it can't go higher.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Average Subarray I",
  "url": "/notes/dsa/sliding-window/maximum-average-subarray-i/"
 },
 "next": {
  "title": "Maximum Sum of Distinct Subarrays With Length K",
  "url": "/notes/dsa/sliding-window/maximum-sum-of-distinct-subarrays-with-length-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count every window" time="O(n · k)" space="O(1)" >}}
<p><b>Idea.</b> for each start, count the vowels in the next k letters.</p>

<ol><li>For each window: count vowels.</li><li>Keep the max.</li></ol>

```swift
func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var best = 0
    for i in 0...(a.count - k) {
        best = max(best, a[i..<(i + k)].filter(vowels.contains).count)
    }
    return best
}
```

<p class="dsa-note">10¹⁰ steps when k ≈ n / 2.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix vowel counts" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> prefix[i] = vowels among the first i letters; each window is one subtraction.</p>

<ol><li>Build prefix counts.</li><li>Max of prefix[i + k] − prefix[i].</li></ol>

```swift
func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var prefix = [0]
    for c in a { prefix.append(prefix.last! + (vowels.contains(c) ? 1 : 0)) }
    var best = 0
    for i in 0...(a.count - k) {
        best = max(best, prefix[i + k] - prefix[i])
    }
    return best
}
```

<p class="dsa-note">Extra array of n + 1 Ints.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Slide a running count" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> add 1 if the entering letter is a vowel, subtract 1 if the leaving one was.</p>

<ol><li>count += isVowel(a[i]).</li><li>If i ≥ k: count −= isVowel(a[i − k]).</li><li>From i = k − 1 on, track the max.</li></ol>

```swift
func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var count = 0, best = 0
    for i in a.indices {
        if vowels.contains(a[i]) { count += 1 }
        if i >= k && vowels.contains(a[i - k]) { count -= 1 }
        if i >= k - 1 { best = max(best, count) }
        if best == k { return k }  // can't do better
    }
    return best
}
```

<p class="dsa-note">One pass, two checks per step.</p><p class="dsa-why"><b>Swift detail:</b> <code>Set("aeiou".utf8)</code> is a <code>Set&lt;UInt8&gt;</code>, so the check compares bytes. A <code>switch</code> on the byte works just as well.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abciiidef"</code>, k = 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Window</th><th>count</th><th>best</th></tr></thead><tbody><tr><td>2</td><td class=mono>abc</td><td class=mono>1</td><td class=mono>1</td></tr><tr><td>3</td><td class=mono>bci</td><td class=mono>1</td><td class=mono>1</td></tr><tr><td>4</td><td class=mono>cii</td><td class=mono>2</td><td class=mono>2</td></tr><tr class="hit"><td>5</td><td class=mono>iii</td><td class=mono>3</td><td class=mono>3 = k → return 3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The early exit skips the rest of the string.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count each window</td><td>O(n · k)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix counts</td><td>O(n)</td><td>O(n)</td><td>Many queries</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running count</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed-length window, count of items with a property → <b>running count</b>, +1 in, −1 out.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = n · no vowels → 0 · all vowels → k (early exit) · k = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/maximum-average-subarray-i/">#643 Maximum Average Subarray I</a> · #1876 Substrings of Size Three with Distinct Characters · #2379 Minimum Recolors to Get K Consecutive Black Blocks</p></div><div class="tk hue-green"><span class="num">In one line</span><p>count += vowel(a[i]); if i ≥ k, count −= vowel(a[i − k]); from i = k − 1 track the max. O(n).</p></div></div>
