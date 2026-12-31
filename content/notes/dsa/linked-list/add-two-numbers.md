---
{
 "title": "Add Two Numbers",
 "lc": 2,
 "difficulty": "Medium",
 "tags": [
  "Linked list",
  "Carry",
  "Dummy node"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Merging and list arithmetic",
 "weight": 15,
 "technique": "Column addition with a carry",
 "description": "Two non-negative numbers are stored as lists of digits in reverse order (ones digit first). Return their sum in the same form.",
 "problem": [
  "Two non-negative numbers are stored as lists of digits in <b>reverse order</b> (ones digit first). Return their sum in the same form.",
  "Reverse order is a gift: it's exactly the order you add on paper, right to left, carrying as you go."
 ],
 "constraints": [
  "1 ≤ lengths ≤ 100: far too big for Int.",
  "No leading zeros except the number 0."
 ],
 "example": "2 → 4 → 3  +  5 → 6 → 4\n(342 + 465 = 807)\n→ 7 → 0 → 8\n\n9 → 9 → 9 + 9 → 9\n→ 8 → 9 → 0 → 1",
 "exampleNote": "A final carry adds one more digit.",
 "approachCount": 2,
 "best": {
  "time": "O(max(n, m))",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Intersection of Two Linked Lists",
  "url": "/notes/dsa/linked-list/intersection-of-two-linked-lists/"
 },
 "next": {
  "title": "Add Two Numbers II",
  "url": "/notes/dsa/linked-list/add-two-numbers-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Digits into arrays, add, rebuild" time="O(n + m)" space="O(n + m)" >}}
<p><b>Idea.</b> copy the digits out, add them column by column in an array, then turn the result into a list.</p>

<ol><li>Read both digit arrays.</li><li>Add with a carry into an array.</li><li>Build the list.</li></ol>

```swift
func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    func digits(_ l: ListNode?) -> [Int] {
        var d: [Int] = [], c = l
        while let n = c { d.append(n.val); c = n.next }
        return d
    }
    let a = digits(l1), b = digits(l2)
    var sum: [Int] = [], carry = 0
    for i in 0..<max(a.count, b.count) {
        let s = (i < a.count ? a[i] : 0) + (i < b.count ? b[i] : 0) + carry
        sum.append(s % 10); carry = s / 10
    }
    if carry > 0 { sum.append(carry) }
    let dummy = ListNode(0)
    var tail = dummy
    for d in sum { tail.next = ListNode(d); tail = tail.next! }
    return dummy.next
}
```

<p class="dsa-note">Converting to Int would overflow at 19 digits, so arrays it is; but the copy isn't needed.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Walk both lists with a carry" time="O(max(n, m))" space="O(1) extra" >}}
<p><b>Idea.</b> read one digit from each list (0 once a list ends), add the carry, write sum % 10, keep sum / 10. Continue while either list or the carry remains.</p>

<ol><li>sum = a + b + carry.</li><li>Append sum % 10; carry = sum / 10.</li><li>Loop condition includes carry &gt; 0.</li></ol>

```swift
func addTwoNumbers(_ l1: ListNode?, _ l2: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = l1, b = l2, carry = 0
    while a != nil || b != nil || carry > 0 {
        let sum = (a?.val ?? 0) + (b?.val ?? 0) + carry
        carry = sum / 10
        tail.next = ListNode(sum % 10)
        tail = tail.next!
        a = a?.next; b = b?.next
    }
    return dummy.next
}
```

<p class="dsa-note">Putting carry in the loop condition handles the extra final digit with no special case.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>2 → 4 → 3</code> + <code>5 → 6 → 4</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a</th><th>b</th><th>carry in</th><th>sum</th><th>Digit</th><th>carry out</th></tr></thead><tbody><tr><td>2</td><td>5</td><td>0</td><td>7</td><td>7</td><td>0</td></tr><tr><td>4</td><td>6</td><td>0</td><td>10</td><td>0</td><td>1</td></tr><tr class="hit"><td>3</td><td>4</td><td>1</td><td>8</td><td>8</td><td>0 → 7 → 0 → 8 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Arrays</td><td>O(n + m)</td><td>O(n + m)</td><td>Extra copies</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Walk + carry</td><td>O(max)</td><td>O(1) extra</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Numbers as digit lists, ones first → <b>column addition</b> with a carry; loop while a, b or carry remain.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Different lengths · final carry · 0 + 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/linked-list/add-two-numbers-ii/">#445 Add Two Numbers II</a> · #67 Add Binary · #415 Add Strings</p></div><div class="tk hue-green"><span class="num">In one line</span><p>sum = a + b + carry; digit = sum % 10; carry = sum / 10; while a || b || carry.</p></div></div>
