---
{
 "title": "Rotate String",
 "lc": 796,
 "difficulty": "Easy",
 "tags": [
  "s + s",
  "KMP"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "In-place rearrangement",
 "weight": 10,
 "technique": "goal inside s + s",
 "description": "Can s become goal after some number of left shifts (moving the first character to the end)?",
 "problem": [
  "Can <code>s</code> become <code>goal</code> after some number of <b>left shifts</b> (moving the first character to the end)?",
  "Like a word written around a bracelet: start reading at any bead. Writing the word twice in a row contains every possible starting point."
 ],
 "constraints": [
  "1 ≤ |s|, |goal| ≤ 100; lowercase letters."
 ],
 "example": "Input:  s = \"abcde\", goal = \"cdeab\"\nOutput: true\n\nInput:  s = \"abcde\", goal = \"abced\"\nOutput: false",
 "exampleNote": "\"abcdeabcde\" contains \"cdeab\" starting at index 2.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Shuffle the Array",
  "url": "/notes/dsa/arrays-and-strings-basics/shuffle-the-array/"
 },
 "next": {
  "title": "Rotate Array",
  "url": "/notes/dsa/arrays-and-strings-basics/rotate-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every rotation" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> shift s left one character at a time and compare with goal after each shift.</p>

<ol><li>Lengths differ → false.</li><li>n times: equal → true; shift left.</li></ol>

```swift
func rotateString(_ s: String, _ goal: String) -> Bool {
    var a = Array(s)
    let g = Array(goal)
    guard a.count == g.count else { return false }
    for _ in 0..<a.count {
        if a == g { return true }
        a.append(a.removeFirst())  // shift left by one
    }
    return false
}
```

<p class="dsa-note">Each shift and each comparison is O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Search in s + s" time="O(n²) worst" space="O(n)" >}}
<p><b>Idea.</b> every rotation of s appears inside <code>s + s</code>. So goal is a rotation exactly when lengths match and <code>s + s</code> contains goal.</p>

<ol><li>Same length.</li><li><code>(s + s).contains(goal)</code>.</li></ol>

```swift
func rotateString(_ s: String, _ goal: String) -> Bool {
    s.count == goal.count && (s + s).contains(goal)
}
```

<p class="dsa-note">One line; the library search isn't guaranteed linear.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="KMP search in s + s" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the same idea with a guaranteed linear search. The prefix table (lps) lets the pattern slide forward without re-reading the text.</p>

<ol><li>Build <code>lps</code> for goal.</li><li>Scan s + s, falling back with lps on a mismatch.</li><li>Full match → true.</li></ol>

```swift
func rotateString(_ s: String, _ goal: String) -> Bool {
    let text = Array((s + s).utf8), pat = Array(goal.utf8)
    guard s.utf8.count == pat.count else { return false }
    var lps = [Int](repeating: 0, count: pat.count)
    var k = 0
    for i in pat.indices.dropFirst() {
        while k > 0 && pat[i] != pat[k] { k = lps[k - 1] }
        if pat[i] == pat[k] { k += 1 }
        lps[i] = k
    }
    var j = 0  // characters of pat matched so far
    for ch in text {
        while j > 0 && ch != pat[j] { j = lps[j - 1] }
        if ch == pat[j] { j += 1 }
        if j == pat.count { return true }
    }
    return false
}
```

<p class="dsa-note">Same KMP as in First Occurrence, the next problem.</p><p class="dsa-why"><b>Why check lengths?</b> s + s also contains every shorter piece of s: "ab" is inside "abcabc" but isn't a rotation of "abc". <b>Swift detail:</b> substring <code>contains</code> on String comes with Foundation, or the string-processing module from Swift 5.7.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abcde"</code>, goal = <code>"cdeab"</code> · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Shifts</th><th>s after shifting</th><th>Equals goal?</th></tr></thead><tbody><tr><td>0</td><td>abcde</td><td>no</td></tr><tr><td>1</td><td>bcdea</td><td>no</td></tr><tr class="hit"><td>2</td><td>cdeab</td><td>yes → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Approach 2 finds the same thing at once: "abcdeabcde" contains "cdeab" at index 2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every rotation</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>s + s contains</td><td>O(n²) worst</td><td>O(n)</td><td>Neat one-liner</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>KMP in s + s</td><td>O(n)</td><td>O(n)</td><td>Guaranteed linear</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Is one a <b>rotation</b> (cyclic shift) of the other" → search for it in <b>s + s</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths → false (s + s contains shorter strings) · s == goal → true (zero shifts) · repeated patterns like "aaaa".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/">#28 Find the Index of the First Occurrence</a> · <a href="/notes/dsa/string-matching/repeated-substring-pattern/">#459 Repeated Substring Pattern</a> · <a href="/notes/dsa/arrays-and-strings-basics/rotate-array/">#189 Rotate Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Same length and (s + s) contains goal. For guaranteed O(n), search with KMP.</p></div></div>
