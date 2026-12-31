---
{
 "title": "Convert Sorted Array to Binary Search Tree",
 "lc": 108,
 "difficulty": "Easy",
 "tags": [
  "Divide and conquer",
  "Balanced"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Navigation and construction",
 "weight": 58,
 "technique": "Middle element is the root",
 "description": "Build a height-balanced BST from a sorted array.",
 "problem": [
  "Build a height-balanced BST from a sorted array.",
  "Choose the middle element as the root: half the values go left, half go right, and the same rule builds each half."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; strictly increasing."
 ],
 "example": "[-10,-3,0,5,9] → [0,-3,9,-10,null,5]\n[1,3] → [3,1] or [1,null,3]",
 "exampleNote": "Several balanced answers are accepted.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(log n)"
 },
 "prev": {
  "title": "Inorder Successor in BST II",
  "url": "/notes/dsa/binary-tree/inorder-successor-in-bst-ii/"
 },
 "next": {
  "title": "Lowest Common Ancestor of a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/lowest-common-ancestor-of-a-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion on slices" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> root = middle; recurse on the left and right slices (copied).</p>

<ol><li>Empty → nil.</li><li>mid = count / 2.</li><li>Build both halves.</li></ol>

```swift
func sortedArrayToBST(_ nums: [Int]) -> TreeNode? {
    guard !nums.isEmpty else { return nil }
    let mid = nums.count / 2
    let root = TreeNode(nums[mid])
    root.left = sortedArrayToBST(Array(nums[..<mid]))
    root.right = sortedArrayToBST(Array(nums[(mid + 1)...]))
    return root
}
```

<p class="dsa-note">Array(…) copies each half.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Recursion on index ranges" time="O(n)" space="O(log n)" >}}
<p><b>Idea.</b> the same split, passing lo and hi instead of copying.</p>

<ol><li>build(lo, hi): lo &gt; hi → nil.</li><li>mid = (lo + hi) / 2.</li></ol>

```swift
func sortedArrayToBST(_ nums: [Int]) -> TreeNode? {
    func build(_ lo: Int, _ hi: Int) -> TreeNode? {
        guard lo <= hi else { return nil }
        let mid = (lo + hi) / 2
        let root = TreeNode(nums[mid])
        root.left = build(lo, mid - 1)
        root.right = build(mid + 1, hi)
        return root
    }
    return build(0, nums.count - 1)
}
```

<p class="dsa-note">Each element becomes one node; no copying.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[-10,-3,0,5,9]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Range</th><th>mid</th><th>Root</th></tr></thead><tbody><tr><td>0…4</td><td>2</td><td>0</td></tr><tr><td>0…1</td><td>0</td><td>−10 (right child −3)</td></tr><tr class="hit"><td>3…4</td><td>3</td><td>5 (right child 9) ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Slices</td><td>O(n log n)</td><td>O(n)</td><td>Short</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Index ranges</td><td>O(n)</td><td>O(log n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Balanced BST from sorted data → <b>middle as root</b>, recurse on halves.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One element · two elements · large n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/convert-sorted-list-to-binary-search-tree/">#109 Convert Sorted List to BST</a> · <a href="/notes/dsa/binary-tree/balance-a-binary-search-tree/">#1382 Balance a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>build(lo, hi): mid root; left build(lo, mid − 1); right build(mid + 1, hi).</p></div></div>
