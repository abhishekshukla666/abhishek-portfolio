---
{
 "title": "Word Break II",
 "lc": 140,
 "difficulty": "Hard",
 "tags": [
  "Segmentation",
  "Backtracking",
  "Memoisation"
 ],
 "chapter": "String DP",
 "chapterNum": "30",
 "chapterSlug": "string-dp",
 "hue": "coral",
 "subtopic": "Segmentation",
 "weight": 8,
 "technique": "Sentences from i = word + every sentence from its end",
 "description": "Return all sentences formed by inserting spaces into s so that every piece is a dictionary word (words may be reused).",
 "problem": [
  "Return all sentences formed by inserting spaces into s so that every piece is a dictionary word (words may be reused).",
  "Same split as Word Break, but every split must be listed. Backtrack over first words. Memoising the list of sentences for each start index avoids rebuilding the same tails, which matters when many paths reach the same position."
 ],
 "constraints": [
  "1 ≤ |s| ≤ 20; 1 ≤ words ≤ 1000; word length ≤ 10; at most 10⁵ sentences."
 ],
 "example": "\"catsanddog\",\n[cat, cats, and, sand, dog]\n→ [\"cats and dog\", \"cat sand dog\"]\n\"catsandog\" (same words) → []",
 "exampleNote": "Any order of the sentences is accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(n² + output)",
  "space": "O(output)"
 },
 "prev": {
  "title": "Word Break",
  "url": "/notes/dsa/string-dp/word-break/"
 },
 "next": {
  "title": "Wildcard Matching",
  "url": "/notes/dsa/string-dp/wildcard-matching/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Backtracking with a path" time="O(2ⁿ · n) worst" space="O(n) + output" >}}
<p><b>Idea.</b> choose the first word, recurse on the rest, and join the path when the end is reached.</p>

<ol><li>start == n → join path.</li><li>Each word prefix: push, recurse, pop.</li></ol>

```swift
func wordBreak(_ s: String, _ wordDict: [String]) -> [String] {
    let c = Array(s), words = Set(wordDict)
    var path: [String] = [], out: [String] = []
    func go(_ start: Int) {
        if start == c.count { out.append(path.joined(separator: " ")); return }
        for end in start + 1...c.count {
            let w = String(c[start..<end])
            guard words.contains(w) else { continue }
            path.append(w)
            go(end)
            path.removeLast()
        }
    }
    go(0)
    return out
}
```

<p class="dsa-note">Fine for n ≤ 20, the limit here.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Memo: sentences per start index" time="O(n² + output)" space="O(output)" >}}
<p><b>Idea.</b> sentences(i) = for each word s[i..&lt;j], prefix it to every sentence of sentences(j). Cache each list.</p>

<ol><li>sentences(n) = [""].</li><li>Combine word + " " + rest (no space before an empty rest).</li><li>Memo by index.</li></ol>

```swift
func wordBreak(_ s: String, _ wordDict: [String]) -> [String] {
    let c = Array(s), words = Set(wordDict)
    var memo: [Int: [String]] = [:]
    func sentences(_ i: Int) -> [String] {
        if i == c.count { return [""] }
        if let v = memo[i] { return v }
        var r: [String] = []
        for j in i + 1...c.count {
            let w = String(c[i..<j])
            guard words.contains(w) else { continue }
            for rest in sentences(j) {
                r.append(rest.isEmpty ? w : w + " " + rest)
            }
        }
        memo[i] = r
        return r
    }
    return sentences(0)
}
```

<p class="dsa-note">Dead ends return [] once and are never retried.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"catsanddog" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Start</th><th>Words found</th><th>sentences(start)</th></tr></thead><tbody><tr><td>7</td><td>dog</td><td>[dog]</td></tr><tr><td>3 (sand…)</td><td>sand → 7</td><td>[sand dog]</td></tr><tr><td>4 (and…)</td><td>and → 7</td><td>[and dog]</td></tr><tr class="hit"><td>0</td><td>cat → 3, cats → 4</td><td>[cat sand dog, cats and dog] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking</td><td>O(2ⁿ·n)</td><td>O(n)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Memo lists</td><td>O(n² + out)</td><td>O(out)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>List every</b> segmentation → backtracking, memoising the sentence lists per index.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No segmentation → [] · reused words · output size dominates.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/string-dp/word-break/">#139 Word Break</a> · <a href="/notes/dsa/backtracking/palindrome-partitioning/">#131 Palindrome Partitioning</a> · <a href="/notes/dsa/tries/concatenated-words/">#472 Concatenated Words</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>sentences(i) = word + " " + each of sentences(j); memo by i.</p></div></div>
