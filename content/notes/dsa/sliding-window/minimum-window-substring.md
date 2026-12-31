---
{
 "title": "Minimum Window Substring",
 "lc": 76,
 "difficulty": "Hard",
 "tags": [
  "Shortest window",
  "Missing counter"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (shortest window)",
 "weight": 17,
 "technique": "need counts + missing",
 "description": "Return the shortest substring of s that contains every character of t, including duplicates, or \"\" if none. The answer is unique.",
 "problem": [
  "Return the shortest substring of <code>s</code> that contains every character of <code>t</code>, <b>including duplicates</b>, or \"\" if none. The answer is unique.",
  "Like gathering a shopping list from shelves in a row: walk right until everything is in the basket, then drop items from the left as long as the basket is still complete."
 ],
 "constraints": [
  "1 ≤ |s|, |t| ≤ 10⁵; upper- and lowercase letters.",
  "Target: O(m + n)."
 ],
 "example": "s = \"ADOBECODEBANC\", t = \"ABC\"\n→ \"BANC\"\ns = \"a\", t = \"aa\" → \"\"",
 "exampleNote": "t = \"aa\" needs two a's.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Minimum Size Subarray Sum",
  "url": "/notes/dsa/sliding-window/minimum-size-subarray-sum/"
 },
 "next": {
  "title": "Minimum Window Subsequence",
  "url": "/notes/dsa/sliding-window/minimum-window-subsequence/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend until the window covers t, tracking how many required characters are still missing.</p>

<ol><li>Fresh counts per start.</li><li>Covered → record and stop.</li></ol>

```swift
func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    var bestL = 0, bestLen = Int.max
    for i in a.indices {
        var have = [Int](repeating: 0, count: 128)
        var missing = t.utf8.count
        for j in i..<a.count {
            let c = Int(a[j])
            if have[c] < need[c] { missing -= 1 }
            have[c] += 1
            if missing == 0 {
                if j - i + 1 < bestLen { bestL = i; bestLen = j - i + 1 }
                break
            }
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">Quadratic in |s|.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Sliding window with a missing counter" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> need[c] = how many more c's the window needs (negative = surplus). missing = total still needed. Grow r; when missing hits 0, record and shrink from the left until a needed character is lost.</p>

<ol><li>need[c] &gt; 0 when it enters → missing −= 1; need[c] −= 1.</li><li>While missing == 0: record; need[a[l]] += 1; if it becomes &gt; 0, missing += 1; l += 1.</li><li>Return the best window.</li></ol>

```swift
func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    var missing = t.utf8.count, l = 0
    var bestL = 0, bestLen = Int.max
    for r in a.indices {
        let c = Int(a[r])
        if need[c] > 0 { missing -= 1 }  // a needed character
        need[c] -= 1
        while missing == 0 {
            if r - l + 1 < bestLen { bestL = l; bestLen = r - l + 1 }
            let d = Int(a[l])
            need[d] += 1
            if need[d] > 0 { missing += 1 }  // lost a needed one
            l += 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">128-slot arrays cover all ASCII.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Window over relevant positions only" time="O(m + n)" space="O(n)" >}}
<p><b>Idea.</b> characters not in t never change validity. List the positions of characters that are in t and run the same window over that list.</p>

<ol><li>pos = indices i where s[i] is in t.</li><li>Run approach 2 over pos.</li><li>Window length uses the real indices.</li></ol>

```swift
func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    let pos = a.indices.filter { need[Int(a[$0])] > 0 }
    var missing = t.utf8.count, li = 0
    var bestL = 0, bestLen = Int.max
    for r in pos {
        let c = Int(a[r])
        if need[c] > 0 { missing -= 1 }
        need[c] -= 1
        while missing == 0 {
            let l = pos[li]
            if r - l + 1 < bestLen { bestL = l; bestLen = r - l + 1 }
            need[Int(a[l])] += 1
            if need[Int(a[l])] > 0 { missing += 1 }
            li += 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}
```

<p class="dsa-note">Same complexity; faster when s is mostly irrelevant characters.</p><p class="dsa-why"><b>Why <code>missing</code> instead of comparing counts?</b> It turns "does the window cover t?" into one integer check per step. need[c] goes negative for surplus or irrelevant characters, which is harmless.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"ADOBECODEBANC"</code>, t = <code>"ABC"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>Window when missing = 0</th><th>Recorded</th><th>Shrinks to</th></tr></thead><tbody><tr><td>5 (C)</td><td class=mono>ADOBEC</td><td class=mono>ADOBEC (6)</td><td class=mono>DOBEC: A lost</td></tr><tr><td>10 (A)</td><td class=mono>DOBECODEBA</td><td class=mono>—</td><td class=mono>CODEBA: B kept… C lost at l = 6</td></tr><tr class="hit"><td>12 (C)</td><td class=mono>ODEBANC</td><td class=mono>EBANC (5), BANC (4)</td><td class=mono>ANC: B lost ✓</td></tr></tbody></table></div>

<p class="dsa-note">Best window "BANC".</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow from each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Window + missing</td><td>O(m + n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Relevant positions</td><td>O(m + n)</td><td>O(n)</td><td>Sparse matches</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest window <b>covering</b> a multiset → need counts plus a single <b>missing</b> counter; shrink while covered.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>t longer than s → "" · duplicates in t · case-sensitive · whole s is the answer.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/minimum-size-subarray-sum/">#209 Minimum Size Subarray Sum</a> · <a href="/notes/dsa/sliding-window/minimum-window-subsequence/">#727 Minimum Window Subsequence</a> · <a href="/notes/dsa/sliding-window/find-all-anagrams-in-a-string/">#438 Find All Anagrams in a String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>need from t, missing = |t|. Grow: if need[c] > 0 missing−−; need[c]−−. While missing == 0: record, need[a[l]]++, if > 0 missing++, l++.</p></div></div>
