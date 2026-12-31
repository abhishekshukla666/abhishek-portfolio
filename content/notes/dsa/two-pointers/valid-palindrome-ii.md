---
{
 "title": "Valid Palindrome II",
 "lc": 680,
 "difficulty": "Easy",
 "tags": [
  "Two pointers",
  "One skip"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 3,
 "technique": "Two pointers, try both skips",
 "description": "Can s become a palindrome by deleting at most one character?",
 "problem": [
  "Can <code>s</code> become a palindrome by deleting <b>at most one</b> character?",
  "Like proofreading a mirrored word with one typo allowed: compare from both ends, and at the first mismatch try removing either letter."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; lowercase letters."
 ],
 "example": "Input:  \"aba\"   → true\nInput:  \"abca\"  → true (delete 'b' or 'c')\nInput:  \"abc\"   → false",
 "exampleNote": "Only one deletion is allowed.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Valid Palindrome",
  "url": "/notes/dsa/two-pointers/valid-palindrome/"
 },
 "next": {
  "title": "Squares of a Sorted Array",
  "url": "/notes/dsa/two-pointers/squares-of-a-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try deleting each character" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> if s is already a palindrome, done. Otherwise remove each character in turn and test.</p>

<ol><li>Palindrome already → true.</li><li>For each i: remove it, test.</li></ol>

```swift
func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    if a.elementsEqual(a.reversed()) { return true }
    for i in a.indices {
        var b = a
        b.remove(at: i)
        if b.elementsEqual(b.reversed()) { return true }
    }
    return false
}
```

<p class="dsa-note">n copies of n characters.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two pointers, slice the rest" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> everything before the first mismatch already matches. At the mismatch, test the two possible leftovers: skip the left character, or skip the right one.</p>

<ol><li>Move l and r inward while they match.</li><li>Mismatch → copy both leftovers.</li><li>Either is a palindrome → true.</li></ol>

```swift
func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] {
            let skipL = Array(a[(l + 1)...r])
            let skipR = Array(a[l...(r - 1)])
            return skipL.elementsEqual(skipL.reversed())
                || skipR.elementsEqual(skipR.reversed())
        }
        l += 1
        r -= 1
    }
    return true
}
```

<p class="dsa-note">Copies the leftovers into new arrays.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers + index helper" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> the same idea, but check the two leftovers by index range instead of copying them.</p>

<ol><li>First mismatch at (l, r).</li><li><code>isPal(l + 1, r) || isPal(l, r - 1)</code>.</li></ol>

```swift
func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] {
            return isPal(a, l + 1, r) || isPal(a, l, r - 1)
        }
        l += 1
        r -= 1
    }
    return true
}

private func isPal(_ a: [UInt8], _ lo: Int, _ hi: Int) -> Bool {
    var l = lo, r = hi
    while l < r {
        if a[l] != a[r] { return false }
        l += 1
        r -= 1
    }
    return true
}
```

<p class="dsa-note">Each character is compared at most about three times.</p><p class="dsa-why"><b>Why try both sides?</b> At a mismatch you can't know which character is the extra one. In "cbbcc", skipping the left 'b' fails but skipping the right 'c' works.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"cbbcc"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>a[l]</th><th>a[r]</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td class=mono>4</td><td class=mono>c</td><td class=mono>c</td><td class=mono>match</td></tr><tr class="hit"><td>1</td><td class=mono>3</td><td class=mono>b</td><td class=mono>c</td><td class=mono>mismatch → isPal(2, 3) "bc" false; isPal(1, 2) "bb" true → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Only the second check succeeds, so both are needed.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete each character</td><td>O(n²)</td><td>O(n)</td><td>Opening answer only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two pointers + slices</td><td>O(n)</td><td>O(n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers + index helper</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Palindrome with <b>one allowed fix</b> → two pointers; at the first mismatch, branch once and check both leftovers.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already a palindrome → true · mismatch at the very ends · both branches must be tried · length 1 or 2 → always true.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/valid-palindrome/">#125 Valid Palindrome</a> · #1216 Valid Palindrome III (k deletions, DP) · #2330 Valid Palindrome IV</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Two pointers inward; at the first mismatch return isPal(l + 1, r) || isPal(l, r − 1). O(n), O(1).</p></div></div>
