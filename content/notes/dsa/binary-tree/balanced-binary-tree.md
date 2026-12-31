---
{
 "title": "Balanced Binary Tree",
 "lc": 110,
 "difficulty": "Easy",
 "tags": [
  "Bottom-up DFS",
  "Height"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 15,
 "technique": "Return −1 as soon as unbalanced",
 "description": "Return whether every node's left and right subtree heights differ by at most 1.",
 "problem": [
  "Return whether every node's left and right subtree heights differ by at most 1.",
  "Checking heights from the top recomputes them again and again. Bottom-up, each node gets both heights from its children in one pass, and −1 can signal \"already unbalanced\"."
 ],
 "constraints": [
  "0 ≤ n ≤ 5000."
 ],
 "example": "[3,9,20,null,null,15,7] → true\n[1,2,2,3,3,null,null,4,4] → false",
 "exampleNote": "Balance must hold at every node, not just the root.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Invert Binary Tree",
  "url": "/notes/dsa/binary-tree/invert-binary-tree/"
 },
 "next": {
  "title": "Diameter of Binary Tree",
  "url": "/notes/dsa/binary-tree/diameter-of-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Top-down: check heights at every node" time="O(n²) worst" space="O(h)" >}}
<p><b>Idea.</b> balanced if |height(left) − height(right)| ≤ 1 and both subtrees are balanced.</p>

<ol><li>height(node) recomputed at each level.</li></ol>

```swift
func isBalanced(_ root: TreeNode?) -> Bool {
    func height(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        return 1 + max(height(n.left), height(n.right))
    }
    guard let root = root else { return true }
    return abs(height(root.left) - height(root.right)) <= 1
        && isBalanced(root.left) && isBalanced(root.right)
}
```

<p class="dsa-note">A skewed tree recomputes heights n times.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Bottom-up height with −1 for \"unbalanced\"" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> check(node) returns its height, or −1 if anything below is unbalanced. −1 short-circuits all the way up.</p>

<ol><li>nil → 0.</li><li>Either child −1, or heights differ by &gt; 1 → −1.</li><li>Else 1 + max.</li></ol>

```swift
func isBalanced(_ root: TreeNode?) -> Bool {
    func check(_ n: TreeNode?) -> Int {  // height, or -1
        guard let n = n else { return 0 }
        let l = check(n.left)
        if l == -1 { return -1 }
        let r = check(n.right)
        if r == -1 || abs(l - r) > 1 { return -1 }
        return 1 + max(l, r)
    }
    return check(root) != -1
}
```

<p class="dsa-note">One pass: each node's height is computed once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,2,3,3,null,null,4,4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>l, r</th><th>Returns</th></tr></thead><tbody><tr><td>4, 4</td><td>0, 0</td><td>1</td></tr><tr><td>3 (left)</td><td>1, 1</td><td>2</td></tr><tr><td>3 (right)</td><td>0, 0</td><td>1</td></tr><tr><td>2 (left)</td><td>2, 1</td><td>3</td></tr><tr><td>2 (right)</td><td>0, 0</td><td>1</td></tr><tr class="hit"><td>1</td><td>3, 1</td><td>−1 → false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Top-down</td><td>O(n²)</td><td>O(h)</td><td>Direct reading</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bottom-up −1</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A property needing <b>child heights at every node</b> → compute bottom-up once; use a sentinel for failure.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty (true) · single node · long chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/maximum-depth-of-binary-tree/">#104 Maximum Depth of Binary Tree</a> · <a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a> · <a href="/notes/dsa/binary-tree/balance-a-binary-search-tree/">#1382 Balance a Binary Search Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>check returns height or −1; −1 if a child is −1 or |l − r| &gt; 1.</p></div></div>
