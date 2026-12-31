---
{
 "title": "Basic Calculator",
 "lc": 224,
 "difficulty": "Hard",
 "tags": [
  "Stack",
  "Brackets",
  "Signs"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Expression evaluation",
 "weight": 17,
 "technique": "Push (result, sign) at \"(\"",
 "description": "Evaluate a string with integers, +, −, brackets and spaces. \"−\" can also be unary, as in \"−(2 + 3)\". Don't use eval.",
 "problem": [
  "Evaluate a string with integers, +, −, brackets and spaces. \"−\" can also be unary, as in \"−(2 + 3)\". Don't use eval.",
  "There's no * or /, so the only difficulty is brackets: a bracket is a sub-result multiplied by the sign in front of it."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 · 10⁵.",
  "Valid expression; no \"+\" as a unary sign."
 ],
 "example": "\"1 + 1\"               → 2\n\" 2-1 + 2 \"           → 3\n\"(1+(4+5+2)-3)+(6+8)\" → 23\n\"-(2+3)\"              → -5",
 "exampleNote": "A leading \"−\" is just 0 − (…).",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(depth)"
 },
 "prev": {
  "title": "Basic Calculator II",
  "url": "/notes/dsa/stacks/basic-calculator-ii/"
 },
 "next": {
  "title": "Implement Queue using Stacks",
  "url": "/notes/dsa/stacks/implement-queue-using-stacks/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursion for each bracket" time="O(n)" space="O(depth)" >}}
<p><b>Idea.</b> expr() evaluates until ")" or the end. At "(" it calls itself; the returned value is treated like a number.</p>

<ol><li>Digits build num.</li><li>+ / − → result += sign · num; set sign.</li><li>"(" → num = expr().</li><li>")" → stop; return result + sign · num.</li></ol>

```swift
func calculate(_ s: String) -> Int {
    let c = Array(s)
    var i = 0
    func expr() -> Int {  // until ")" or the end
        var result = 0, num = 0, sign = 1
        while i < c.count {
            let ch = c[i]; i += 1
            if let d = ch.wholeNumberValue { num = num * 10 + d }
            else if ch == "+" || ch == "-" {
                result += sign * num; num = 0
                sign = ch == "+" ? 1 : -1
            }
            else if ch == "(" { num = expr() }  // acts as a number
            else if ch == ")" { break }
        }
        return result + sign * num
    }
    return expr()
}
```

<p class="dsa-note">Reads like the grammar.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of (result, sign) per bracket" time="O(n)" space="O(depth)" >}}
<p><b>Idea.</b> keep a running result and the sign of the next number. At "(", save (result, sign) and start a fresh result. At ")", finish the inner result and fold it back: saved + savedSign · inner.</p>

<ol><li>+ / − → result += sign · num; sign = ±1.</li><li>"(" → push (result, sign); reset.</li><li>")" → result = before + groupSign · (result + sign · num).</li></ol>

```swift
func calculate(_ s: String) -> Int {
    var result = 0, num = 0, sign = 1
    var stack: [(Int, Int)] = []  // (result before "(", sign)
    for ch in s {
        if let d = ch.wholeNumberValue {
            num = num * 10 + d; continue
        }
        switch ch {
        case "+", "-":
            result += sign * num; num = 0
            sign = ch == "+" ? 1 : -1
        case "(":
            stack.append((result, sign))
            result = 0; sign = 1
        case ")":
            result += sign * num; num = 0
            let (before, groupSign) = stack.removeLast()
            result = before + groupSign * result
        default: break  // space
        }
    }
    return result + sign * num
}
```

<p class="dsa-note">Unary minus needs no special case: it's 0 − the next thing.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"1-(4+5)"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>result</th><th>sign</th><th>Stack</th></tr></thead><tbody><tr><td>1 −</td><td>1</td><td>−1</td><td></td></tr><tr><td>(</td><td>0</td><td>+1</td><td>(1, −1)</td></tr><tr><td>4 +</td><td>4</td><td>+1</td><td>(1, −1)</td></tr><tr class="hit"><td>5 )</td><td>4 + 5 = 9 → 1 + (−1)(9) = −8</td><td>+1</td><td>✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(n)</td><td>O(depth)</td><td>Grammar-shaped</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>(result, sign) stack</td><td>O(n)</td><td>O(depth)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Brackets with + and − only → push <b>(result so far, sign before the bracket)</b>; fold back at ")".</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Unary minus · nested "−(−(…))" · spaces · multi-digit numbers.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/basic-calculator-ii/">#227 Basic Calculator II</a> · #772 Basic Calculator III · <a href="/notes/dsa/stacks/decode-string/">#394 Decode String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>"(" push (result, sign), reset; ")" result = before + sign · (result + sign · num).</p></div></div>
