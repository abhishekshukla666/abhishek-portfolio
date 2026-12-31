---
{
 "title": "Populating Next Right Pointers in Each Node II",
 "lc": 117,
 "difficulty": "Medium",
 "tags": [
  "Level linked list",
  "Dummy node",
  "O(1) space"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "BFS and level order",
 "weight": 30,
 "technique": "Build the next level with a dummy + tail",
 "description": "Same as #116, but the tree can be any binary tree: children may be missing anywhere.",
 "problem": [
  "Same as #116, but the tree can be any binary tree: children may be missing anywhere.",
  "Walk the current level via next, and append each child you meet to the tail of the next level's list. A dummy node in front makes the first append need no special case."
 ],
 "constraints": [
  "0 ≤ n ≤ 6000.",
  "Follow-up: O(1) extra space."
 ],
 "example": "[1,2,3,4,5,null,7]\n→ 1 → nil\n  2 → 3 → nil\n  4 → 5 → 7 → nil",
 "exampleNote": "5 → 7 skips the missing child of 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Populating Next Right Pointers in Each Node",
  "url": "/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node/"
 },
 "next": {
  "title": "Maximum Width of Binary Tree",
  "url": "/notes/dsa/binary-tree/maximum-width-of-binary-tree/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS level arrays" time="O(n)" space="O(width)" >}}
<p><b>Idea.</b> the same as #116: link consecutive nodes in each level array.</p>

<ol><li>level[i].next = level[i + 1].</li></ol>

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

<p class="dsa-note">Missing children are simply not in the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dummy + tail for the next level" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> for each level: a fresh dummy; walk the level by next; every existing child is linked after tail. dummy.next is the next level's head.</p>

<ol><li>dummy, tail = dummy.</li><li>For node in level: append left, right.</li><li>head = dummy.next.</li></ol>

```swift
func connect(_ root: Node?) -> Node? {
    var head = root  // first node of the current level
    while head != nil {
        let dummy = Node(0)  // before the next level's head
        var tail = dummy, cur = head
        while let node = cur {
            if let l = node.left { tail.next = l; tail = l }
            if let r = node.right { tail.next = r; tail = r }
            cur = node.next
        }
        head = dummy.next
    }
    return root
}
```

<p class="dsa-note">Merging-with-a-tail from linked lists, applied to tree levels.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1,2,3,4,5,null,7]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Level walked</th><th>Next level built</th></tr></thead><tbody><tr><td>1</td><td>2 → 3</td></tr><tr class="hit"><td>2 → 3</td><td>4 → 5 → 7</td></tr><tr><td>4 → 5 → 7</td><td>empty → stop ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>BFS arrays</td><td>O(n)</td><td>O(width)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dummy + tail</td><td>O(n)</td><td>O(1)</td><td>Follow-up answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Level links in an arbitrary tree, O(1) space → <b>dummy + tail</b> per level.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · levels with gaps · single chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/populating-next-right-pointers-in-each-node/">#116 Populating Next Right Pointers</a> · <a href="/notes/dsa/linked-list/merge-two-sorted-lists/">#21 Merge Two Sorted Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>per level: dummy; walk via next appending children to tail; head = dummy.next.</p></div></div>
