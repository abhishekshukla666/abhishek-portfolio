---
{
 "title": "Insert into a Binary Search Tree",
 "lc": 701,
 "difficulty": "Medium",
 "tags": [
  "BST",
  "Walk down"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 47,
 "technique": "Walk to the empty spot, attach",
 "description": "Insert val (not already present) and return the root. Any valid BST is accepted.",
 "problem": [
  "Insert val (not already present) and return the root. Any valid BST is accepted.",
  "Search for val: the search ends at an empty child pointer, which is exactly where val belongs as a new leaf."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴; val is new."
 ],
 "example": "[4,2,7,1,3], val = 5 → [4,2,7,1,3,5]",
 "exampleNote": "5 becomes 7's left child.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Two Sum IV - Input is a BST",
  "url": "/notes/dsa/binary-tree/two-sum-iv-input-is-a-bst/"
 },
 "next": {
  "title": "Delete Node in a BST",
  "url": "/notes/dsa/binary-tree/delete-node-in-a-bst/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion returning the subtree root" time="O(h)" space="O(h)" >}}
<p><b>Idea.</b> insert into the correct subtree and reattach what comes back; nil becomes the new node.</p>

<ol><li>nil → TreeNode(val).</li><li>Recurse left or right; reassign.</li><li>Return root.</li></ol>

```swift
func insertIntoBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return TreeNode(val) }
    if val < root.val { root.left = insertIntoBST(root.left, val) }
    else { root.right = insertIntoBST(root.right, val) }
    return root
}
```

<p class="dsa-note">Reassigning the child handles the empty spot naturally.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Loop to the parent of the empty spot" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> walk down; when the next child is nil, attach the new node there.</p>

<ol><li>Empty tree → new node.</li><li>Step until the chosen child is nil; attach.</li></ol>

```swift
func insertIntoBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return TreeNode(val) }
    var cur = root
    while true {
        if val < cur.val {
            guard let l = cur.left else {
                cur.left = TreeNode(val); break
            }
            cur = l
        } else {
            guard let r = cur.right else {
                cur.right = TreeNode(val); break
            }
            cur = r
        }
    }
    return root
}
```

<p class="dsa-note">No recursion.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,7,1,3]</code>, val = 5 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Compare</th><th>Action</th></tr></thead><tbody><tr><td>4</td><td>5 &gt; 4</td><td>right</td></tr><tr class="hit"><td>7</td><td>5 &lt; 7</td><td>left is nil → attach ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(h)</td><td>O(h)</td><td>Shortest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Loop</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Insert into a BST → <b>search until nil</b>, attach a leaf.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty tree · new min or max · skewed tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/search-in-a-binary-search-tree/">#700 Search in a BST</a> · <a href="/notes/dsa/binary-tree/delete-node-in-a-bst/">#450 Delete Node in a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>nil → new node; else recurse into the side and reassign.</p></div></div>
