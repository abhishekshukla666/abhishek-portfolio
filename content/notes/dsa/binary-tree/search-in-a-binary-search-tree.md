---
{
 "title": "Search in a Binary Search Tree",
 "lc": 700,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Walk down"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 43,
 "technique": "Go left if smaller, right if bigger",
 "description": "Return the node whose value is val (its subtree), or nil.",
 "problem": [
  "Return the node whose value is val (its subtree), or nil.",
  "The BST rule (left &lt; node &lt; right) means every comparison rules out a whole subtree, so the search walks a single path."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000; values distinct."
 ],
 "example": "[4,2,7,1,3], val = 2 → [2,1,3]\n[4,2,7,1,3], val = 5 → []",
 "exampleNote": "O(h): log n when balanced, n when skewed.",
 "approachCount": 2,
 "best": {
  "time": "O(h)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Serialize and Deserialize Binary Tree",
  "url": "/notes/dsa/binary-tree/serialize-and-deserialize-binary-tree/"
 },
 "next": {
  "title": "Closest Binary Search Tree Value",
  "url": "/notes/dsa/binary-tree/closest-binary-search-tree-value/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion" time="O(h)" space="O(h)" >}}
<p><b>Idea.</b> equal → found; otherwise recurse into the only side that can contain val.</p>

<ol><li>nil → nil.</li><li>val == root.val → root.</li><li>Recurse left or right.</li></ol>

```swift
func searchBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    guard let root = root else { return nil }
    if val == root.val { return root }
    return searchBST(val < root.val ? root.left : root.right, val)
}
```

<p class="dsa-note">Tail recursion; easy to turn into a loop.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Loop" time="O(h)" space="O(1)" >}}
<p><b>Idea.</b> the same walk without the call stack.</p>

<ol><li>While cur exists and isn't val: step left or right.</li></ol>

```swift
func searchBST(_ root: TreeNode?, _ val: Int) -> TreeNode? {
    var cur = root
    while let n = cur, n.val != val {
        cur = val < n.val ? n.left : n.right
    }
    return cur
}
```

<p class="dsa-note">The building block of every BST operation.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[4,2,7,1,3]</code>, val = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Compare</th><th>Go</th></tr></thead><tbody><tr><td>4</td><td>3 &lt; 4</td><td>left</td></tr><tr><td>2</td><td>3 &gt; 2</td><td>right</td></tr><tr class="hit"><td>3</td><td>equal</td><td>found ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(h)</td><td>O(h)</td><td>Short</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Loop</td><td>O(h)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Find in a BST → <b>one path down</b>, comparing at each node.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Not present · root matches · skewed tree.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/insert-into-a-binary-search-tree/">#701 Insert into a BST</a> · <a href="/notes/dsa/binary-tree/closest-binary-search-tree-value/">#270 Closest BST Value</a> · <a href="/notes/dsa/binary-tree/delete-node-in-a-bst/">#450 Delete Node in a BST</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>while cur.val != val: cur = val &lt; cur.val ? left : right.</p></div></div>
