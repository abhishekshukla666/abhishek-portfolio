---
{
 "title": "Reverse Nodes in k-Group",
 "lc": 25,
 "difficulty": "Hard",
 "tags": [
  "Reversal",
  "Dummy node",
  "Groups"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "In-place reversal",
 "weight": 26,
 "technique": "Check k nodes exist, reverse, reconnect",
 "description": "Reverse the nodes k at a time. A last group shorter than k stays as it is. Change links, not values.",
 "problem": [
  "Reverse the nodes k at a time. A last group shorter than k stays as it is. Change links, not values.",
  "Reverse Linked List, applied group by group: the hard part is reconnecting each reversed group to the one before and after it."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 5000.",
  "Follow-up: O(1) extra memory."
 ],
 "example": "1 → 2 → 3 → 4 → 5, k = 2\n→ 2 → 1 → 4 → 3 → 5\n\nk = 3 → 3 → 2 → 1 → 4 → 5",
 "exampleNote": "With k = 3, the leftover 4 → 5 is too short and stays.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reorder List",
  "url": "/notes/dsa/linked-list/reorder-list/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Values in an array, reverse each full chunk" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> copy values, reverse every complete block of k, write them back.</p>

<ol><li>vals = all values.</li><li>For each full block: reverse it.</li><li>Write back.</li></ol>

```swift
func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    for s in stride(from: 0, through: vals.count - k, by: k) {
        vals[s..<(s + k)].reverse()
    }
    cur = head
    for v in vals { cur!.val = v; cur = cur!.next }
    return head
}
```

<p class="dsa-note">Breaks the "links, not values" rule; useful as a check.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Recursion: reverse one group, recurse on the rest" time="O(n)" space="O(n / k) stack" >}}
<p><b>Idea.</b> check that k nodes exist. Reverse those k, with the first node's next set to the result of reversing the rest.</p>

<ol><li>Fewer than k nodes → return head.</li><li>prev = reverseKGroup(the (k + 1)-th node).</li><li>Reverse k nodes onto prev.</li></ol>

```swift
func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    var probe = head
    for _ in 0..<k {  // fewer than k left → keep as is
        guard let p = probe else { return head }
        probe = p.next
    }
    var prev = reverseKGroup(probe, k), cur = head
    for _ in 0..<k {  // reverse k nodes onto the rest
        let n = cur!
        cur = n.next; n.next = prev; prev = n
    }
    return prev
}
```

<p class="dsa-note">Short, but one stack frame per group.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Iterative with groupPrev" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> groupPrev is the node before the current group. Find the group's k-th node; reverse the group so its old first node points at the next group; then hook groupPrev to the new first node and move groupPrev to the old first.</p>

<ol><li>kth = k steps from groupPrev; none → stop.</li><li>groupNext = kth.next.</li><li>Reverse from groupPrev.next until groupNext, starting prev = groupNext.</li><li>groupPrev.next = kth; groupPrev = old first.</li></ol>

```swift
func reverseKGroup(_ head: ListNode?, _ k: Int) -> ListNode? {
    let dummy = ListNode(0, head)
    var groupPrev = dummy
    while true {
        var kth: ListNode? = groupPrev
        for _ in 0..<k { kth = kth?.next }
        guard let groupEnd = kth else { break }
        let groupNext = groupEnd.next
        var prev = groupNext, cur = groupPrev.next  // reverse
        while cur !== groupNext {
            let n = cur!
            cur = n.next; n.next = prev; prev = n
        }
        let oldFirst = groupPrev.next!  // now the group's tail
        groupPrev.next = groupEnd
        groupPrev = oldFirst
    }
    return dummy.next
}
```

<p class="dsa-note">Starting the reversal with prev = groupNext connects the group's tail for free.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>1 → 2 → 3 → 4 → 5</code>, k = 2 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>groupPrev</th><th>Group</th><th>After</th><th>groupPrev =</th></tr></thead><tbody><tr><td>dummy</td><td>1 2</td><td>dummy → 2 → 1 → 3</td><td>1</td></tr><tr><td>1</td><td>3 4</td><td>… 1 → 4 → 3 → 5</td><td>3</td></tr><tr class="hit"><td>3</td><td>5 (short)</td><td>stop → 2 1 4 3 5 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Values</td><td>O(n)</td><td>O(n)</td><td>Check only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Recursion</td><td>O(n)</td><td>O(n / k)</td><td>Compact</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Iterative</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reverse in fixed-size blocks → <b>count k ahead</b>, reverse with prev = next block, reconnect through groupPrev.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 1 (unchanged) · k = n · n not a multiple of k.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/swap-nodes-in-pairs/">#24 Swap Nodes in Pairs</a> · <a href="/notes/dsa/linked-list/reverse-linked-list-ii/">#92 Reverse Linked List II</a> · #2074 Reverse Nodes in Even Length Groups</p></div><div class="tk hue-green"><span class="num">In one line</span><p>kth = k ahead of groupPrev; reverse with prev = kth.next; groupPrev.next = kth; groupPrev = old first.</p></div></div>
