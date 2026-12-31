---
{
 "title": "Count Good Nodes in Binary Tree",
 "lc": 1448,
 "difficulty": "Medium",
 "tags": [
  "DFS",
  "Max so far"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 11,
 "technique": "Good if val ≥ max on the path",
 "description": "A node is good if no node on the path from the root to it has a greater value. Count the good nodes.",
 "problem": [
  "A node is good if no node on the path from the root to it has a greater value. Count the good nodes.",
  "All a node needs to know is the largest value above it, so pass that down."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵."
 ],
 "example": "[3,1,4,3,null,1,5] → 4\n[3,3,null,4,2]     → 3\n[1]                → 1",
 "exampleNote": "Ties count: a 3 under a 3 is good.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Sum Root to Leaf Numbers",
  "url": "/notes/dsa/binary-tree/sum-root-to-leaf-numbers/"
 },
 "next": {
  "title": "Maximum Difference Between Node and Ancestor",
  "url": "/notes/dsa/binary-tree/maximum-difference-between-node-and-ancestor/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pass the whole path, check its max" time="O(n · h)" space="O(h)" >}}
<p><b>Idea.</b> keep the path of values and compare each node against all of them.</p>

<ol><li>Good if val ≥ every value on the path.</li><li>Push, recurse, pop.</li></ol>

```swift
func goodNodes(_ root: TreeNode?) -> Int {
    var path: [Int] = [], count = 0
    func dfs(_ node: TreeNode?) {
        guard let node = node else { return }
        if path.allSatisfy({ $0 <= node.val }) { count += 1 }
        path.append(node.val)
        dfs(node.left); dfs(node.right)
        path.removeLast()
    }
    dfs(root)
    return count
}
```

<p class="dsa-note">Recomputes the max at every node.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Pass the max so far" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> the only fact about the path that matters is its maximum.</p>

<ol><li>good = val ≥ maxSoFar.</li><li>Recurse with max(maxSoFar, val).</li></ol>

```swift
func goodNodes(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?, _ maxSoFar: Int) -> Int {
        guard let node = node else { return 0 }
        let good = node.val >= maxSoFar ? 1 : 0
        let m = max(maxSoFar, node.val)
        return good + dfs(node.left, m) + dfs(node.right, m)
    }
    return dfs(root, Int.min)
}
```

<p class="dsa-note">Reduce the state you carry to what the decision needs.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[3,1,4,3,null,1,5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>maxSoFar</th><th>Good?</th></tr></thead><tbody><tr><td>3 (root)</td><td>−∞</td><td>yes</td></tr><tr><td>1</td><td>3</td><td>no</td></tr><tr><td>3 (under 1)</td><td>3</td><td>yes</td></tr><tr><td>4</td><td>3</td><td>yes</td></tr><tr><td>1 (under 4)</td><td>4</td><td>no</td></tr><tr class="hit"><td>5</td><td>4</td><td>yes → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Whole path</td><td>O(n · h)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max so far</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A node's answer depends on an <b>aggregate of its ancestors</b> → pass that aggregate down.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · all equal (all good) · strictly decreasing path.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/maximum-difference-between-node-and-ancestor/">#1026 Maximum Difference Between Node and Ancestor</a> · <a href="/notes/dsa/binary-tree/sum-root-to-leaf-numbers/">#129 Sum Root to Leaf Numbers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>dfs(node, m): (val ≥ m ? 1 : 0) + children with max(m, val).</p></div></div>
