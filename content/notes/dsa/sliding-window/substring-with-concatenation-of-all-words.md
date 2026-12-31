---
{
 "title": "Substring with Concatenation of All Words",
 "lc": 30,
 "difficulty": "Hard",
 "tags": [
  "Word-sized steps",
  "Counts map"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 7,
 "technique": "w windows, sliding a word at a time",
 "description": "All words have the same length w. Return every start index in s where a concatenation of all the words, in any order and each used exactly once, begins.",
 "problem": [
  "All words have the same length w. Return every start index in <code>s</code> where a concatenation of <b>all the words</b>, in any order and each used exactly once, begins.",
  "Like reading a ticker tape in fixed-width chunks: once you read in steps of w, every word is just one \"letter\", and it becomes Find All Anagrams over words."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 10⁴; 1 ≤ words.count ≤ 5000; 1 ≤ w ≤ 30.",
  "words can contain duplicates."
 ],
 "example": "s = \"barfoothefoobarman\"\nwords = [\"foo\", \"bar\"] → [0, 9]\n\ns = \"wordgoodgoodgoodbestword\"\nwords = [\"word\",\"good\",\"best\",\"word\"]\n→ []",
 "exampleNote": "\"barfoo\" at 0 and \"foobar\" at 9.",
 "approachCount": 2,
 "best": {
  "time": "O(n · w)",
  "space": "O(m · w)"
 },
 "prev": {
  "title": "Maximum Points You Can Obtain from Cards",
  "url": "/notes/dsa/sliding-window/maximum-points-you-can-obtain-from-cards/"
 },
 "next": {
  "title": "Longest Substring Without Repeating Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-without-repeating-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check every start, word by word" time="O(n · m · w)" space="O(m · w)" >}}
<p><b>Idea.</b> from each start i, cut the next m chunks of length w and count them against the word counts; stop early on an unknown or over-used word.</p>

<ol><li>need = counts of words.</li><li>For each i: read m chunks, counting.</li><li>All m read without overuse → record i.</li></ol>

```swift
func findSubstring(_ s: String, _ words: [String]) -> [Int] {
    let a = Array(s), w = words[0].count, m = words.count
    guard a.count >= w * m else { return [] }
    var need: [String: Int] = [:]
    for word in words { need[word, default: 0] += 1 }
    var result: [Int] = []
    for i in 0...(a.count - w * m) {
        var seen: [String: Int] = [:]
        var j = 0
        while j < m {
            let start = i + j * w
            let word = String(a[start..<(start + w)])
            guard let limit = need[word] else { break }
            seen[word, default: 0] += 1
            if seen[word]! > limit { break }
            j += 1
        }
        if j == m { result.append(i) }
    }
    return result
}
```

<p class="dsa-note">Each start re-reads up to m words.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Slide in word-sized steps, w times" time="O(n · w)" space="O(m · w)" >}}
<p><b>Idea.</b> split the starts by i % w. For each offset, walk s one word at a time with a variable window: add the word on the right, drop words from the left when one is over-used, reset on an unknown word.</p>

<ol><li>Unknown word → clear and restart after it.</li><li>Over-used word → drop words from the left.</li><li>m words in the window → record left, then drop one.</li></ol>

```swift
func findSubstring(_ s: String, _ words: [String]) -> [Int] {
    let a = Array(s), w = words[0].count, m = words.count
    var need: [String: Int] = [:]
    for word in words { need[word, default: 0] += 1 }
    var result: [Int] = []
    func word(at i: Int) -> String { String(a[i..<(i + w)]) }
    for offset in 0..<min(w, a.count) {
        var seen: [String: Int] = [:]
        var left = offset, used = 0, right = offset
        while right + w <= a.count {
            let next = word(at: right)
            right += w
            guard let limit = need[next] else {
                seen.removeAll(); used = 0; left = right
                continue  // unknown word: restart after it
            }
            seen[next, default: 0] += 1
            used += 1
            while seen[next]! > limit {  // too many: drop left
                seen[word(at: left)]! -= 1
                used -= 1; left += w
            }
            if used == m {
                result.append(left)
                seen[word(at: left)]! -= 1
                used -= 1; left += w
            }
        }
    }
    return result
}
```

<p class="dsa-note">Each word is added and removed once per offset.</p><p class="dsa-why"><b>Why w offsets?</b> A valid start i only ever lines up with words at i, i + w, i + 2w…, so starts with the same i % w can share one sliding window. Results come out grouped by offset; LeetCode accepts any order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"barfoothefoobarman"</code>, words = [foo, bar], w = 3 · approach 2, offset 0</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Word read</th><th>Window</th><th>Action</th></tr></thead><tbody><tr><td>bar (0)</td><td class=mono>bar</td><td class=mono>—</td></tr><tr><td>foo (3)</td><td class=mono>bar foo</td><td class=mono>m words → record 0, drop bar</td></tr><tr><td>the (6)</td><td class=mono>—</td><td class=mono>unknown → restart at 9</td></tr><tr><td>foo (9), bar (12)</td><td class=mono>foo bar</td><td class=mono>record 9, drop foo</td></tr><tr class="hit"><td>man (15)</td><td class=mono>—</td><td class=mono>unknown → done; offsets 1, 2 find nothing ✓</td></tr></tbody></table></div>

<p class="dsa-note">Result [0, 9].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n · m · w)</td><td>O(m · w)</td><td>Opening answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>w sliding windows</td><td>O(n · w)</td><td>O(m · w)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Fixed-size tokens in a string → step by the token size, w offsets, and treat each token like a letter in an anagram window.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate words · words.count · w longer than s → [] · overlapping answers · unknown words reset the window.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/find-all-anagrams-in-a-string/">#438 Find All Anagrams in a String</a> · <a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a> · <a href="/notes/dsa/sliding-window/longest-substring-without-repeating-characters/">#3 Longest Substring Without Repeating Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each offset in 0..<w: slide word by word; unknown → reset; over-used → drop from left; m words → record left and drop one.</p></div></div>
