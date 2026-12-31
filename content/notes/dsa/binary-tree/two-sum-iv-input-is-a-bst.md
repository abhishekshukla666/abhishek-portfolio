---
{
 "title": "Two Sum IV - Input is a BST",
 "lc": 653,
 "difficulty": "Easy",
 "tags": [
  "BST",
  "Hash set",
  "Two pointers"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Basic BST operations",
 "weight": 46,
 "technique": "Inorder is sorted → two pointers",
 "description": "Return whether two different nodes sum to k.",
 "problem": [
  "Return whether two different nodes sum to k.",
  "Any traversal plus a Set works, as for Two Sum. Using the BST: inorder gives a sorted array, and two pointers from both ends finish it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "[5,3,6,2,4,null,7], k = 9  → true\n[5,3,6,2,4,null,7], k = 28 → false",
 "exampleNote": "2 + 7 = 9.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Range Sum of BST",
  "url": "/notes/dsa/binary-tree/range-sum-of-bst/"
 },
 "next": {
  "title": "Insert into a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/insert-into-a-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with a Set of seen values" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> for each node, check whether k − val was seen; then add val.</p>

<ol><li>seen.contains(k − val) → true.</li><li>Insert; recurse.</li></ol>

```swift
func findTarget(_ root: TreeNode?, _ k: Int) -> Bool {
    var seen = Set<Int>()
    func dfs(_ n: TreeNode?) -> Bool {
        guard let n = n else { return false }
        if seen.contains(k - n.val) { return true }
        seen.insert(n.val)
        return dfs(n.left) || dfs(n.right)
    }
    return dfs(root)
}
```

<p class="dsa-note">Doesn't use the BST property at all.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Inorder array + two pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> inorder gives the values sorted; move i up when the sum is too small and j down when too big.</p>

<ol><li>vals = inorder.</li><li>i = 0, j = n − 1; compare vals[i] + vals[j] with k.</li></ol>

```swift
func findTarget(_ root: TreeNode?, _ k: Int) -> Bool {
    var vals: [Int] = []
    func inorder(_ n: TreeNode?) {
        guard let n = n else { return }
        inorder(n.left); vals.append(n.val); inorder(n.right)
    }
    inorder(root)
    var i = 0, j = vals.count - 1
    while i < j {
        let s = vals[i] + vals[j]
        if s == k { return true }
        if s < k { i += 1 } else { j -= 1 }
    }
    return false
}
```

<p class="dsa-note">With two BST iterators (one forward, one backward) this needs only O(h) memory.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">inorder <code>[2,3,4,5,6,7]</code>, k = 9 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i, j</th><th>Sum</th><th>Move</th></tr></thead><tbody><tr class="hit"><td>2, 7</td><td>9</td><td>found ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set</td><td>O(n)</td><td>O(n)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Inorder + two pointers</td><td>O(n)</td><td>O(n)</td><td>Uses BST order</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pair sum in a BST → <b>inorder (sorted)</b> + two pointers.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Same node twice (not allowed) · single node · negatives.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/two-sum/">#1 Two Sum</a> · <a href="/notes/dsa/two-pointers/two-sum-ii-input-array-is-sorted/">#167 Two Sum II</a> · <a href="/notes/dsa/binary-tree/binary-search-tree-iterator/">#173 BST Iterator</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>inorder → sorted; i, j from both ends.</p></div></div>
