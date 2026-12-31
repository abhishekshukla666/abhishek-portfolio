---
{
 "title": "Distribute Coins in Binary Tree",
 "lc": 979,
 "difficulty": "Medium",
 "tags": [
  "Bottom-up DFS",
  "Flow"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 20,
 "technique": "Every edge carries |excess| coins",
 "description": "n nodes hold n coins in total. One move sends a coin along an edge. Return the fewest moves so every node has exactly one coin.",
 "problem": [
  "n nodes hold n coins in total. One move sends a coin along an edge. Return the fewest moves so every node has exactly one coin.",
  "Look at the edge above a subtree: the subtree has (coins − nodes) extra (or missing) coins, and exactly that many must cross this edge. Sum |excess| over all edges."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; total coins = n."
 ],
 "example": "[3,0,0] → 2\n[0,3,0] → 3",
 "exampleNote": "Second: two coins go up from the left child, then one goes down to the right.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Longest Univalue Path",
  "url": "/notes/dsa/binary-tree/longest-univalue-path/"
 },
 "next": {
  "title": "Find Duplicate Subtrees",
  "url": "/notes/dsa/binary-tree/find-duplicate-subtrees/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count nodes and coins per subtree" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> return (nodes, coins) for each subtree; the edge into a child subtree carries |coins − nodes| coins.</p>

<ol><li>(n, c) = 1 + children's nodes, val + children's coins.</li><li>moves += |c − n| for each child subtree.</li></ol>

```swift
func distributeCoins(_ root: TreeNode?) -> Int {
    var moves = 0
    func dfs(_ node: TreeNode?) -> (nodes: Int, coins: Int) {
        guard let node = node else { return (0, 0) }
        let l = dfs(node.left), r = dfs(node.right)
        moves += abs(l.coins - l.nodes) + abs(r.coins - r.nodes)
        return (1 + l.nodes + r.nodes,
                node.val + l.coins + r.coins)
    }
    _ = dfs(root)
    return moves
}
```

<p class="dsa-note">The insight made explicit with two numbers.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Return the excess directly" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> excess = coins − nodes of a subtree = val − 1 + excess(left) + excess(right). The edge to each child carries |excess(child)|.</p>

<ol><li>l, r = excess of children.</li><li>moves += |l| + |r|.</li><li>Return val − 1 + l + r.</li></ol>

```swift
func distributeCoins(_ root: TreeNode?) -> Int {
    var moves = 0
    func excess(_ node: TreeNode?) -> Int {
        guard let node = node else { return 0 }
        let l = excess(node.left), r = excess(node.right)
        moves += abs(l) + abs(r)  // coins crossing each edge
        return node.val - 1 + l + r
    }
    _ = excess(root)
    return moves
}
```

<p class="dsa-note">Positive excess flows up, negative flows down; both cost one move per coin.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[0, 3, 0]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>l, r</th><th>moves</th><th>Returns</th></tr></thead><tbody><tr><td>3 (left)</td><td>0, 0</td><td>0</td><td>+2</td></tr><tr><td>0 (right)</td><td>0, 0</td><td>0</td><td>−1</td></tr><tr class="hit"><td>0 (root)</td><td>+2, −1</td><td>3 ✓</td><td>0</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>(nodes, coins)</td><td>O(n)</td><td>O(h)</td><td>Explicit</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Excess</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Balance a quantity over a tree with unit moves → each edge costs <b>|subtree surplus|</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already balanced (0) · all coins at one leaf.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/advanced-dp/binary-tree-cameras/">#968 Binary Tree Cameras</a> · #2049 Count Nodes With the Highest Score</p></div><div class="tk hue-green"><span class="num">In one line</span><p>excess = val − 1 + l + r; moves += |l| + |r|.</p></div></div>
