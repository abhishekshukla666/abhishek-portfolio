---
{
 "title": "Longest Substring with At Least K Repeating Characters",
 "lc": 395,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Window per unique count"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 15,
 "technique": "Split on rare letters",
 "description": "Return the length of the longest substring in which every character appears at least k times.",
 "problem": [
  "Return the length of the longest substring in which <b>every character appears at least k times</b>.",
  "Like picking a team where every nationality has at least k players: anyone from a group too small to qualify can't be on any team, so split the line at them."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; lowercase letters; 1 ≤ k ≤ 10⁵."
 ],
 "example": "\"aaabb\",  k = 3 → 3   (\"aaa\")\n\"ababbc\", k = 2 → 5   (\"ababb\")",
 "exampleNote": "A plain window fails: adding a letter can fix or break validity, so it doesn't shrink cleanly.",
 "approachCount": 3,
 "best": {
  "time": "O(26 · n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Frequency of the Most Frequent Element",
  "url": "/notes/dsa/sliding-window/frequency-of-the-most-frequent-element/"
 },
 "next": {
  "title": "Minimum Size Subarray Sum",
  "url": "/notes/dsa/sliding-window/minimum-size-subarray-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every substring with counts" time="O(26 · n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend and check that every present letter has count ≥ k.</p>

<ol><li>Counts per start.</li><li>After each extension, check all 26 counts.</li></ol>

```swift
func longestSubstring(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var count = [Int](repeating: 0, count: 26)
        for j in i..<a.count {
            count[Int(a[j]) - 97] += 1
            if count.allSatisfy({ $0 == 0 || $0 >= k }) {
                best = max(best, j - i + 1)
            }
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Split on letters that appear fewer than k times" time="O(26 · n)" space="O(26 · depth)" >}}
<p><b>Idea.</b> a letter with total count &lt; k can't be in any answer. Split the string at it and solve each piece; if no such letter exists, the whole piece is valid.</p>

<ol><li>Shorter than k → 0.</li><li>Find a letter with count &lt; k; split on it; recurse.</li><li>None → return the length.</li></ol>

```swift
func longestSubstring(_ s: String, _ k: Int) -> Int {
    longest(Array(s.utf8)[...], k)
}

private func longest(_ a: ArraySlice<UInt8>, _ k: Int) -> Int {
    if a.count < k { return 0 }
    var count = [Int](repeating: 0, count: 26)
    for c in a { count[Int(c) - 97] += 1 }
    if let rare = a.first(where: { count[Int($0) - 97] < k }) {
        return a.split(separator: rare)
            .map { longest($0, k) }.max() ?? 0
    }
    return a.count  // every letter appears ≥ k times
}
```

<p class="dsa-note">Each level removes at least one letter for good, so depth ≤ 26.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One window per number of distinct letters" time="O(26 · n)" space="O(1)" >}}
<p><b>Idea.</b> fix h = how many distinct letters the answer has (1…26). With h fixed, the window rule becomes monotone: shrink while there are more than h distinct letters. Check when exactly h are present and all h have count ≥ k.</p>

<ol><li>For h in 1…26: run a window.</li><li>Track unique and how many letters reach k.</li><li>unique == h == atLeastK → record.</li></ol>

```swift
func longestSubstring(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for h in 1...26 {
        var count = [Int](repeating: 0, count: 26)
        var l = 0, unique = 0, atLeastK = 0
        for r in a.indices {
            let c = Int(a[r]) - 97
            if count[c] == 0 { unique += 1 }
            count[c] += 1
            if count[c] == k { atLeastK += 1 }
            while unique > h {
                let d = Int(a[l]) - 97
                if count[d] == k { atLeastK -= 1 }
                count[d] -= 1
                if count[d] == 0 { unique -= 1 }
                l += 1
            }
            if unique == h && atLeastK == h {
                best = max(best, r - l + 1)
            }
        }
    }
    return best
}
```

<p class="dsa-note">Adds a dimension to make the window work.</p><p class="dsa-why"><b>Why fix h?</b> "Every letter ≥ k" isn't monotone: growing can fix or break it, so the window doesn't know when to shrink. "At most h distinct" is monotone, so fixing h restores the template.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"ababbc"</code>, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Piece</th><th>Rare letter</th><th>Result</th></tr></thead><tbody><tr><td>ababbc</td><td class=mono>c (count 1)</td><td class=mono>split → "ababb"</td></tr><tr class="hit"><td>ababb</td><td class=mono>none (a: 2, b: 3)</td><td class=mono>valid → 5 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The empty piece after c returns 0.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every substring</td><td>O(26 · n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Split on rare letters</td><td>O(26 · n)</td><td>O(26 · depth)</td><td>Short and elegant</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Window per h</td><td>O(26 · n)</td><td>O(1)</td><td>Window-only answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A window condition that <b>isn't monotone</b> → fix an extra parameter (number of distinct letters) or divide and conquer.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 → n · k &gt; n → 0 · a rare letter at either end · all letters rare → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 Longest Substring with At Most K Distinct Characters</a> · <a href="/notes/dsa/divide-and-conquer/longest-nice-substring/">#1763 Longest Nice Substring</a> · <a href="/notes/dsa/sliding-window/longest-repeating-character-replacement/">#424 Longest Repeating Character Replacement</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Split on any letter with count < k and recurse; or for h in 1…26 run a window with ≤ h distinct and check all h reach k. O(26 · n).</p></div></div>
