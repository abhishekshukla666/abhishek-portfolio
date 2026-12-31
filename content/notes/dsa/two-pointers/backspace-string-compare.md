---
{
 "title": "Backspace String Compare",
 "lc": 844,
 "difficulty": "Easy",
 "tags": [
  "From the back",
  "Skip counter"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Two sequences (parallel pointers)",
 "weight": 22,
 "technique": "Walk backwards, count backspaces",
 "description": "# means backspace. Are s and t equal after typing both into empty text editors? Backspace on empty text does nothing.",
 "problem": [
  "<code>#</code> means backspace. Are <code>s</code> and <code>t</code> equal after typing both into empty text editors? Backspace on empty text does nothing.",
  "Like reading a typed message from the end: every # you see tells you to ignore one more letter to its left."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 200; lowercase letters and '#'.",
  "Follow-up: O(n) time and O(1) space."
 ],
 "example": "\"ab#c\", \"ad#c\" → true   (both \"ac\")\n\"ab##\", \"c#d#\" → true   (both \"\")\n\"a#c\",  \"b\"    → false",
 "exampleNote": "Extra backspaces on empty text are ignored.",
 "approachCount": 3,
 "best": {
  "time": "O(m + n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Valid Word Abbreviation",
  "url": "/notes/dsa/two-pointers/valid-word-abbreviation/"
 },
 "next": {
  "title": "Longest Palindromic Substring",
  "url": "/notes/dsa/two-pointers/longest-palindromic-substring/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Delete letters one by one" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> find each # and delete it along with the letter before it, until none are left.</p>

<ol><li>Find the first #.</li><li>Remove it and the character before it (if any).</li><li>Compare the results.</li></ol>

```swift
func backspaceCompare(_ s: String, _ t: String) -> Bool {
    typed(s) == typed(t)
}

private func typed(_ s: String) -> [Character] {
    var a = Array(s)
    while let k = a.firstIndex(of: "#") {
        a.remove(at: k)                    // the '#'
        if k > 0 { a.remove(at: k - 1) }  // the letter
    }
    return a
}
```

<p class="dsa-note">Each removal shifts the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Build each result with a stack" time="O(m + n)" space="O(m + n)" >}}
<p><b>Idea.</b> type each string into a stack: letters push, # pops.</p>

<ol><li>Letter → append.</li><li># → removeLast if not empty.</li><li>Compare stacks.</li></ol>

```swift
func backspaceCompare(_ s: String, _ t: String) -> Bool {
    typed(s) == typed(t)
}

private func typed(_ s: String) -> [Character] {
    var stack: [Character] = []
    for ch in s {
        if ch != "#" { stack.append(ch) }
        else if !stack.isEmpty { stack.removeLast() }
    }
    return stack
}
```

<p class="dsa-note">Clear and linear, but stores both results.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers from the end" time="O(m + n)" space="O(1)" >}}
<p><b>Idea.</b> read both strings backwards. A # can only delete letters to its left, so counting #s while moving left tells you which letters survive. Compare survivors one by one.</p>

<ol><li>Move each pointer to its next surviving letter.</li><li>One string done → equal only if both are.</li><li>Letters differ → false.</li></ol>

```swift
func backspaceCompare(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    var i = a.count - 1, j = b.count - 1
    while true {
        i = nextKept(a, i)
        j = nextKept(b, j)
        if i < 0 || j < 0 { return i < 0 && j < 0 }
        if a[i] != b[j] { return false }
        i -= 1; j -= 1
    }
}

// The next index (moving left) whose letter survives.
private func nextKept(_ a: [UInt8], _ start: Int) -> Int {
    var k = start, skip = 0
    while k >= 0 {
        if a[k] == UInt8(ascii: "#") { skip += 1 }
        else if skip > 0 { skip -= 1 }
        else { break }
        k -= 1
    }
    return k
}
```

<p class="dsa-note">Answers the follow-up.</p><p class="dsa-why"><b>Why backwards?</b> Reading forwards, you can't know whether a letter survives until you've seen what comes after it. Reading backwards, every # you've seen applies to the letters you meet next.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"ab#c"</code>, t = <code>"ad#c"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>i in s</th><th>j in t</th><th>Compare</th></tr></thead><tbody><tr><td>1</td><td>3 → c</td><td>3 → c</td><td>equal</td></tr><tr><td>2</td><td>2 is #, skip b → 0 (a)</td><td>2 is #, skip d → 0 (a)</td><td>equal</td></tr><tr class="hit"><td>3</td><td>−1</td><td>−1</td><td>both done → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">The # at index 2 deletes the letter at index 1 in both strings.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete one by one</td><td>O(n²)</td><td>O(n)</td><td>Simulates the story</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Stack</td><td>O(m + n)</td><td>O(m + n)</td><td>Clear default</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backwards, skip count</td><td>O(m + n)</td><td>O(1)</td><td>The follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>An edit that affects what's <b>before</b> it (backspace, undo) → scan from the end with a skip counter.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>More #s than letters · strings that end in # · one string becomes empty and the other doesn't.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/">#1047 Remove All Adjacent Duplicates In String</a> · <a href="/notes/dsa/stacks/removing-stars-from-a-string/">#2390 Removing Stars From a String</a> · #1598 Crawler Log Folder</p></div><div class="tk hue-green"><span class="num">In one line</span><p>From the end, skip letters covered by #s (count them); compare survivors pairwise; both must run out together. O(1) space.</p></div></div>
