---
{
 "title": "Subtree of Another Tree",
 "lc": 572,
 "difficulty": "Easy",
 "tags": [
  "DFS",
  "Serialisation"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 17,
 "technique": "Same Tree at every node",
 "description": "Return whether subRoot appears in root as a full subtree: some node of root together with all its descendants, equal to subRoot.",
 "problem": [
  "Return whether subRoot appears in root as a full subtree: some node of root together with all its descendants, equal to subRoot.",
  "Try Same Tree at every node. Or serialise both trees with markers for missing children: subRoot is a subtree exactly when its string occurs in root's."
 ],
 "constraints": [
  "1 ≤ root ≤ 2000 nodes; 1 ≤ subRoot ≤ 1000 nodes."
 ],
 "example": "root [3,4,5,1,2], sub [4,1,2] → true\nroot [3,4,5,1,2,null,null,null,null,0]\nsub [4,1,2] → false",
 "exampleNote": "In the second, node 4's subtree has an extra 0.",
 "approachCount": 2,
 "best": {
  "time": "O(m + n) with KMP",
  "space": "O(m + n)"
 },
 "prev": {
  "title": "Diameter of Binary Tree",
  "url": "/notes/dsa/binary-tree/diameter-of-binary-tree/"
 },
 "next": {
  "title": "Count Complete Tree Nodes",
  "url": "/notes/dsa/binary-tree/count-complete-tree-nodes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Same Tree check at every node" time="O(m · n)" space="O(h)" >}}
<p><b>Idea.</b> for each node of root, test whether the subtree there equals subRoot.</p>

<ol><li>same(a, b) as in #100.</li><li>isSubtree = same(root, sub) || in left || in right.</li></ol>

```swift
func isSubtree(_ root: TreeNode?, _ subRoot: TreeNode?) -> Bool {
    func same(_ a: TreeNode?, _ b: TreeNode?) -> Bool {
        guard let a = a, let b = b else { return a == nil && b == nil }
        return a.val == b.val && same(a.left, b.left)
            && same(a.right, b.right)
    }
    guard let root = root else { return subRoot == nil }
    return same(root, subRoot) || isSubtree(root.left, subRoot)
        || isSubtree(root.right, subRoot)
}
```

<p class="dsa-note">Simple; worst case compares many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Serialise both, search for the substring" time="O(m + n) with KMP" space="O(m + n)" >}}
<p><b>Idea.</b> preorder with "#" for nil and a separator before every value makes the encoding unique, and stops "12" matching inside "112".</p>

<ol><li>ser: ",val" then left, right; nil → ",#".</li><li>Check whether ser(root) contains ser(sub).</li></ol>

```swift
func isSubtree(_ root: TreeNode?, _ subRoot: TreeNode?) -> Bool {
    func ser(_ n: TreeNode?, _ out: inout String) {
        guard let n = n else { out += ",#"; return }
        out += ",\(n.val)"  // leading comma: whole numbers only
        ser(n.left, &out)
        ser(n.right, &out)
    }
    var a = "", b = ""
    ser(root, &a); ser(subRoot, &b)
    return a.contains(b)  // Foundation; or KMP for O(m + n)
}
```

<p class="dsa-note">String.contains may be quadratic in the worst case; KMP guarantees linear.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">root <code>[3,4,5,1,2]</code>, sub <code>[4,1,2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Tree</th><th>Encoding</th></tr></thead><tbody><tr><td>sub</td><td class=mono>,4,1,#,#,2,#,#</td></tr><tr><td>root</td><td class=mono>,3,4,1,#,#,2,#,#,5,#,#</td></tr><tr class="hit"><td>contains?</td><td class=mono>yes → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Same Tree everywhere</td><td>O(m · n)</td><td>O(h)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Serialise + search</td><td>O(m + n)</td><td>O(m + n)</td><td>Large trees</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Does tree B appear inside tree A" → Same Tree at each node, or <b>serialise and substring-search</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal values in different positions · sub equals root · single nodes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/same-tree/">#100 Same Tree</a> · <a href="/notes/dsa/binary-tree/find-duplicate-subtrees/">#652 Find Duplicate Subtrees</a> · <a href="/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/">#28 Find the Index of the First Occurrence in a String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>same(root, sub) || isSubtree(left) || isSubtree(right); or ser(root).contains(ser(sub)).</p></div></div>
