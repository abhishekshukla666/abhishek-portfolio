---
{
 "title": "Minimum Distance Between BST Nodes",
 "lc": 783,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Inorder",
  "prev"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Inorder property",
 "weight": 50,
 "technique": "Closest pair is adjacent in inorder",
 "description": "Return the minimum difference between any two values in the BST.",
 "problem": [
  "Return the minimum difference between any two values in the BST.",
  "Inorder lists the values in sorted order, and in a sorted list the closest pair is always adjacent."
 ],
 "constraints": [
  "2 ≤ n ≤ 100.",
  "Same as #530."
 ],
 "example": "[4,2,6,1,3] → 1\n[1,0,48,null,null,12,49] → 1",
 "exampleNote": "Many adjacent pairs differ by 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Trim a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/trim-a-binary-search-tree/"
 },
 "next": {
  "title": "Minimum Absolute Difference in BST",
  "url": "/notes/dsa/binary-tree/minimum-absolute-difference-in-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Inorder array, compare neighbours" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collect the sorted values, then scan adjacent pairs.</p>

<ol><li>vals = inorder.</li><li>min of vals[i + 1] − vals[i].</li></ol>

```swift
func minDiffInBST(_ root: TreeNode?) -> Int {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    return zip(vals, vals.dropFirst()).map { $1 - $0 }.min()!
}
```

<p class="dsa-note">Simple, with an O(n) array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder with the previous value" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> during inorder, compare each value with the one visited just before it.</p>

<ol><li>prev = nil.</li><li>At each node: best = min(best, val − prev); prev = val.</li></ol>

```swift
func minDiffInBST(_ root: TreeNode?) -> Int {
    var prev: Int? = nil, best = Int.max
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left)
        if let p = prev { best = min(best, n.val - p) }
        prev = n.val
        inorder(n.right)
    }
    inorder(root)
    return best
}
```

<p class="dsa-note">The "prev" pattern behind validate, recover and many more.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,6,1,3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Visit</th><th>prev</th><th>Difference</th><th>best</th></tr></thead><tbody><tr><td>1</td><td>—</td><td></td><td>∞</td></tr><tr><td>2</td><td>1</td><td>1</td><td>1</td></tr><tr><td>3</td><td>2</td><td>1</td><td>1</td></tr><tr class="hit"><td>4, 6</td><td>3, 4</td><td>1, 2</td><td>1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array</td><td>O(n)</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>prev</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Anything about <b>sorted neighbours</b> in a BST → inorder with prev.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two nodes · skewed tree · large gaps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/minimum-absolute-difference-in-bst/">#530 Minimum Absolute Difference in BST</a> · <a href="/notes/dsa/binary-tree/validate-binary-search-tree/">#98 Validate BST</a> · <a href="/notes/dsa/binary-tree/recover-binary-search-tree/">#99 Recover BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder; best = min(best, val − prev); prev = val.</p></div></div>
