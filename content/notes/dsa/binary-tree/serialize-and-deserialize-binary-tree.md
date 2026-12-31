---
{
 "title": "Serialize and Deserialize Binary Tree",
 "lc": 297,
 "difficulty": "Hard",
 "tags": [
  "Design",
  "Preorder",
  "BFS"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Construction and serialization",
 "weight": 42,
 "technique": "Preorder with markers for missing children",
 "description": "Design serialize (tree → String) and deserialize (String → identical tree).",
 "problem": [
  "Design serialize (tree → String) and deserialize (String → identical tree).",
  "A traversal alone loses the shape, but a traversal that also writes a marker for every missing child is enough to rebuild it exactly."
 ],
 "constraints": [
  "0 ≤ n ≤ 10⁴; −1000 ≤ val ≤ 1000.",
  "Any format works if it round-trips."
 ],
 "example": "[1,2,3,null,null,4,5]\npreorder: 1,2,#,#,3,4,#,#,5,#,#\nlevel:    1,2,3,#,#,4,5,#,#,#,#",
 "exampleNote": "Both strings rebuild the same tree.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Construct Quad Tree",
  "url": "/notes/dsa/binary-tree/construct-quad-tree/"
 },
 "next": {
  "title": "Search in a Binary Search Tree",
  "url": "/notes/dsa/binary-tree/search-in-a-binary-search-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Level order with markers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> BFS writes each node's value (or # for nil), enqueuing children of real nodes. Reading back, each real node takes the next two tokens as its children.</p>

<ol><li>serialize: BFS including nils.</li><li>deserialize: queue of built nodes; assign two tokens each.</li></ol>

```swift
class Codec {
    func serialize(_ root: TreeNode?) -> String {
        var out: [String] = [], q: [TreeNode?] = [root], head = 0
        while head < q.count {
            let node = q[head]; head += 1
            guard let n = node else { out.append("#"); continue }
            out.append(String(n.val))
            q.append(n.left); q.append(n.right)
        }
        return out.joined(separator: ",")
    }
    func deserialize(_ data: String) -> TreeNode? {
        let t = data.split(separator: ",")
        guard let first = t.first, first != "#" else { return nil }
        let root = TreeNode(Int(first)!)
        var q = [root], head = 0, i = 1
        func make(_ s: Substring) -> TreeNode? {
            s == "#" ? nil : TreeNode(Int(s)!)
        }
        while head < q.count {
            let n = q[head]; head += 1
            n.left = make(t[i]); n.right = make(t[i + 1])
            i += 2
            q += [n.left, n.right].compactMap { $0 }
        }
        return root
    }
}
```

<p class="dsa-note">The same format LeetCode uses to display trees.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Preorder with markers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> write val, left, right recursively, with # for nil. Reading back is the same recursion: take a token; # → nil; else a node whose left and right are read next.</p>

<ol><li>serialize: preorder, # for nil.</li><li>deserialize: shared index; go() builds node, left, right.</li></ol>

```swift
class Codec {
    func serialize(_ root: TreeNode?) -> String {
        var out: [String] = []
        func go(_ n: TreeNode?) {
            guard let n = n else { out.append("#"); return }
            out.append(String(n.val))
            go(n.left); go(n.right)
        }
        go(root)
        return out.joined(separator: ",")
    }
    func deserialize(_ data: String) -> TreeNode? {
        let tokens = data.split(separator: ",")
        var i = 0
        func go() -> TreeNode? {
            let t = tokens[i]; i += 1
            guard t != "#" else { return nil }
            let n = TreeNode(Int(t)!)
            n.left = go()
            n.right = go()
            return n
        }
        return go()
    }
}
```

<p class="dsa-note">Shortest code; recursion depth is the tree height.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">deserialize <code>1,2,#,#,3,4,#,#,5,#,#</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Token</th><th>Action</th></tr></thead><tbody><tr><td>1</td><td>root 1; read its left</td></tr><tr><td>2, #, #</td><td>left = 2 (a leaf)</td></tr><tr><td>3</td><td>right = 3; read its children</td></tr><tr class="hit"><td>4 # #, 5 # #</td><td>3's children 4 and 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Level order</td><td>O(n)</td><td>O(n)</td><td>LeetCode format</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Preorder</td><td>O(n)</td><td>O(n)</td><td>Shortest code</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Encode a tree's shape → any traversal <b>plus a marker for every nil</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty tree · negative values · deep chain (recursion depth).</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#449 Serialize and Deserialize BST · <a href="/notes/dsa/binary-tree/find-duplicate-subtrees/">#652 Find Duplicate Subtrees</a> · #331 Verify Preorder Serialization</p></div><div class="tk hue-green"><span class="num">In one line</span><p>preorder with #; deserialize: token # → nil, else node(left = go(), right = go()).</p></div></div>
