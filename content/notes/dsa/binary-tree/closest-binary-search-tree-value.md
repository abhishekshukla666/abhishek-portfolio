---
{
 "title": "Closest Binary Search Tree Value",
 "lc": 270,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Walk down",
  "Premium"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 44,
 "technique": "Check each node on the search path",
 "description": "Given a Double target, return the BST value closest to it (the smaller one on a tie).",
 "problem": [
  "Given a Double target, return the BST value closest to it (the smaller one on a tie).",
  "The closest value is always on the path a search for target would take: anything off that path is farther than some node on it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴.",
  "LeetCode Premium problem."
 ],
 "example": "[4,2,5,1,3], target 3.714286 → 4\n[1], target 4.428571 → 1",
 "exampleNote": "On a tie such as 3.5 between 3 and 4, return 3.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Search in a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/search-in-a-binary-search-tree/"
 },
 "next": {
  "title": "Range Sum of BST",
  "url": "/notes/dsa/binary-tree/range-sum-of-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Inorder list, pick the closest" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> list all values (sorted) and take the minimum distance; the first minimum is the smaller value.</p>

<ol><li>Inorder into vals.</li><li>vals.min(by: distance).</li></ol>

```swift
func closestValue(_ root: TreeNode?, _ target: Double) -> Int {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    return vals.min {  // the first minimum: smaller on ties
        abs(Double($0) - target) < abs(Double($1) - target)
    }!
}
```

<p class="dsa-note">Ignores the BST shortcut.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Walk the search path" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> walk toward target as if searching for it, keeping the best value seen.</p>

<ol><li>Better distance, or equal and smaller → best = val.</li><li>Go left if target &lt; val, else right.</li></ol>

```swift
func closestValue(_ root: TreeNode?, _ target: Double) -> Int {
    var cur = root, best = root!.val
    while let n = cur {
        let d = abs(Double(n.val) - target)
        let b = abs(Double(best) - target)
        if d < b || (d == b && n.val < best) { best = n.val }
        cur = target < Double(n.val) ? n.left : n.right
    }
    return best
}
```

<p class="dsa-note">Only one root-to-leaf path is examined.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,5,1,3]</code>, target 3.71 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Distance</th><th>best</th><th>Go</th></tr></thead><tbody><tr><td>4</td><td>0.29</td><td>4</td><td>left</td></tr><tr><td>2</td><td>1.71</td><td>4</td><td>right</td></tr><tr class="hit"><td>3</td><td>0.71</td><td>4</td><td>right → nil ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Inorder list</td><td>O(n)</td><td>O(n)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Search path</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Closest value / floor / ceiling in a BST → <b>walk the search path</b>, tracking the best.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Ties (smaller wins) · target outside the range · single node.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#272 Closest BST Value II · <a href="/notes/dsa/binary-tree/search-in-a-binary-search-tree/">#700 Search in a BST</a> · <a href="/notes/dsa/binary-tree/inorder-successor-in-bst/">#285 Inorder Successor in BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>walk toward target; update best on a smaller distance (or equal and smaller value).</p></div></div>
