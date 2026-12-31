---
{
 "title": "Basic Calculator II",
 "lc": 227,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Precedence",
  "Parsing"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Expression evaluation",
 "weight": 16,
 "technique": "Apply the previous operator to each number",
 "description": "Evaluate a string with non-negative integers, +, −, *, / and spaces (no brackets). Division truncates toward zero. Don't use eval.",
 "problem": [
  "Evaluate a string with non-negative integers, +, −, *, / and spaces (no brackets). Division truncates toward zero. Don't use eval.",
  "* and / bind tighter, so they act on the last term immediately; + and − start a new term to be added at the end."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁵.",
  "Valid expression; results fit in 32 bits."
 ],
 "example": "\"3+2*2\"     → 7\n\" 3/2 \"     → 1\n\" 3+5 / 2 \"  → 5",
 "exampleNote": "5 / 2 = 2 happens before the addition.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Evaluate Reverse Polish Notation",
  "url": "/notes/dsa/stacks/evaluate-reverse-polish-notation/"
 },
 "next": {
  "title": "Basic Calculator",
  "url": "/notes/dsa/stacks/basic-calculator/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack of terms" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> read a number, then apply the operator that came <i>before</i> it: + pushes it, − pushes its negative, * and / combine it with the top. Finally sum the stack.</p>

<ol><li>Build num from digits.</li><li>At an operator or the last char: apply op to num.</li><li>op = this char; num = 0.</li><li>Sum the stack.</li></ol>

```swift
func calculate(_ s: String) -> Int {
    let chars = Array(s)
    var stack: [Int] = [], num = 0, op: Character = "+"
    for (i, ch) in chars.enumerated() {
        if let d = ch.wholeNumberValue { num = num * 10 + d }
        if (!ch.isNumber && ch != " ") || i == chars.count - 1 {
            switch op {  // the operator before num
            case "+": stack.append(num)
            case "-": stack.append(-num)
            case "*": stack.append(stack.removeLast() * num)
            default: stack.append(stack.removeLast() / num)
            }
            op = ch; num = 0
        }
    }
    return stack.reduce(0, +)
}
```

<p class="dsa-note">Spaces are skipped because they're neither digits nor operators.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Only the last term" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> * and / only ever touch the top of the stack, and everything below is just summed. So keep result (the sum below) and last (the top).</p>

<ol><li>+ / − → result += last; last = ±num.</li><li>* → last *= num; / → last /= num.</li><li>Return result + last.</li></ol>

```swift
func calculate(_ s: String) -> Int {
    let chars = Array(s)
    var result = 0, last = 0, num = 0, op: Character = "+"
    for (i, ch) in chars.enumerated() {
        if let d = ch.wholeNumberValue { num = num * 10 + d }
        if (!ch.isNumber && ch != " ") || i == chars.count - 1 {
            switch op {
            case "+": result += last; last = num
            case "-": result += last; last = -num
            case "*": last *= num
            default: last /= num  // truncates toward 0
            }
            op = ch; num = 0
        }
    }
    return result + last
}
```

<p class="dsa-note">Same logic, with the stack shrunk to two numbers.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"3+2*2"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>num</th><th>op applied</th><th>result</th><th>last</th></tr></thead><tbody><tr><td>3</td><td>+</td><td>0</td><td>3</td></tr><tr><td>2</td><td>+</td><td>3</td><td>2</td></tr><tr class="hit"><td>2 (end)</td><td>*</td><td>3</td><td>4 → 3 + 4 = 7 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Term stack</td><td>O(n)</td><td>O(n)</td><td>Easy to extend</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>result + last</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>+ − * / without brackets → <b>apply the previous operator</b>; * and / modify the last term.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Spaces everywhere · single number · −7 / 2 style truncation (via −num).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/basic-calculator/">#224 Basic Calculator</a> · #772 Basic Calculator III · <a href="/notes/dsa/stacks/evaluate-reverse-polish-notation/">#150 Evaluate Reverse Polish Notation</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>On each operator: apply the previous op to num (+ push, − push −num, * / on top); sum.</p></div></div>
