---
{
 "title": "Find All Anagrams in a String",
 "lc": 438,
 "difficulty": "Medium",
 "tags": [
  "Fixed window",
  "Count matching"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 4,
 "technique": "Window counts vs pattern counts",
 "description": "Return the start indices of every substring of s that is an anagram of p.",
 "problem": [
  "Return the start indices of every substring of <code>s</code> that is an <b>anagram</b> of <code>p</code>.",
  "Like sliding a stencil the size of p along s and checking whether the letters under it are p's letters in any order."
 ],
 "constraints": [
  "1 ≤ |s|, |p| ≤ 3 × 10⁴; lowercase letters."
 ],
 "example": "s = \"cbaebabacd\", p = \"abc\"\n→ [0, 6]   (\"cba\", \"bac\")\n\ns = \"abab\", p = \"ab\" → [0, 1, 2]",
 "exampleNote": "Windows can overlap.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Sum of Distinct Subarrays With Length K",
  "url": "/notes/dsa/sliding-window/maximum-sum-of-distinct-subarrays-with-length-k/"
 },
 "next": {
  "title": "Permutation in String",
  "url": "/notes/dsa/sliding-window/permutation-in-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort each window" time="O(n · m log m)" space="O(m)" >}}
<p><b>Idea.</b> two strings are anagrams if their sorted letters are equal.</p>

<ol><li>Sort p once.</li><li>For every window of length m: sort and compare.</li></ol>

```swift
func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), target = p.utf8.sorted(), m = target.count
    guard a.count >= m else { return [] }
    return (0...(a.count - m)).filter { a[$0..<($0 + m)].sorted() == target }
}
```

<p class="dsa-note">Sorts n windows.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Slide 26 counts, compare arrays" time="O(26 · n)" space="O(1)" >}}
<p><b>Idea.</b> keep letter counts for the window; slide by one letter in, one out, and compare with p's counts.</p>

<ol><li>need = counts of p.</li><li>window += entering, −= leaving.</li><li>window == need → record the start.</li></ol>

```swift
func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), m = p.utf8.count
    var need = [Int](repeating: 0, count: 26), window = need
    for c in p.utf8 { need[Int(c) - 97] += 1 }
    var result: [Int] = []
    for i in a.indices {
        window[Int(a[i]) - 97] += 1
        if i >= m { window[Int(a[i - m]) - 97] -= 1 }
        if i >= m - 1 && window == need { result.append(i - m + 1) }
    }
    return result
}
```

<p class="dsa-note">Each comparison is 26 steps.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Track how many letters are off" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep diff = need − window per letter, plus <code>bad</code> = how many letters have diff ≠ 0. Each slide changes two letters, so bad updates in O(1).</p>

<ol><li>diff starts as p's counts; bad = distinct letters of p.</li><li>Entering letter: diff −1; leaving: diff +1; fix bad.</li><li>bad == 0 → anagram.</li></ol>

```swift
func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), m = p.utf8.count
    var diff = [Int](repeating: 0, count: 26)
    for c in p.utf8 { diff[Int(c) - 97] += 1 }
    var bad = diff.filter { $0 != 0 }.count
    func bump(_ c: UInt8, _ delta: Int) {
        let k = Int(c) - 97
        if diff[k] == 0 { bad += 1 }   // was balanced
        diff[k] += delta
        if diff[k] == 0 { bad -= 1 }   // now balanced
    }
    var result: [Int] = []
    for i in a.indices {
        bump(a[i], -1)                     // enters
        if i >= m { bump(a[i - m], +1) }   // leaves
        if i >= m - 1 && bad == 0 { result.append(i - m + 1) }
    }
    return result
}
```

<p class="dsa-note">No 26-step comparison.</p><p class="dsa-why"><b>Why <code>bad</code> is enough:</b> the window is an anagram exactly when every letter's diff is 0, i.e. when the count of non-zero letters is 0. Each step touches two letters, so keep that count up to date instead of re-scanning.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"cbaebabacd"</code>, p = <code>"abc"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Window</th><th>bad</th><th>Result</th></tr></thead><tbody><tr><td>2</td><td class=mono>cba</td><td class=mono>0</td><td class=mono>record 0</td></tr><tr><td>3 … 7</td><td class=mono>bae, aeb, eba, bab, aba</td><td class=mono>2</td><td class=mono>—</td></tr><tr><td>8</td><td class=mono>bac</td><td class=mono>0</td><td class=mono>record 6</td></tr><tr class="hit"><td>9</td><td class=mono>acd</td><td class=mono>2</td><td class=mono>→ [0, 6] ✓</td></tr></tbody></table></div>

<p class="dsa-note">"bab" has bad = 2: one b too many and the c missing.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort each window</td><td>O(n · m log m)</td><td>O(m)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Compare 26 counts</td><td>O(26 · n)</td><td>O(1)</td><td>Simple and fast</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Count letters off</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Anagram / permutation of p inside s" → fixed window of |p| with <b>letter counts</b>; track how many letters are off.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>|p| &gt; |s| → [] · overlapping matches · repeated letters in p · one-letter p.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/permutation-in-string/">#567 Permutation in String</a> · <a href="/notes/dsa/hashing-and-frequency-counting/valid-anagram/">#242 Valid Anagram</a> · <a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>diff = counts of p, bad = letters with diff ≠ 0. Slide: entering −1, leaving +1, fix bad. bad == 0 → record i − m + 1. O(n).</p></div></div>
