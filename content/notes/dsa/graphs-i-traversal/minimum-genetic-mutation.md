---
{
 "title": "Minimum Genetic Mutation",
 "lc": 433,
 "difficulty": "Medium",
 "tags": [
  "BFS on states"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 18,
 "technique": "One mutation = change one letter, staying inside the bank",
 "description": "Genes are 8-letter strings over A, C, G, T. One mutation changes one letter, and every intermediate gene must be in bank. Return the fewest mutations from ",
 "problem": [
  "Genes are 8-letter strings over A, C, G, T. One mutation changes one letter, and every intermediate gene must be in bank. Return the fewest mutations from startGene to endGene, or −1.",
  "Genes are nodes; two genes are linked when they differ in one letter and the target is in the bank. BFS levels count mutations. Neighbours can be found by comparing against every bank gene, or by trying all 8 × 3 single-letter changes."
 ],
 "constraints": [
  "0 ≤ bank.length ≤ 10; all genes have length 8."
 ],
 "example": "start = \"AACCGGTT\"\nend   = \"AAACGGTA\"\nbank  = [\"AACCGGTA\", \"AACCGCTA\",\n         \"AAACGGTA\"] → 2",
 "exampleNote": "AACCGGTT → AACCGGTA → AAACGGTA.",
 "approachCount": 2,
 "best": {
  "time": "O(b · 8 · 4)",
  "space": "O(b)"
 },
 "prev": {
  "title": "Open the Lock",
  "url": "/notes/dsa/graphs-i-traversal/open-the-lock/"
 },
 "next": {
  "title": "Minimum Knight Moves",
  "url": "/notes/dsa/graphs-i-traversal/minimum-knight-moves/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS comparing with every bank gene" time="O(b² · 8)" space="O(b)" >}}
<p><b>Idea.</b> from each gene, any unused bank gene that differs in exactly one position is a neighbour.</p>

<ol><li>Queue start; level = steps.</li><li>Pop; equal to end → steps.</li><li>Unused bank genes at distance 1 → mark, queue.</li></ol>

```swift
func minMutation(_ startGene: String, _ endGene: String,
                 _ bank: [String]) -> Int {
    let genes = bank.map { Array($0) }, goal = Array(endGene)
    var used = [Bool](repeating: false, count: genes.count)
    var q = [Array(startGene)], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let g = q[head]; head += 1
            if g == goal { return steps }
            for (i, b) in genes.enumerated() where !used[i] {
                if zip(g, b).filter({ $0 != $1 }).count == 1 {
                    used[i] = true; q.append(b)  // one mutation away
                }
            }
        }
        steps += 1
    }
    return -1
}
```

<p class="dsa-note">Ideal when the bank is tiny, as here.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="BFS generating the 24 mutations" time="O(b · 8 · 4)" space="O(b)" >}}
<p><b>Idea.</b> try every position × every other letter and keep the results that are still unvisited in the bank. Removing a gene from the set marks it visited.</p>

<ol><li>left = Set(bank).</li><li>For each of 8 positions and each other letter: build s.</li><li>left.remove(s) != nil → queue s.</li></ol>

```swift
func minMutation(_ startGene: String, _ endGene: String,
                 _ bank: [String]) -> Int {
    var left = Set(bank)  // bank genes not yet visited
    var q = [startGene], head = 0, steps = 0
    while head < q.count {
        for _ in head..<q.count {
            let g = q[head]; head += 1
            if g == endGene { return steps }
            var chars = Array(g)
            for i in chars.indices {
                let original = chars[i]
                for x in "ACGT" where x != original {
                    chars[i] = x
                    let s = String(chars)
                    if left.remove(s) != nil { q.append(s) }
                }
                chars[i] = original
            }
        }
        steps += 1
    }
    return -1
}
```

<p class="dsa-note">Scales to big banks: the work per gene is fixed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>steps</th><th>Level</th><th>Found in bank</th></tr></thead><tbody><tr><td>0</td><td class=mono>AACCGGTT</td><td class=mono>AACCGGTA</td></tr><tr><td>1</td><td class=mono>AACCGGTA</td><td class=mono>AACCGCTA, AAACGGTA</td></tr><tr class="hit"><td>2</td><td class=mono>AACCGCTA, AAACGGTA</td><td class=mono>AAACGGTA = end → 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare with bank</td><td>O(b² · 8)</td><td>O(b)</td><td>Tiny bank</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Generate mutations</td><td>O(b · 32)</td><td>O(b)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Word/string transformation one character at a time through a dictionary → <b>BFS</b>, neighbours by generating edits.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>start == end → 0 · end not in bank → −1 · empty bank.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/word-ladder/">#127 Word Ladder</a> · <a href="/notes/dsa/graphs-i-traversal/open-the-lock/">#752 Open the Lock</a> · #2059 Minimum Operations to Convert Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>BFS; neighbours = 8 positions × 3 letters that are still in the bank set.</p></div></div>
