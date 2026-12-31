---
{
 "title": "Longest Palindrome",
 "lc": 409,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Pairs + centre"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 13,
 "technique": "Pairs plus one centre",
 "description": "Using the letters of s (case-sensitive), how long is the longest palindrome you can build?",
 "problem": [
  "Using the letters of <code>s</code> (case-sensitive), how long is the <b>longest palindrome</b> you can build?",
  "Like seating guests in mirrored pairs on both sides of a table: every pair fits, and one leftover guest can take the head seat in the middle."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; upper- and lowercase letters.",
  "\"Aa\" is not a pair: case matters."
 ],
 "example": "Input:  \"abccccdd\"\nOutput: 7\n\nInput:  \"a\"\nOutput: 1",
 "exampleNote": "\"dccaccd\": two pairs of c, one pair of d, and 'a' in the centre.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Number of Good Pairs",
  "url": "/notes/dsa/hashing-and-frequency-counting/number-of-good-pairs/"
 },
 "next": {
  "title": "Determine if Two Strings Are Close",
  "url": "/notes/dsa/hashing-and-frequency-counting/determine-if-two-strings-are-close/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count, then add pairs" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> every pair of a letter can go on both sides. If any letter has an odd count, one extra letter can sit in the centre.</p>

<ol><li>Count letters.</li><li>Add <code>count / 2 * 2</code> for each.</li><li>+1 if any count was odd.</li></ol>

```swift
func longestPalindrome(_ s: String) -> Int {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var length = 0, hasOdd = false
    for count in freq.values {
        length += count / 2 * 2
        if count % 2 == 1 { hasOdd = true }
    }
    return length + (hasOdd ? 1 : 0)
}
```

<p class="dsa-note">k = distinct letters (at most 52).</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Pair up with a Set" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> keep the letters still waiting for a partner. A letter already waiting forms a pair; otherwise it starts waiting.</p>

<ol><li>In the Set → remove it, pairs += 1.</li><li>Else → insert it.</li><li>2 · pairs, +1 if anything is left waiting.</li></ol>

```swift
func longestPalindrome(_ s: String) -> Int {
    var unpaired = Set<Character>()
    var pairs = 0
    for ch in s {
        if unpaired.remove(ch) != nil {
            pairs += 1
        } else {
            unpaired.insert(ch)
        }
    }
    return 2 * pairs + (unpaired.isEmpty ? 0 : 1)
}
```

<p class="dsa-note">One pass, no counting step.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="128 counters and a formula" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> each letter with an odd count loses one copy, except that one of them can keep its copy as the centre. So the answer is n minus (odd counts − 1).</p>

<ol><li>Count ASCII bytes.</li><li><code>odd</code> = letters with odd counts.</li><li><code>n - max(0, odd - 1)</code>.</li></ol>

```swift
func longestPalindrome(_ s: String) -> Int {
    var counts = [Int](repeating: 0, count: 128)
    for ch in s.utf8 { counts[Int(ch)] += 1 }
    var odd = 0
    for c in counts where c % 2 == 1 { odd += 1 }
    return s.utf8.count - max(0, odd - 1)
}
```

<p class="dsa-note">No hashing at all.</p><p class="dsa-why"><b>Why <code>max(0, odd - 1)</code>?</b> With no odd counts nothing is dropped; with k odd counts, k − 1 of them drop one letter and the last one becomes the centre.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abccccdd"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Letter</th><th>Count</th><th>Odd?</th><th>Used</th></tr></thead><tbody><tr><td>a</td><td>1</td><td>yes</td><td>0 (or centre)</td></tr><tr><td>b</td><td>1</td><td>yes</td><td>0 (or centre)</td></tr><tr><td>c</td><td>4</td><td>no</td><td>4</td></tr><tr><td>d</td><td>2</td><td>no</td><td>2</td></tr><tr class="hit"><td>total</td><td>n = 8</td><td>odd = 2</td><td>8 − (2 − 1) = 7 ✓</td></tr></tbody></table></div>

<p class="dsa-note">One of a and b becomes the centre; the other is dropped.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count + pairs</td><td>O(n)</td><td>O(k)</td><td>Clear</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Set pairing</td><td>O(n)</td><td>O(k)</td><td>One pass</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>128 counters + formula</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Build a palindrome from these letters" → only <b>parities of counts</b> matter: pairs go on both sides, one odd letter in the centre.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All letters the same → n · case-sensitive ("Aa" → 1) · a single letter → 1 · no odd counts → n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/longest-palindromic-substring/">#5 Longest Palindromic Substring</a> · #266 Palindrome Permutation · #2131 Longest Palindrome by Concatenating Two Letter Words</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Answer = n − max(0, odd − 1), where odd is the number of letters with an odd count. O(n), O(1).</p></div></div>
