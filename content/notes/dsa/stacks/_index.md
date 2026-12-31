---
{
 "title": "Stacks",
 "layout": "dsa-chapter",
 "chapterNum": "13",
 "hue": "purple",
 "lead": "A stack answers \"what's the most recent thing still open?\" in O(1). That covers <b>matching</b> brackets, <b>cancelling</b> neighbours, <b>evaluating</b> expressions, and, with a <b>monotonic stack</b>, finding each element's next greater or smaller neighbour in one pass. In Swift, an Array is the stack: <code>append</code>, <code>popLast()</code> (nil when empty) and <code>last</code>.",
 "subtopics": [
  {
   "name": "Matching and nesting",
   "id": "matching-and-nesting",
   "count": 6
  },
  {
   "name": "Cancellation and simulation",
   "id": "cancellation-and-simulation",
   "count": 8
  },
  {
   "name": "Expression evaluation",
   "id": "expression-evaluation",
   "count": 3
  },
  {
   "name": "Stack design",
   "id": "stack-design",
   "count": 3
  },
  {
   "name": "Monotonic stack",
   "id": "monotonic-stack",
   "count": 20
  }
 ],
 "count": 40,
 "description": "A stack answers \"what's the most recent thing still open?\" in O(1). That covers matching brackets, cancelling neighbours, evaluating expressions, and, with",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Matching and nesting" id="matching-and-nesting" ids="valid-parentheses,maximum-nesting-depth-of-the-parentheses,minimum-add-to-make-parentheses-valid,minimum-remove-to-make-valid-parentheses,valid-parenthesis-string,longest-valid-parentheses" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>brackets that must close in order, nesting depth, or the fewest fixes to make a string valid.</p></div><div><span class="t-label">Core move</span><p>push openers, pop on closers; with one bracket type, a counter is enough. Unmatched items show up as failed pops or leftovers.</p></div></div>

```swift {title="Template"}
var stack: [Character] = []
for ch in s {
    if let open = pair[ch] {  // closer
        guard stack.popLast() == open
        else { return false }
    } else { stack.append(ch) }
}
return stack.isEmpty
```
{{< /pattern >}}

{{< pattern n="2" name="Cancellation and simulation" id="cancellation-and-simulation" ids="remove-all-adjacent-duplicates-in-string,baseball-game,removing-stars-from-a-string,asteroid-collision,simplify-path,validate-stack-sequences,exclusive-time-of-functions,decode-string" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>new items cancel, fight or undo the most recent ones: backspaces, collisions, folders, call logs, k[…] nesting.</p></div><div><span class="t-label">Core move</span><p>compare the incoming item with the top in a while loop; push whatever survives. At a nesting point, push the context and start fresh.</p></div></div>

```swift {title="Template"}
for x in items {
    var alive = true
    while alive, let top = stack.last,
          conflicts(top, x) {
        // pop top, or kill x
    }
    if alive { stack.append(x) }
}
```
{{< /pattern >}}

{{< pattern n="3" name="Expression evaluation" id="expression-evaluation" ids="evaluate-reverse-polish-notation,basic-calculator-ii,basic-calculator" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>evaluate an expression string: postfix tokens, + − * / precedence, or brackets with signs.</p></div><div><span class="t-label">Core move</span><p>an operand stack; apply the previous operator when a number ends; at "(" save the outer state.</p></div></div>

```swift {title="Template"}
for t in tokens {
    if let x = Int(t) { stack.append(x) }
    else {
        let b = stack.removeLast()
        let a = stack.removeLast()
        stack.append(apply(t, a, b))
    }
}
```
{{< /pattern >}}

{{< pattern n="4" name="Stack design" id="stack-design" ids="implement-queue-using-stacks,implement-stack-using-queues,min-stack" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>build a queue from stacks, a stack from queues, or a stack with an extra O(1) query.</p></div><div><span class="t-label">Core move</span><p>two containers that pour into each other lazily, or a second stack holding the aggregate per level.</p></div></div>

```swift {title="Template"}
// queue from two stacks
func pop() -> Int {
    if outbox.isEmpty {
        while let x = inbox.popLast() {
            outbox.append(x)
        }
    }
    return outbox.removeLast()
}
```
{{< /pattern >}}

{{< pattern n="5" name="Monotonic stack" id="monotonic-stack" ids="next-greater-element-i,final-prices-with-a-special-discount-in-a-shop,daily-temperatures,next-greater-element-ii,online-stock-span,buildings-with-an-ocean-view,car-fleet,remove-k-digits,remove-duplicate-letters,132-pattern,maximum-width-ramp,max-chunks-to-make-sorted,shortest-unsorted-continuous-subarray,next-greater-node-in-linked-list,sum-of-subarray-minimums,sum-of-subarray-ranges,largest-rectangle-in-histogram,maximal-rectangle,number-of-visible-people-in-a-queue,create-maximum-number" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>next / previous greater or smaller element, spans, "how far until…", or sums and areas where each element is the min or max.</p></div><div><span class="t-label">Core move</span><p>keep the stack sorted. A new element pops everything it beats; each pop is answered right there (and the new top is the other boundary).</p></div></div>

```swift {title="Template"}
var stack: [Int] = []  // indices
for (j, x) in a.enumerated() {
    while let i = stack.last, a[i] < x {
        stack.removeLast()
        nextGreater[i] = j  // answer i
    }
    stack.append(j)
}
```
{{< /pattern >}}
