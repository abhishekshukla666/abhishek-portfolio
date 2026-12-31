---
{
 "title": "Construct Quad Tree",
 "lc": 427,
 "difficulty": "Medium",
 "tags": [
  "Divide and conquer",
  "Grid"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Construction and serialization",
 "weight": 41,
 "technique": "Split into four; merge four equal leaves",
 "description": "Represent an n × n grid of 0s and 1s (n a power of 2) as a quad tree: a region whose values are all equal is a leaf; otherwise it has four children for its",
 "problem": [
  "Represent an n × n grid of 0s and 1s (n a power of 2) as a quad tree: a region whose values are all equal is a leaf; otherwise it has four children for its quarters.",
  "Either check whether a region is uniform before splitting, or build the four quarters first and merge them when all four are leaves with the same value."
 ],
 "constraints": [
  "n = 2ˣ, 0 ≤ x ≤ 6.",
  "Node(val, isLeaf) with topLeft, topRight, bottomLeft, bottomRight."
 ],
 "example": "[[0,1],\n [1,0]]\n→ root (not a leaf) with four leaves\n   0, 1, 1, 0",
 "exampleNote": "For a non-leaf node, val can be anything.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Maximum Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-binary-tree/"
 },
 "next": {
  "title": "Serialize and Deserialize Binary Tree",
  "url": "/notes/dsa/binary-tree/serialize-and-deserialize-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Check uniform first, then split" time="O(n² log n)" space="O(log n)" >}}
<p><b>Idea.</b> scan the region; if every cell matches, it's a leaf; otherwise recurse on the four quarters.</p>

<ol><li>uniform → leaf.</li><li>h = size / 2; four recursive calls.</li></ol>

```swift
func construct(_ grid: [[Int]]) -> Node? {
    func build(_ r: Int, _ c: Int, _ size: Int) -> Node {
        let v = grid[r][c]
        let uniform = (r..<(r + size)).allSatisfy { i in
            (c..<(c + size)).allSatisfy { grid[i][$0] == v }
        }
        if uniform { return Node(v == 1, true) }
        let h = size / 2, node = Node(true, false)
        node.topLeft = build(r, c, h)
        node.topRight = build(r, c + h, h)
        node.bottomLeft = build(r + h, c, h)
        node.bottomRight = build(r + h, c + h, h)
        return node
    }
    return build(0, 0, grid.count)
}
```

<p class="dsa-note">Cells are rescanned at every level.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Build the quarters, then merge" time="O(n²)" space="O(log n)" >}}
<p><b>Idea.</b> a single cell is a leaf. After building four quarters, if all are leaves with the same value, return one leaf instead.</p>

<ol><li>size 1 → leaf.</li><li>kids = four quarters.</li><li>All leaves, same val → merged leaf; else internal node.</li></ol>

```swift
func construct(_ grid: [[Int]]) -> Node? {
    func build(_ r: Int, _ c: Int, _ size: Int) -> Node {
        if size == 1 { return Node(grid[r][c] == 1, true) }
        let h = size / 2
        let kids = [build(r, c, h), build(r, c + h, h),
                    build(r + h, c, h), build(r + h, c + h, h)]
        if kids.allSatisfy({ $0.isLeaf && $0.val == kids[0].val }) {
            return Node(kids[0].val, true)  // merge
        }
        let node = Node(true, false)
        node.topLeft = kids[0]; node.topRight = kids[1]
        node.bottomLeft = kids[2]; node.bottomRight = kids[3]
        return node
    }
    return build(0, 0, grid.count)
}
```

<p class="dsa-note">Each cell is looked at once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[[0,1],[1,0]]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Region</th><th>Result</th></tr></thead><tbody><tr><td>4 single cells</td><td>leaves 0, 1, 1, 0</td></tr><tr class="hit"><td>2 × 2</td><td>values differ → internal node ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Check then split</td><td>O(n² log n)</td><td>O(log n)</td><td>Direct</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Build then merge</td><td>O(n²)</td><td>O(log n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Recursive 2-D subdivision → <b>build the four quarters</b>, merge when they're identical leaves.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1 × 1 grid · all zeros (one leaf) · checkerboard.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#558 Logical OR of Two Binary Grids Represented as Quad-Trees · <a href="/notes/dsa/divide-and-conquer/sort-an-array/">#912 Sort an Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>size 1 → leaf; build 4; all leaves with equal val → one leaf; else internal.</p></div></div>
