---
{
 "title": "String Compression",
 "lc": 443,
 "difficulty": "Medium",
 "tags": [
  "Read / write",
  "In place"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Read/Write (in-place partitioning)",
 "weight": 16,
 "technique": "Read runs, write letter + count",
 "description": "Compress chars in place: each run of a repeated letter becomes the letter followed by its count (count omitted when 1; multi-digit counts take several slot",
 "problem": [
  "Compress <code>chars</code> <b>in place</b>: each run of a repeated letter becomes the letter followed by its count (count omitted when 1; multi-digit counts take several slots). Return the new length.",
  "Like rewriting a shopping list \"apple, apple, apple\" as \"apple ×3\" on the same sheet: the rewrite is never longer, so you can write over what you've already read."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000.",
  "Must use O(1) extra space."
 ],
 "example": "[a, a, b, b, c, c, c] → 6\n  [a, 2, b, 2, c, 3]\n[a]                   → 1\n[a, b × 12]           → 4\n  [a, b, 1, 2]",
 "exampleNote": "Only the first returned-length slots matter.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Remove Duplicates from Sorted Array II",
  "url": "/notes/dsa/two-pointers/remove-duplicates-from-sorted-array-ii/"
 },
 "next": {
  "title": "Sort Colors",
  "url": "/notes/dsa/two-pointers/sort-colors/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Extra array" hue="blue" title="Build the result, copy back" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> scan run by run, append letter and count to a new array, then copy it into chars.</p>

<ol><li>Find the end of each run.</li><li>Append the letter, plus the digits if the run is longer than 1.</li><li>Copy back; return its length.</li></ol>

```swift
func compress(_ chars: inout [Character]) -> Int {
    var out: [Character] = []
    var i = 0
    while i < chars.count {
        var j = i
        while j < chars.count && chars[j] == chars[i] { j += 1 }
        out.append(chars[i])
        if j - i > 1 { out += Array(String(j - i)) }
        i = j
    }
    chars = out
    return out.count
}
```

<p class="dsa-note">Breaks the O(1) space rule.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Read and write pointers" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> read moves over a whole run; write puts the letter and its digits at the front. A run of length r writes at most r slots, so write never overtakes read.</p>

<ol><li>Find the run [start, read).</li><li>Write the letter; then each digit of the run length if &gt; 1.</li><li>Return write.</li></ol>

```swift
func compress(_ chars: inout [Character]) -> Int {
    var write = 0, read = 0
    while read < chars.count {
        let ch = chars[read], start = read
        while read < chars.count && chars[read] == ch {
            read += 1
        }
        chars[write] = ch
        write += 1
        let run = read - start
        if run > 1 {
            for digit in String(run) {
                chars[write] = digit
                write += 1
            }
        }
    }
    return write
}
```

<p class="dsa-note">The required answer.</p><p class="dsa-why"><b>Why it never overwrites unread data:</b> a run of length r ≥ 2 needs 1 + digits(r) slots, and 1 + digits(r) ≤ r for every r ≥ 2 (2 → 2, 10 → 3, 100 → 4). A run of 1 needs exactly 1 slot.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">chars = <code>[a, a, b, b, c, c, c]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Run</th><th>read after</th><th>Written</th><th>write after</th><th>chars (front)</th></tr></thead><tbody><tr><td>a × 2</td><td class=mono>2</td><td class=mono>a, 2</td><td class=mono>2</td><td class=mono>[a, 2, …]</td></tr><tr><td>b × 2</td><td class=mono>4</td><td class=mono>b, 2</td><td class=mono>4</td><td class=mono>[a, 2, b, 2, …]</td></tr><tr class="hit"><td>c × 3</td><td class=mono>7</td><td class=mono>c, 3</td><td class=mono>6</td><td class=mono>[a, 2, b, 2, c, 3] ✓</td></tr></tbody></table></div>

<p class="dsa-note">Return 6; chars[6] is left as it was.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Extra array</td><td>O(n)</td><td>O(n)</td><td>If space isn't limited</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Read / write</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Rewrite an array <b>in place</b> where the output is never longer than what's been read → a read pointer and a slower write pointer.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A run of 10+ (several digits) · single character · all different (no counts) · whole array one run.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/count-and-say/">#38 Count and Say</a> · <a href="/notes/dsa/two-pointers/remove-duplicates-from-sorted-array/">#26 Remove Duplicates from Sorted Array</a> · <a href="/notes/dsa/data-structure-design/encode-and-decode-strings/">#271 Encode and Decode Strings</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>read finds a run; write the letter, then String(run) digits if run > 1. Return write. O(n), O(1).</p></div></div>
