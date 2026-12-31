---
{
 "title": "Valid Palindrome",
 "lc": 125,
 "difficulty": "Easy",
 "tags": [
  "Two pointers",
  "ASCII bytes"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 2,
 "technique": "Two pointers, skip junk",
 "description": "Ignore everything except letters and digits, and ignore case. Does what's left read the same forwards and backwards?",
 "problem": [
  "Ignore everything except letters and digits, and ignore case. Does what's left read the same <b>forwards and backwards</b>?",
  "Like reading a sign through a smudged window: skip the smudges (spaces, punctuation) and compare letters from both ends."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 × 10⁵; printable ASCII.",
  "Digits count; \"0P\" is not a palindrome."
 ],
 "example": "Input:  \"A man, a plan, a canal: Panama\"\nOutput: true\n\nInput:  \"race a car\"\nOutput: false",
 "exampleNote": "Cleaned: \"amanaplanacanalpanama\" vs \"raceacar\".",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n) bytes / O(1) logic"
 },
 "prev": {
  "title": "Reverse String",
  "url": "/notes/dsa/two-pointers/reverse-string/"
 },
 "next": {
  "title": "Valid Palindrome II",
  "url": "/notes/dsa/two-pointers/valid-palindrome-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Clean, then compare with the reverse" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> lowercase, keep only letters and digits, and check the result equals its reverse.</p>

<ol><li><code>lowercased()</code> + <code>filter</code>.</li><li>Compare with <code>reversed()</code>.</li></ol>

```swift
func isPalindrome(_ s: String) -> Bool {
    let cleaned = s.lowercased()
        .filter { $0.isLetter || $0.isNumber }
    return cleaned == String(cleaned.reversed())
}
```

<p class="dsa-note">Two extra strings of size n.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Clean, then two pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> same cleaning, but compare from both ends and stop at the first mismatch instead of building the reverse.</p>

<ol><li>Clean into an array.</li><li><code>l</code> from the left, <code>r</code> from the right.</li><li>Mismatch → false.</li></ol>

```swift
func isPalindrome(_ s: String) -> Bool {
    let a = Array(s.lowercased()
        .filter { $0.isLetter || $0.isNumber })
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] { return false }
        l += 1
        r -= 1
    }
    return true
}
```

<p class="dsa-note">One extra array; exits early on a mismatch.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers on raw bytes" time="O(n)" space="O(n) bytes / O(1) logic" >}}
<p><b>Idea.</b> skip non-alphanumeric bytes as you go, and compare lowercase forms directly. No cleaned copy at all.</p>

<ol><li>Left not alphanumeric → l += 1.</li><li>Right not alphanumeric → r −= 1.</li><li>Compare lowercased bytes; mismatch → false.</li></ol>

```swift
func isPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if !isAlnum(a[l]) { l += 1; continue }
        if !isAlnum(a[r]) { r -= 1; continue }
        if lower(a[l]) != lower(a[r]) { return false }
        l += 1
        r -= 1
    }
    return true
}

private func isAlnum(_ c: UInt8) -> Bool {
    switch c {
    case 48...57, 65...90, 97...122: return true  // 0-9 A-Z a-z
    default: return false
    }
}

private func lower(_ c: UInt8) -> UInt8 {
    (65...90).contains(c) ? c + 32 : c  // A-Z → a-z
}
```

<p class="dsa-note">The only copy is <code>Array(s.utf8)</code> for O(1) indexing.</p><p class="dsa-why"><b>Swift detail:</b> <code>Character.isLetter</code> is Unicode-aware (é, ß, 字 all count), and that is slower than a byte check. The problem promises ASCII, so bytes are both correct and fast. Say which one you're choosing and why.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"Race, car!"</code> (indices 0–9) · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>s[l]</th><th>s[r]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>9</td><td>R</td><td>!</td><td>skip right</td></tr><tr><td>0</td><td>8</td><td>R</td><td>r</td><td>match (r = r)</td></tr><tr><td>1</td><td>7</td><td>a</td><td>a</td><td>match</td></tr><tr><td>2</td><td>6</td><td>c</td><td>c</td><td>match</td></tr><tr><td>3</td><td>5</td><td>e</td><td>space</td><td>skip right</td></tr><tr class="hit"><td>3</td><td>4</td><td>e</td><td>,</td><td>skip right → r = 3, l == r → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">The middle 'e' never needs a partner.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Clean + reverse</td><td>O(n)</td><td>O(n)</td><td>Quickest to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Clean + two pointers</td><td>O(n)</td><td>O(n)</td><td>Early exit on mismatch</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers on bytes</td><td>O(n)</td><td>O(1) beyond the byte copy</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Reads the same from both ends" → <b>two pointers moving inward</b>; filter as you go instead of building a cleaned copy.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty or punctuation-only → true · digits matter ("0P" → false) · mixed case · a single character.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/valid-palindrome-ii/">#680 Valid Palindrome II</a> · <a href="/notes/dsa/two-pointers/longest-palindromic-substring/">#5 Longest Palindromic Substring</a> · <a href="/notes/dsa/linked-list/palindrome-linked-list/">#234 Palindrome Linked List</a> · <a href="/notes/dsa/math-and-geometry/palindrome-number/">#9 Palindrome Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>l, r from both ends; skip non-alphanumerics; compare lowercase; mismatch → false. O(n), O(1) logic on a byte array.</p></div></div>
