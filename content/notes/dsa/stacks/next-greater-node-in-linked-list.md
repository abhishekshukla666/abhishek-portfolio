---
{
 "title": "Next Greater Node In Linked List",
 "lc": 1019,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Linked list"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 34,
 "technique": "Copy values, then next greater",
 "description": "For each node, find the value of the first later node with a strictly larger value (0 if none). Return the answers as an array.",
 "problem": [
  "For each node, find the value of the first later node with a strictly larger value (0 if none). Return the answers as an array.",
  "Next greater element on a list: copy the values out, then run the usual stack."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴."
 ],
 "example": "2 → 1 → 5          → [5, 5, 0]\n2 → 7 → 4 → 3 → 5  → [7, 0, 5, 5, 0]",
 "exampleNote": "Missing answers are 0 here, not −1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Shortest Unsorted Continuous Subarray",
  "url": "/notes/dsa/stacks/shortest-unsorted-continuous-subarray/"
 },
 "next": {
  "title": "Sum of Subarray Minimums",
  "url": "/notes/dsa/stacks/sum-of-subarray-minimums/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="From each node, walk forward" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> for each node, walk the rest of the list for a bigger value.</p>

<ol><li>For node a: first later b with b.val &gt; a.val.</li><li>Append b.val or 0.</li></ol>

```swift
func nextLargerNodes(_ head: ListNode?) -> [Int] {
    var answer: [Int] = [], a = head
    while let node = a {
        var b = node.next
        while let n = b, n.val <= node.val { b = n.next }
        answer.append(b?.val ?? 0)
        a = node.next
    }
    return answer
}
```

<p class="dsa-note">Falling lists make it quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Values into an array, then a decreasing stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack needs to write answers by index, so copy the values first. Then it's exactly Next Greater Element.</p>

<ol><li>vals = all values.</li><li>While vals[top] &lt; x: answer[pop] = x.</li><li>Push j.</li></ol>

```swift
func nextLargerNodes(_ head: ListNode?) -> [Int] {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    var answer = [Int](repeating: 0, count: vals.count)
    var stack: [Int] = []  // indices waiting for a bigger value
    for (j, x) in vals.enumerated() {
        while let i = stack.last, vals[i] < x {
            answer[i] = x
            stack.removeLast()
        }
        stack.append(j)
    }
    return answer
}
```

<p class="dsa-note">The output is an array anyway, so the copy costs nothing extra in big-O.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>2 → 7 → 4 → 3 → 5</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j, x</th><th>Answered</th><th>Stack (values)</th></tr></thead><tbody><tr><td>0, 2</td><td></td><td>2</td></tr><tr><td>1, 7</td><td>2 → 7</td><td>7</td></tr><tr><td>2, 4</td><td></td><td>7 4</td></tr><tr><td>3, 3</td><td></td><td>7 4 3</td></tr><tr class="hit"><td>4, 5</td><td>3 → 5, 4 → 5</td><td>7 5 → [7, 0, 5, 5, 0] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Walk forward</td><td>O(n²)</td><td>O(1)</td><td>No copy</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Array + stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Next greater on a list → <b>copy to an array</b> (or store (index, value) on the stack) and run the template.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single node · increasing · equal values (not greater).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/next-greater-element-i/">#496 Next Greater Element I</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Copy values; while vals[top] &lt; x: answer[top] = x, pop; push j.</p></div></div>
