---
{
 "title": "Flatten a Multilevel Doubly Linked List",
 "lc": 430,
 "difficulty": "Medium",
 "tags": [
  "Doubly linked",
  "DFS",
  "Splice"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 11,
 "technique": "Splice the child list in after its parent",
 "description": "Nodes have prev, next and child pointers; a child starts its own list, which may have children too. Flatten everything into one doubly linked list: a node'",
 "problem": [
  "Nodes have prev, next and child pointers; a child starts its own list, which may have children too. Flatten everything into one doubly linked list: a node's child list comes right after it, before its next. Set all child pointers to nil.",
  "Like expanding nested folders in a file browser: open a folder and its contents appear right below it, before the next item."
 ],
 "constraints": [
  "0 ≤ nodes ≤ 1000.",
  "prev pointers must be correct too."
 ],
 "example": "1 - 2 - 3 - 4\n        |\n        7 - 8\n            |\n            11\n→ 1 2 3 7 8 11 4",
 "exampleNote": "This is a pre-order walk: node, then its child list, then its next.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Insert into a Sorted Circular Linked List",
  "url": "/notes/dsa/linked-list/insert-into-a-sorted-circular-linked-list/"
 },
 "next": {
  "title": "Copy List with Random Pointer",
  "url": "/notes/dsa/linked-list/copy-list-with-random-pointer/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pre-order DFS into an array, relink" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> visit node, child list, next list (in that order) and record nodes. Then rebuild prev / next from the array and clear children.</p>

<ol><li>dfs(node): append, dfs(child), dfs(next).</li><li>Relink neighbours; child = nil.</li></ol>

```swift
func flatten(_ head: Node?) -> Node? {
    var order: [Node] = []
    func dfs(_ node: Node?) {
        guard let node = node else { return }
        order.append(node)
        dfs(node.child)
        dfs(node.next)
    }
    dfs(head)
    for (i, node) in order.enumerated() {
        node.child = nil
        node.prev = i > 0 ? order[i - 1] : nil
        node.next = i + 1 < order.count ? order[i + 1] : nil
    }
    return head
}
```

<p class="dsa-note">Recursion goes as deep as the total number of nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursion that returns the flattened tail" time="O(n)" space="O(depth)" >}}
<p><b>Idea.</b> flatten a child list and get back its last node; then wire node → child … childTail → next.</p>

<ol><li>For each node with a child: childTail = flattenTail(child).</li><li>node ⇄ child; childTail ⇄ old next; child = nil.</li><li>Return the last node seen.</li></ol>

```swift
func flatten(_ head: Node?) -> Node? {
    // flattens the list from head; returns its last node
    func flattenTail(_ head: Node?) -> Node? {
        var cur = head, last: Node? = nil
        while let node = cur {
            let next = node.next
            if let child = node.child {
                let childTail = flattenTail(child)!
                node.next = child; child.prev = node
                node.child = nil
                childTail.next = next; next?.prev = childTail
                last = childTail
            } else {
                last = node
            }
            cur = next
        }
        return last
    }
    _ = flattenTail(head)
    return head
}
```

<p class="dsa-note">Each node is relinked once; the stack only grows with the nesting depth.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Iterative splice, no recursion" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk the top list. At a node with a child, find the child list's tail, splice the whole child list between node and node.next, and keep walking: deeper children are met later in the same walk.</p>

<ol><li>tail = last node of child's level.</li><li>tail ⇄ node.next.</li><li>node ⇄ child; child = nil.</li><li>cur = node.next.</li></ol>

```swift
func flatten(_ head: Node?) -> Node? {
    var cur = head
    while let node = cur {
        if let child = node.child {
            var tail = child  // last node of the child's level
            while let next = tail.next { tail = next }
            tail.next = node.next
            node.next?.prev = tail
            node.next = child
            child.prev = node
            node.child = nil
        }
        cur = node.next
    }
    return head
}
```

<p class="dsa-note">Each level's tail is searched once, so the total work is still O(n).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>At</th><th>Child?</th><th>Splice</th><th>List so far</th></tr></thead><tbody><tr><td>1, 2</td><td>no</td><td></td><td>1 2 3 4</td></tr><tr><td>3</td><td>7 - 8</td><td>tail 8 ⇄ 4</td><td>1 2 3 7 8 4</td></tr><tr><td>7</td><td>no</td><td></td><td>same</td></tr><tr><td>8</td><td>11</td><td>tail 11 ⇄ 4</td><td>1 2 3 7 8 11 4</td></tr><tr class="hit"><td>11, 4</td><td>no</td><td></td><td>done ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS + array</td><td>O(n)</td><td>O(n)</td><td>Easiest to trust</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Return the tail</td><td>O(n)</td><td>O(depth)</td><td>Each node once</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative splice</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nested lists to flatten in place → <b>splice the child level</b> (find its tail) and keep walking.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · child on the last node (tail.next = nil) · deep nesting · fix every prev.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/flatten-binary-tree-to-linked-list/">#114 Flatten Binary Tree to Linked List</a> · #341 Flatten Nested List Iterator</p></div><div class="tk hue-green"><span class="num">In one line</span><p>At a node with a child: find the child level's tail; tail ⇄ node.next; node ⇄ child; child = nil; continue.</p></div></div>
