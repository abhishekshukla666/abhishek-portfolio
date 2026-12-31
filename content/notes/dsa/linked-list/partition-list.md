---
{
 "title": "Partition List",
 "lc": 86,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Two dummies",
  "Stable"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Pointer rewiring and dummy node",
 "weight": 5,
 "technique": "Two lists, then join",
 "description": "Rearrange the list so all nodes with value < x come before nodes with value ≥ x, keeping the original order inside each group.",
 "problem": [
  "Rearrange the list so all nodes with value &lt; x come before nodes with value ≥ x, keeping the original order inside each group.",
  "Like sorting people into two queues without letting anyone cut ahead in their own queue, then joining the queues."
 ],
 "constraints": [
  "0 ≤ n ≤ 200; −100 ≤ values, x ≤ 200."
 ],
 "example": "1 → 4 → 3 → 2 → 5 → 2, x = 3\n→ 1 → 2 → 2 → 4 → 3 → 5\n\n2 → 1, x = 2 → 1 → 2",
 "exampleNote": "4 still comes before 3 and 5: the order within the group is kept.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Delete Node in a Linked List",
  "url": "/notes/dsa/linked-list/delete-node-in-a-linked-list/"
 },
 "next": {
  "title": "Odd Even Linked List",
  "url": "/notes/dsa/linked-list/odd-even-linked-list/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Split values into two arrays, rebuild" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collect small and big values in order, then build small + big.</p>

<ol><li>v &lt; x → small, else big.</li><li>Build a new list from small + big.</li></ol>

```swift
func partition(_ head: ListNode?, _ x: Int) -> ListNode? {
    var small: [Int] = [], big: [Int] = [], cur = head
    while let n = cur {
        if n.val < x { small.append(n.val) } else { big.append(n.val) }
        cur = n.next
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in small + big { tail.next = ListNode(v); tail = tail.next! }
    return dummy.next
}
```

<p class="dsa-note">Allocates n new nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two dummy lists, then join" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk once and append each node to the end of a "less" list or a "more" list. Join less → more at the end.</p>

<ol><li>Two dummies, two tails.</li><li>Append each node to the right tail.</li><li>more.next = nil; less.next = moreHead.next.</li></ol>

```swift
func partition(_ head: ListNode?, _ x: Int) -> ListNode? {
    let lessHead = ListNode(0), moreHead = ListNode(0)
    var less = lessHead, more = moreHead, cur = head
    while let n = cur {
        if n.val < x { less.next = n; less = n }
        else { more.next = n; more = n }
        cur = n.next
    }
    more.next = nil  // old link may point back: cycle
    less.next = moreHead.next
    return lessHead.next
}
```

<p class="dsa-note">Cutting more's tail matters: it may still point into the less list, which would make a cycle.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 4 → 3 → 2 → 5 → 2</code>, x = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Node</th><th>&lt; 3?</th><th>less</th><th>more</th></tr></thead><tbody><tr><td>1</td><td>yes</td><td>1</td><td></td></tr><tr><td>4</td><td>no</td><td>1</td><td>4</td></tr><tr><td>3</td><td>no</td><td>1</td><td>4 3</td></tr><tr><td>2</td><td>yes</td><td>1 2</td><td>4 3</td></tr><tr><td>5</td><td>no</td><td>1 2</td><td>4 3 5</td></tr><tr class="hit"><td>2</td><td>yes</td><td>1 2 2</td><td>4 3 5 → join ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Arrays + rebuild</td><td>O(n)</td><td>O(n)</td><td>Quick to write</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two dummies</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split a list into groups while keeping order → <b>one dummy per group</b>, append, then stitch.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty · all &lt; x · all ≥ x · last node goes to less (more's tail must be cut).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/odd-even-linked-list/">#328 Odd Even Linked List</a> · <a href="/notes/dsa/two-pointers/sort-colors/">#75 Sort Colors</a> · #2161 Partition Array According to Given Pivot</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Two dummies; append each node to less or more; more.next = nil; less.next = moreHead.next.</p></div></div>
