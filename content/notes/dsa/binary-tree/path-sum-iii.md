---
{
 "title": "Path Sum III",
 "lc": 437,
 "difficulty": "Medium",
 "tags": [
  "Prefix sum",
  "Hash map",
  "Backtracking"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Top-down DFS (pass state down)",
 "weight": 13,
 "technique": "Subarray Sum Equals K on the root path",
 "description": "Count downward paths (any start, any end, going parent → child) whose values sum to targetSum.",
 "problem": [
  "Count downward paths (any start, any end, going parent → child) whose values sum to targetSum.",
  "On the path from the root to the current node, a valid path ending here is a suffix whose sum is target. With prefix sums, that's \"how many earlier prefixes equal current − target?\" — Subarray Sum Equals K on a tree."
 ],
 "constraints": [
  "0 ≤ n ≤ 1000; values may be negative; sums may exceed 32 bits."
 ],
 "example": "[10,5,-3,3,2,null,11,3,-2,null,1]\ntarget 8 → 3",
 "exampleNote": "5→3, 5→2→1 and −3→11.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Maximum Difference Between Node and Ancestor",
  "url": "/notes/dsa/binary-tree/maximum-difference-between-node-and-ancestor/"
 },
 "next": {
  "title": "Invert Binary Tree",
  "url": "/notes/dsa/binary-tree/invert-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Start a downward count at every node" time="O(n²)" space="O(h)" >}}
<p><b>Idea.</b> for each node, count paths starting there by walking down with a running sum.</p>

<ol><li>from(node, sum): count if sum + val == target; recurse.</li><li>Repeat from every node.</li></ol>

```swift
func pathSum(_ root: TreeNode?, _ targetSum: Int) -> Int {
    func from(_ node: TreeNode?, _ sum: Int) -> Int {
        guard let node = node else { return 0 }
        let s = sum + node.val
        return (s == targetSum ? 1 : 0)
            + from(node.left, s) + from(node.right, s)
    }
    guard let root = root else { return 0 }
    return from(root, 0) + pathSum(root.left, targetSum)
        + pathSum(root.right, targetSum)
}
```

<p class="dsa-note">Quadratic for a skewed tree.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prefix sums on the current root path" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> keep a count of prefix sums along the current root path. At a node with prefix s, paths ending here = count[s − target]. Add s before going down; remove it on the way back so other branches don't see it.</p>

<ol><li>count[0] = 1.</li><li>s += val; found += count[s − target].</li><li>count[s] += 1; recurse; count[s] −= 1.</li></ol>

```swift
func pathSum(_ root: TreeNode?, _ targetSum: Int) -> Int {
    var count: [Int: Int] = [0: 1]  // prefix sums on the path
    func dfs(_ node: TreeNode?, _ sum: Int) -> Int {
        guard let node = node else { return 0 }
        let s = sum + node.val
        var found = count[s - targetSum, default: 0]
        count[s, default: 0] += 1
        found += dfs(node.left, s) + dfs(node.right, s)
        count[s]! -= 1  // leave this branch
        return found
    }
    return dfs(root, 0)
}
```

<p class="dsa-note">The removal step is what makes it a tree version of #560.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">path 10 → 5 → 3, target 8 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>s</th><th>Look up s − 8</th><th>found</th></tr></thead><tbody><tr><td>10</td><td>10</td><td>2 → 0</td><td>0</td></tr><tr><td>5</td><td>15</td><td>7 → 0</td><td>0</td></tr><tr class="hit"><td>3</td><td>18</td><td>10 → 1 (path 5→3)</td><td>1</td></tr><tr><td>…</td><td></td><td></td><td>total 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>From every node</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix sums</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count downward paths with a sum → <b>prefix-sum counts</b> on the root path, removed when backtracking.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative values · zero-sum segments · target equal to a single node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · #112 Path Sum · <a href="/notes/dsa/binary-tree/path-sum-ii/">#113 Path Sum II</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>found = count[s − target]; count[s] += 1; recurse; count[s] −= 1.</p></div></div>
