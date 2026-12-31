---
{
 "title": "Evaluate Reverse Polish Notation",
 "lc": 150,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Expression"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Expression evaluation",
 "weight": 15,
 "technique": "Operator pops two, pushes one",
 "description": "Evaluate an expression in reverse Polish notation (operators after their operands): +, −, *, / on integers, with division truncating toward zero.",
 "problem": [
  "Evaluate an expression in reverse Polish notation (operators after their operands): +, −, *, / on integers, with division truncating toward zero.",
  "Postfix needs no brackets: every operator applies to the two most recent results."
 ],
 "constraints": [
  "1 ≤ tokens ≤ 10⁴.",
  "Always valid; no division by zero; fits in 32 bits."
 ],
 "example": "[\"2\",\"1\",\"+\",\"3\",\"*\"]  → 9\n  ((2 + 1) * 3)\n[\"4\",\"13\",\"5\",\"/\",\"+\"] → 6",
 "exampleNote": "13 / 5 = 2 (truncated).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Decode String",
  "url": "/notes/dsa/stacks/decode-string/"
 },
 "next": {
  "title": "Basic Calculator II",
  "url": "/notes/dsa/stacks/basic-calculator-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion from the end" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the last token is the root of the expression. If it's an operator, evaluate its right operand (from the end), then its left.</p>

<ol><li>t = token at i; i −= 1.</li><li>Number → return it.</li><li>Else b = eval(), a = eval(), apply.</li></ol>

```swift
func evalRPN(_ tokens: [String]) -> Int {
    var i = tokens.count - 1
    func eval() -> Int {
        let t = tokens[i]; i -= 1
        if let x = Int(t) { return x }
        let b = eval(), a = eval()  // right operand first
        switch t {
        case "+": return a + b
        case "-": return a - b
        case "*": return a * b
        default: return a / b
        }
    }
    return eval()
}
```

<p class="dsa-note">Order matters: the right operand comes first when reading backwards.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Operand stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> push numbers. An operator pops b (top) then a, and pushes a op b.</p>

<ol><li>Int(t) succeeds → push.</li><li>Else b = pop, a = pop, push a op b.</li><li>The last value left is the answer.</li></ol>

```swift
func evalRPN(_ tokens: [String]) -> Int {
    var stack: [Int] = []
    for t in tokens {
        if let x = Int(t) { stack.append(x); continue }
        let b = stack.removeLast(), a = stack.removeLast()
        switch t {
        case "+": stack.append(a + b)
        case "-": stack.append(a - b)
        case "*": stack.append(a * b)
        default: stack.append(a / b)  // truncates toward 0
        }
    }
    return stack[0]
}
```

<p class="dsa-note"><code>Int("-3")</code> parses negatives; <code>Int("-")</code> is nil, so the minus operator is detected.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>["4","13","5","/","+"]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Token</th><th>Stack</th></tr></thead><tbody><tr><td>4</td><td>4</td></tr><tr><td>13</td><td>4 13</td></tr><tr><td>5</td><td>4 13 5</td></tr><tr><td>/</td><td>4 2</td></tr><tr class="hit"><td>+</td><td>6 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(n)</td><td>Tree view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Postfix expression → <b>operand stack</b>; pop b, then a.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single number · negative numbers · truncating negative division.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/basic-calculator/">#224 Basic Calculator</a> · <a href="/notes/dsa/stacks/basic-calculator-ii/">#227 Basic Calculator II</a> · #1597 Build Binary Expression Tree From Infix Expression</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Number push; operator: b = pop, a = pop, push a op b.</p></div></div>
