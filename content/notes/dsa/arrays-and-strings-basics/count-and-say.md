---
{
 "title": "Count and Say",
 "lc": 38,
 "difficulty": "Medium",
 "tags": [
  "Run-length",
  "Simulation"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 18,
 "technique": "Run-length encode n − 1 times",
 "description": "Start with \"1\". Each next term reads the previous one aloud as runs: \"1211\" is \"one 1, one 2, two 1s\" → \"111221\". Return the nth term.",
 "problem": [
  "Start with \"1\". Each next term <b>reads the previous one aloud</b> as runs: \"1211\" is \"one 1, one 2, two 1s\" → \"111221\". Return the nth term.",
  "Like describing a row of beads to someone on the phone: \"three red, one blue, two red\"."
 ],
 "constraints": [
  "1 ≤ n ≤ 30.",
  "Terms grow by about 30% each step: the 30th has 4,462 characters."
 ],
 "example": "n = 1 → \"1\"\nn = 2 → \"11\"\nn = 3 → \"21\"\nn = 4 → \"1211\"\nn = 5 → \"111221\"",
 "exampleNote": "Each term describes the one before it.",
 "approachCount": 3,
 "best": {
  "time": "O(L)",
  "space": "O(L)"
 },
 "prev": {
  "title": "Zigzag Conversion",
  "url": "/notes/dsa/arrays-and-strings-basics/zigzag-conversion/"
 },
 "next": {
  "title": "One Edit Distance",
  "url": "/notes/dsa/arrays-and-strings-basics/one-edit-distance/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Recursion" hue="blue" title="Describe countAndSay(n − 1)" time="O(L)" space="O(L + n)" >}}
<p><b>Idea.</b> get the previous term recursively, then walk it in runs and write "count + digit" for each run.</p>

<ol><li>n == 1 → "1".</li><li>For each run <code>i..&lt;j</code>: append count and digit.</li></ol>

```swift
func countAndSay(_ n: Int) -> String {
    if n == 1 { return "1" }
    let prev = Array(countAndSay(n - 1))
    var result = ""
    var i = 0
    while i < prev.count {
        var j = i
        while j < prev.count && prev[j] == prev[i] { j += 1 }
        result += "\(j - i)\(prev[i])"
        i = j
    }
    return result
}
```

<p class="dsa-note">L = total length of all terms; each term is built once.</p>
{{< /approach >}}

{{< approach n="2" kind="Iterative" hue="blue" title="Loop n − 1 times" time="O(L)" space="O(L)" >}}
<p><b>Idea.</b> the same run-length encoding in a loop, so there is no recursion stack.</p>

<ol><li><code>term = "1"</code>.</li><li>n − 1 times: encode term into <code>next</code>.</li></ol>

```swift
func countAndSay(_ n: Int) -> String {
    var term: [Character] = ["1"]
    for _ in 1..<n {
        var next: [Character] = []
        var i = 0
        while i < term.count {
            var j = i
            while j < term.count && term[j] == term[i] { j += 1 }
            next += Array(String(j - i))
            next.append(term[i])
            i = j
        }
        term = next
    }
    return String(term)
}
```

<p class="dsa-note">Same work, no stack frames.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bytes and single-digit counts" time="O(L)" space="O(L)" >}}
<p><b>Idea.</b> a run in this sequence is never longer than 3, so each count is one digit. Work on ASCII bytes and append <code>48 + count</code> directly.</p>

<ol><li>Reserve twice the current length.</li><li>Append the count byte, then the digit byte.</li></ol>

```swift
func countAndSay(_ n: Int) -> String {
    var term: [UInt8] = [UInt8(ascii: "1")]
    for _ in 1..<n {
        var next: [UInt8] = []
        next.reserveCapacity(term.count * 2)
        var i = 0
        while i < term.count {
            var j = i
            while j < term.count && term[j] == term[i] { j += 1 }
            next.append(UInt8(48 + (j - i)))  // count is 1...3
            next.append(term[i])
            i = j
        }
        term = next
    }
    return String(decoding: term, as: UTF8.self)
}
```

<p class="dsa-note">Same O(L), with far fewer allocations.</p><p class="dsa-why"><b>Why at most 3?</b> A run of four equal digits would have to come from describing "x x" twice in a row, which itself would have been a longer run. Conway proved it; I also checked it for every term up to n = 30.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">Building up to n = 5</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>n</th><th>Previous term read aloud</th><th>Term</th></tr></thead><tbody><tr><td>1</td><td class=mono>—</td><td class=mono>1</td></tr><tr><td>2</td><td class=mono>one 1</td><td class=mono>11</td></tr><tr><td>3</td><td class=mono>two 1s</td><td class=mono>21</td></tr><tr><td>4</td><td class=mono>one 2, one 1</td><td class=mono>1211</td></tr><tr class="hit"><td>5</td><td class=mono>one 1, one 2, two 1s</td><td class=mono>111221 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Each term only depends on the one before it.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Recursion</td><td>O(L)</td><td>O(L + n)</td><td>Mirrors the definition</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Iterative</td><td>O(L)</td><td>O(L)</td><td>No stack</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bytes + single digits</td><td>O(L)</td><td>O(L)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Describe the runs" → <b>run-length encoding</b>: find each run <code>i..&lt;j</code> with an inner while loop.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → "1" (the loop runs zero times) · counts stay single digits · don't use string concatenation in a hot loop.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/string-compression/">#443 String Compression</a> · <a href="/notes/dsa/data-structure-design/encode-and-decode-strings/">#271 Encode and Decode Strings</a> · #1531 String Compression II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>term = "1"; repeat n − 1 times: for each run i..<j append (j − i) then the digit. O(total length).</p></div></div>
