---
{
 "title": "Longest Nice Substring",
 "lc": 1763,
 "difficulty": "Easy",
 "tags": [
  "Divide and conquer",
  "Set"
 ],
 "chapter": "Divide and Conquer",
 "chapterNum": "16",
 "chapterSlug": "divide-and-conquer",
 "hue": "purple",
 "subtopic": "Divide and conquer problems",
 "weight": 4,
 "technique": "Split at a letter whose other case is missing",
 "description": "A string is nice if every letter in it appears in both upper and lower case. Return the longest nice substring (the earliest one on ties), or \"\".",
 "problem": [
  "A string is nice if every letter in it appears in both upper and lower case. Return the longest nice substring (the earliest one on ties), or \"\".",
  "A letter whose other case appears nowhere in s can't be part of any nice substring, so it splits the problem into the part before and the part after it."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; English letters."
 ],
 "example": "\"YazaAay\" → \"aAa\"\n\"Bb\"      → \"Bb\"\n\"c\"       → \"\"\n\"dDzeE\"   → \"dD\"",
 "exampleNote": "\"dD\" and \"eE\" tie; the earlier one wins.",
 "approachCount": 2,
 "best": {
  "time": "O(n · 26) per level",
  "space": "O(n) recursion"
 },
 "prev": {
  "title": "Kth Largest Element in an Array",
  "url": "/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/"
 },
 "next": {
  "title": "Reverse Pairs",
  "url": "/notes/dsa/divide-and-conquer/reverse-pairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every substring" time="O(n² · 26)" space="O(26)" >}}
<p><b>Idea.</b> for each substring longer than the best so far, check that every letter's other case is present.</p>

<ol><li>For i, j: skip if not longer than best.</li><li>Set of letters; nice if each has both cases.</li></ol>

```swift
func longestNiceSubstring(_ s: String) -> String {
    let c = Array(s)
    func isNice(_ t: ArraySlice<Character>) -> Bool {
        let set = Set(t)
        return set.allSatisfy {
            set.contains(Character($0.lowercased()))
                && set.contains(Character($0.uppercased()))
        }
    }
    var best = ""
    for i in c.indices {
        for j in i..<c.count where j - i + 1 > best.count
            && isNice(c[i...j]) {
            best = String(c[i...j])
        }
    }
    return best
}
```

<p class="dsa-note">Fine at n = 100.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Divide at a breaking letter" time="O(n · 26) per level" space="O(n) recursion" >}}
<p><b>Idea.</b> if every letter in s has its partner, s itself is nice. Otherwise the first letter without a partner splits s; solve both sides and keep the longer (left on ties).</p>

<ol><li>n &lt; 2 → "".</li><li>Find a letter whose swapped case is absent.</li><li>None → return s.</li><li>Else best of the two sides.</li></ol>

```swift
func longestNiceSubstring(_ s: String) -> String {
    let c = Array(s)
    guard c.count >= 2 else { return "" }
    let set = Set(c)
    for (i, ch) in c.enumerated() {
        let other = Character(ch.isUppercase ? ch.lowercased()
                                             : ch.uppercased())
        if !set.contains(other) {  // ch splits the problem
            let left = longestNiceSubstring(String(c[..<i]))
            let right = longestNiceSubstring(String(c[(i + 1)...]))
            return left.count >= right.count ? left : right
        }
    }
    return s  // every letter has its partner
}
```

<p class="dsa-note">Depth is bounded by the alphabet, so it's close to linear in practice.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"YazaAay"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Breaking letter</th><th>Result</th></tr></thead><tbody><tr><td>"YazaAay"</td><td>Y (no y? "y" exists… Y has y) → z</td><td>split at z</td></tr><tr><td>"Ya"</td><td>Y? y absent here → split</td><td>"" and "a" → ""</td></tr><tr><td>"aAay"</td><td>y</td><td>"aAa" is nice</td></tr><tr class="hit"><td>Answer</td><td></td><td>"aAa" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All substrings</td><td>O(n² · 26)</td><td>O(26)</td><td>n ≤ 100</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Divide and conquer</td><td>≈ O(26 · n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>An element that <b>can't belong to any answer</b> → split around it and solve both sides.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single letter · whole string nice · ties (keep the left).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-with-at-least-k-repeating-characters/">#395 Longest Substring with At Least K Repeating Characters</a> · #1763 variants</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Find a letter without its other case; recurse left and right; none → whole string.</p></div></div>
