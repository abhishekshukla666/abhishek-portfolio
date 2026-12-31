---
{
 "title": "Baseball Game",
 "lc": 682,
 "difficulty": "Easy",
 "tags": [
  "Stack",
  "Simulation"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 8,
 "technique": "Scores live on a stack",
 "description": "Process operations: an integer records that score; \"+\" records the sum of the last two scores; \"D\" doubles the last; \"C\" removes the last. Return the total",
 "problem": [
  "Process operations: an integer records that score; \"+\" records the sum of the last two scores; \"D\" doubles the last; \"C\" removes the last. Return the total of all remaining scores.",
  "Every operation only touches the most recent scores, so a stack fits."
 ],
 "constraints": [
  "1 ≤ operations ≤ 1000.",
  "Every operation is valid when it happens."
 ],
 "example": "[\"5\",\"2\",\"C\",\"D\",\"+\"]\n  scores 5 → 5 2 → 5 → 5 10\n       → 5 10 15\n→ 30",
 "exampleNote": "\"C\" removes 2, so \"D\" doubles 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Remove All Adjacent Duplicates In String",
  "url": "/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/"
 },
 "next": {
  "title": "Removing Stars From a String",
  "url": "/notes/dsa/stacks/removing-stars-from-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack, sum at the end" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> apply each operation to the stack; add it up at the end.</p>

<ol><li>Number → push; "+" → push top two's sum; "D" → push 2 · top; "C" → pop.</li><li>Return the sum.</li></ol>

```swift
func calPoints(_ operations: [String]) -> Int {
    var stack: [Int] = []
    for op in operations {
        switch op {
        case "+": stack.append(stack[stack.count - 1]
                               + stack[stack.count - 2])
        case "D": stack.append(2 * stack.last!)
        case "C": stack.removeLast()
        default: stack.append(Int(op)!)
        }
    }
    return stack.reduce(0, +)
}
```

<p class="dsa-note">Straight simulation.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack + running total" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep the total up to date: add each new score, subtract a removed one.</p>

<ol><li>"C" → total −= popped.</li><li>Otherwise push, then total += top.</li></ol>

```swift
func calPoints(_ operations: [String]) -> Int {
    var stack: [Int] = [], total = 0
    for op in operations {
        switch op {
        case "C": total -= stack.removeLast(); continue
        case "+": stack.append(stack[stack.count - 1]
                               + stack[stack.count - 2])
        case "D": stack.append(2 * stack.last!)
        default: stack.append(Int(op)!)
        }
        total += stack.last!
    }
    return total
}
```

<p class="dsa-note">The total is available after every operation, not just at the end.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Op</th><th>Stack</th><th>total</th></tr></thead><tbody><tr><td>5</td><td>5</td><td>5</td></tr><tr><td>2</td><td>5 2</td><td>7</td></tr><tr><td>C</td><td>5</td><td>5</td></tr><tr><td>D</td><td>5 10</td><td>15</td></tr><tr class="hit"><td>+</td><td>5 10 15</td><td>30 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sum at end</td><td>O(n)</td><td>O(n)</td><td>Simplest</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running total</td><td>O(n)</td><td>O(n)</td><td>Total at any time</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Operations on the most recent items, with undo → <b>stack</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative scores · "C" down to empty · "+" right after "C".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/min-stack/">#155 Min Stack</a> · <a href="/notes/dsa/stacks/evaluate-reverse-polish-notation/">#150 Evaluate Reverse Polish Notation</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Push scores; "+" sum of top two; "D" double top; "C" pop; sum.</p></div></div>
