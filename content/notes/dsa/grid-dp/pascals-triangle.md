---
{
 "title": "Pascal's Triangle",
 "lc": 118,
 "difficulty": "Easy",
 "tags": [
  "Grid DP",
  "Combinatorics"
 ],
 "chapter": "Grid DP",
 "chapterNum": "31",
 "chapterSlug": "grid-dp",
 "hue": "coral",
 "subtopic": "",
 "weight": 1,
 "technique": "Each inner entry = sum of the two above it",
 "description": "Return the first numRows rows of Pascal's triangle.",
 "problem": [
  "Return the first numRows rows of Pascal's triangle.",
  "Every row starts and ends with 1, and each inner entry is the sum of the two entries above it. Entry k of row i is also the binomial coefficient C(i, k), which can be built left to right with C(i, k) = C(i, k − 1) · (i − k + 1) / k."
 ],
 "constraints": [
  "1 ≤ numRows ≤ 30."
 ],
 "example": "numRows = 5 →\n[1], [1,1], [1,2,1],\n[1,3,3,1], [1,4,6,4,1]",
 "exampleNote": "Row 4: 1, 4, 6, 4, 1 = C(4, 0 … 4).",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n²) output"
 },
 "prev": null,
 "next": {
  "title": "Unique Paths",
  "url": "/notes/dsa/grid-dp/unique-paths/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Build from the previous row" time="O(n²)" space="O(n²) output" >}}
<p><b>Idea.</b> the DP itself: row i = 1, then prev[j − 1] + prev[j] for the inner entries, then 1.</p>

<ol><li>rows = [[1]].</li><li>Row i: inner j in 1 ..&lt; i sums two neighbours above.</li><li>Append 1 at both ends.</li></ol>

```swift
func generate(_ numRows: Int) -> [[Int]] {
    var rows = [[1]]
    for i in stride(from: 1, to: numRows, by: 1) {
        let p = rows[i - 1]
        var row = [1]
        for j in 1..<i { row.append(p[j - 1] + p[j]) }
        row.append(1)
        rows.append(row)
    }
    return rows
}
```

<p class="dsa-note">The output is the table, so O(n²) space is unavoidable.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binomial coefficients directly" time="O(n²)" space="O(n²) output" >}}
<p><b>Idea.</b> C(i, k) = C(i, k − 1) · (i − k + 1) / k; the division is always exact.</p>

<ol><li>Start each row with 1.</li><li>Multiply then divide for k = 1 … i.</li></ol>

```swift
func generate(_ numRows: Int) -> [[Int]] {
    (0..<numRows).map { i in
        var row = [1]
        for k in stride(from: 1, through: i, by: 1) {
            row.append(row[k - 1] * (i - k + 1) / k)  // exact
        }
        return row
    }
}
```

<p class="dsa-note">Handy when only one row (#119) is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">numRows = 5 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Inner sums</th><th>Row</th></tr></thead><tbody><tr><td>0</td><td></td><td>1</td></tr><tr><td>1</td><td></td><td>1 1</td></tr><tr><td>2</td><td>1 + 1</td><td>1 2 1</td></tr><tr><td>3</td><td>1 + 2, 2 + 1</td><td>1 3 3 1</td></tr><tr class="hit"><td>4</td><td>1 + 3, 3 + 3, 3 + 1</td><td>1 4 6 4 1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Previous row</td><td>O(n²)</td><td>O(n²)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binomials</td><td>O(n²)</td><td>O(n²)</td><td>Single row</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Each cell is the <b>sum of the cells above</b> → build row by row from the previous one.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>numRows = 1 → [[1]] · row 1 has no inner entries.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#119 Pascal's Triangle II · <a href="/notes/dsa/grid-dp/unique-paths/">#62 Unique Paths</a> · <a href="/notes/dsa/grid-dp/triangle/">#120 Triangle</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>row = 1, prev[j − 1] + prev[j], 1.</p></div></div>
