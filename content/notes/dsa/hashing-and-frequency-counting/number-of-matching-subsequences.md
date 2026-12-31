---
{
 "title": "Number of Matching Subsequences",
 "lc": 792,
 "difficulty": "Medium",
 "tags": [
  "Buckets",
  "Next needed letter"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Hashing in practice",
 "weight": 22,
 "technique": "Words wait for their next letter",
 "description": "How many words in words are subsequences of s?",
 "problem": [
  "How many words in <code>words</code> are <b>subsequences</b> of <code>s</code>?",
  "Like passengers waiting at bus stops named after letters: as the bus (s) passes each stop, the passengers waiting there move on to their next stop."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 5 × 10⁴; 1 ≤ words.count ≤ 5000; 1 ≤ |word| ≤ 50.",
  "Lowercase letters."
 ],
 "example": "s = \"abcde\"\nwords = [\"a\", \"bb\", \"acd\", \"ace\"]\nOutput: 3",
 "exampleNote": "\"bb\" needs two b's; s has one.",
 "approachCount": 3,
 "best": {
  "time": "O(|s| + Σ|w|)",
  "space": "O(W)"
 },
 "prev": {
  "title": "Encode and Decode TinyURL",
  "url": "/notes/dsa/hashing-and-frequency-counting/encode-and-decode-tinyurl/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check each word with two pointers" time="O(W · |s|)" space="O(1)" >}}
<p><b>Idea.</b> run Is Subsequence for every word.</p>

<ol><li>For each word: scan s, advancing on matches.</li><li>Matched the whole word → count.</li></ol>

```swift
func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    let t = Array(s.utf8)
    var total = 0
    for w in words {
        let a = Array(w.utf8)
        var i = 0
        for c in t where i < a.count && c == a[i] { i += 1 }
        if i == a.count { total += 1 }
    }
    return total
}
```

<p class="dsa-note">Up to 5000 × 50,000 = 2.5 × 10⁸ steps.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Position lists + binary search" time="O(|s| + Σ|w| log |s|)" space="O(|s|)" >}}
<p><b>Idea.</b> store where each letter appears in s. For each word, jump to the next position after the previous match with a binary search.</p>

<ol><li><code>pos[c]</code> = sorted positions of c.</li><li>For each letter: first position &gt; prev.</li><li>None → not a subsequence.</li></ol>

```swift
func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    var pos = [[Int]](repeating: [], count: 26)
    for (j, c) in s.utf8.enumerated() { pos[Int(c) - 97].append(j) }
    var total = 0
    outer: for w in words {
        var prev = -1
        for c in w.utf8 {
            let list = pos[Int(c) - 97]
            var lo = 0, hi = list.count  // first > prev
            while lo < hi {
                let mid = (lo + hi) / 2
                if list[mid] <= prev { lo = mid + 1 } else { hi = mid }
            }
            if lo == list.count { continue outer }
            prev = list[lo]
        }
        total += 1
    }
    return total
}
```

<p class="dsa-note">Cost depends on the words' lengths, not |s|.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Buckets by next needed letter" time="O(|s| + Σ|w|)" space="O(W)" >}}
<p><b>Idea.</b> put each word in the bucket of the letter it needs next. Scan s once: for each letter, every word waiting in that bucket advances and moves to its next bucket, or finishes.</p>

<ol><li>Bucket each word by its first letter.</li><li>For each c in s: take that bucket, advance each word.</li><li>Finished → count; else re-bucket.</li></ol>

```swift
func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    let ws = words.map { Array($0.utf8) }
    // waiting[c] = (word index, next position needed)
    var waiting = [[(w: Int, i: Int)]](repeating: [], count: 26)
    for (k, w) in ws.enumerated() { waiting[Int(w[0]) - 97].append((k, 0)) }
    var total = 0
    for c in s.utf8 {
        let ready = waiting[Int(c) - 97]
        waiting[Int(c) - 97] = []
        for (k, i) in ready {
            let next = i + 1
            if next == ws[k].count {
                total += 1
            } else {
                waiting[Int(ws[k][next]) - 97].append((k, next))
            }
        }
    }
    return total
}
```

<p class="dsa-note">Each word letter is handled exactly once.</p><p class="dsa-why"><b>Staff-level extra:</b> duplicate words are common in the tests. Count each distinct word once with a dictionary and add its multiplicity, which can cut the work dramatically.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abcde"</code>, words = [a, bb, acd, ace] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>c</th><th>Words in bucket c</th><th>Result</th><th>Done</th></tr></thead><tbody><tr><td>start</td><td class=mono>a: a, acd, ace · b: bb</td><td class=mono>—</td><td class=mono>0</td></tr><tr><td>a</td><td class=mono>a, acd, ace</td><td class=mono>a done; acd, ace → wait c</td><td class=mono>1</td></tr><tr><td>b</td><td class=mono>bb</td><td class=mono>bb → wait b again</td><td class=mono>1</td></tr><tr><td>c</td><td class=mono>acd, ace</td><td class=mono>acd → wait d; ace → wait e</td><td class=mono>1</td></tr><tr><td>d</td><td class=mono>acd</td><td class=mono>done</td><td class=mono>2</td></tr><tr class="hit"><td>e</td><td class=mono>ace</td><td class=mono>done</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">bb is still waiting for a second b when s ends.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each word separately</td><td>O(W · |s|)</td><td>O(1)</td><td>Few words</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Positions + binary search</td><td>O(|s| + Σ|w| log |s|)</td><td>O(|s|)</td><td>Long s, short words</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Waiting buckets</td><td>O(|s| + Σ|w|)</td><td>O(W)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Many patterns against one text → process the text <b>once</b>, moving each pattern along as its next letter appears (buckets).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicate words · words longer than s · letters absent from s · a word equal to s.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/is-subsequence/">#392 Is Subsequence</a> · #524 Longest Word in Dictionary through Deleting · #1055 Shortest Way to Form String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Bucket words by the next letter they need; scan s once, advancing everything in that letter's bucket. O(|s| + total word length).</p></div></div>
