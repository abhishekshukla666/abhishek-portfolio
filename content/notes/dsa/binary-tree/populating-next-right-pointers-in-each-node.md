---
{
 "title": "Populating Next Right Pointers in Each Node",
 "lc": 116,
 "difficulty": "Medium",
 "tags": [
  "BFS",
  "O(1) space",
  "Perfect tree"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 29,
 "technique": "Use this level's next to wire the next level",
 "description": "In a perfect binary tree (all leaves on one level, every parent has two children), set each node's next to the node on its right in the same level, or nil.",
 "problem": [
  "In a perfect binary tree (all leaves on one level, every parent has two children), set each node's next to the node on its right in the same level, or nil.",
  "Once a level is wired, you can walk it like a linked list. While walking, wire the children: left → right, and right → the left child of the next parent."
 ],
 "constraints": [
  "0 ≤ n ≤ 2¹² − 1; perfect tree.",
  "Follow-up: O(1) extra space."
 ],
 "example": "[1,2,3,4,5,6,7]\n→ 1 → nil\n  2 → 3 → nil\n  4 → 5 → 6 → 7 → nil",
 "exampleNote": "5 → 6 crosses from one parent to the next.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Binary Tree Zigzag Level Order Traversal",
  "url": "/notes/dsa/binary-tree/binary-tree-zigzag-level-order-traversal/"
 },
 "next": {
  "title": "Populating Next Right Pointers in Each Node II",
  "url": "/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS level arrays" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> link each node in a level to the one after it.</p>

<ol><li>level[i].next = level[i + 1].</li><li>Next level.</li></ol>

```swift
func connect(_ root: Node?) -> Node? {
    var level = root.map { [$0] } ?? []
    while !level.isEmpty {
        for i in 0..<(level.count - 1) { level[i].next = level[i + 1] }
        level = level.flatMap { [$0.left, $0.right] }
                     .compactMap { $0 }  // next level
    }
    return root
}
```

<p class="dsa-note">Works for any tree, but uses O(width).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Walk each level by next, wire the children" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> start at the leftmost node of a level. For each node: left.next = right, and right.next = node.next?.left. Then drop to the next level's leftmost node.</p>

<ol><li>leftmost = root.</li><li>Walk cur = cur.next across the level.</li><li>leftmost = leftmost.left.</li></ol>

```swift
func connect(_ root: Node?) -> Node? {
    var leftmost = root
    while let start = leftmost, start.left != nil {
        var cur: Node? = start
        while let node = cur {
            node.left!.next = node.right  // same parent
            node.right!.next = node.next?.left  // next parent
            cur = node.next
        }
        leftmost = start.left
    }
    return root
}
```

<p class="dsa-note">The tree's own next pointers replace the queue.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4,5,6,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level walked</th><th>Wires</th></tr></thead><tbody><tr><td>1</td><td class=mono>2 → 3</td></tr><tr class="hit"><td>2 → 3</td><td class=mono>4 → 5, 5 → 6 (via 2.next = 3), 6 → 7</td></tr><tr><td>4 … 7</td><td class=mono>no children → stop ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS arrays</td><td>O(n)</td><td>O(width)</td><td>Any tree</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Walk by next</td><td>O(n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Wire nodes on the same level in O(1) space → <b>walk the level above via next</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · single node · rightmost nodes stay nil.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node-ii/">#117 Populating Next Right Pointers II</a> · <a href="/notes/dsa/binary-tree/binary-tree-right-side-view/">#199 Right Side View</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>for each node on a level: left.next = right; right.next = next?.left; go down via leftmost.left.</p></div></div>
