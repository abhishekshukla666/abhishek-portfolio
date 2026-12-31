---
{
 "title": "Binary Tree Maximum Path Sum",
 "lc": 124,
 "difficulty": "Hard",
 "tags": [
  "Bottom-up DFS",
  "Global best"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 24,
 "technique": "Return the best arm; drop negative arms",
 "description": "A path is any sequence of connected nodes (each used once), not necessarily through the root. Return the maximum sum of a non-empty path.",
 "problem": [
  "A path is any sequence of connected nodes (each used once), not necessarily through the root. Return the maximum sum of a non-empty path.",
  "Diameter with values: through its highest node, a path is node + best left arm + best right arm. An arm with a negative sum is better left out (use 0)."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁴; −1000 ≤ val ≤ 1000."
 ],
 "example": "[1,2,3]               → 6\n[-10,9,20,null,null,15,7] → 42\n[-3]                  → -3",
 "exampleNote": "15 → 20 → 7 skips the negative root.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(h)"
 },
 "prev": {
  "title": "Flatten Binary Tree to Linked List",
  "url": "/notes/dsa/binary-tree/flatten-binary-tree-to-linked-list/"
 },
 "next": {
  "title": "Average of Levels in Binary Tree",
  "url": "/notes/dsa/binary-tree/average-of-levels-in-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Best arms recomputed per node" time="O(n²) worst" space="O(h)" >}}
<p><b>Idea.</b> for every node, compute the best downward arm on each side from scratch and combine.</p>

<ol><li>arm(n) = val + max(0, arm(left), arm(right)).</li><li>best = max over nodes of val + max(0, armL) + max(0, armR).</li></ol>

```swift
func maxPathSum(_ root: TreeNode?) -> Int {
    func arm(_ n: TreeNode?) -> Int {  // best downward sum
        guard let n = n else { return 0 }
        return n.val + max(0, arm(n.left), arm(n.right))
    }
    var best = Int.min
    func each(_ n: TreeNode?) {
        guard let n = n else { return }
        best = max(best, n.val + max(0, arm(n.left))
                               + max(0, arm(n.right)))
        each(n.left); each(n.right)
    }
    each(root)
    return best
}
```

<p class="dsa-note">Arms are recomputed for each ancestor.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One DFS returning the best gain" time="O(n)" space="O(h)" >}}
<p><b>Idea.</b> gain(node) = val + max(0, gain(left), gain(right)) is what a parent can use. On the side, best = max(best, val + max(0, l) + max(0, r)), the best path peaking here.</p>

<ol><li>l = max(0, gain(left)), r = max(0, gain(right)).</li><li>best = max(best, val + l + r).</li><li>Return val + max(l, r).</li></ol>

```swift
func maxPathSum(_ root: TreeNode?) -> Int {
    var best = Int.min
    func gain(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let l = max(0, gain(n.left))  // drop negative arms
        let r = max(0, gain(n.right))
        best = max(best, n.val + l + r)  // path peaks at n
        return n.val + max(l, r)  // one arm for the parent
    }
    _ = gain(root)
    return best
}
```

<p class="dsa-note">best starts at Int.min so all-negative trees work.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[−10,9,20,null,null,15,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>l, r</th><th>best</th><th>Returns</th></tr></thead><tbody><tr><td>9</td><td>0, 0</td><td>9</td><td>9</td></tr><tr><td>15</td><td>0, 0</td><td>15</td><td>15</td></tr><tr><td>7</td><td>0, 0</td><td>15</td><td>7</td></tr><tr class="hit"><td>20</td><td>15, 7</td><td>42</td><td>35</td></tr><tr><td>−10</td><td>9, 35</td><td>42 ✓</td><td>25</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Arms per node</td><td>O(n²)</td><td>O(h)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>One DFS</td><td>O(n)</td><td>O(h)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Best path anywhere with values → <b>return one arm, record both arms + node</b>; clamp arms at 0.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative (single best node) · single node · path through the root not optimal.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/diameter-of-binary-tree/">#543 Diameter of Binary Tree</a> · <a href="/notes/dsa/binary-tree/longest-univalue-path/">#687 Longest Univalue Path</a> · #2538 Difference Between Maximum and Minimum Price Sum</p></div><div class="tk hue-green"><span class="num">In one line</span><p>l, r = max(0, gain(children)); best = max(best, val + l + r); return val + max(l, r).</p></div></div>
