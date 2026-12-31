---
{
 "title": "Fibonacci Number",
 "lc": 509,
 "difficulty": "Easy",
 "tags": [
  "Recursion",
  "Memoisation",
  "Tabulation"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 1,
 "technique": "Overlapping subproblems: compute each F(i) once",
 "description": "F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2). Return F(n).",
 "problem": [
  "F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2). Return F(n).",
  "The plain recursion recomputes the same values exponentially often: F(5) asks for F(3) twice, F(2) three times. Remembering answers (memoisation), or building them bottom-up, does each value once. Since F(n) only needs the last two values, two variables are enough."
 ],
 "constraints": [
  "0 ≤ n ≤ 30."
 ],
 "example": "n = 2 → 1\nn = 4 → 3\nn = 10 → 55",
 "exampleNote": "0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Climbing Stairs",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/climbing-stairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Plain recursion" time="O(2ⁿ)" space="O(n) stack" >}}
<p><b>Idea.</b> write the definition directly.</p>

<ol><li>n &lt; 2 → n.</li><li>Else fib(n − 1) + fib(n − 2).</li></ol>

```swift
func fib(_ n: Int) -> Int {
    n < 2 ? n : fib(n - 1) + fib(n - 2)
}
```

<p class="dsa-note">The call tree has about φⁿ nodes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Top-down with a memo" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the same recursion, but store each answer the first time it's computed and return it on later calls.</p>

<ol><li>memo[i] = −1 means unknown.</li><li>f(i): base case, cached value, or compute and store.</li></ol>

```swift
func fib(_ n: Int) -> Int {
    var memo = [Int](repeating: -1, count: n + 1)  // -1 = unknown
    func f(_ i: Int) -> Int {
        if i < 2 { return i }
        if memo[i] >= 0 { return memo[i] }
        memo[i] = f(i - 1) + f(i - 2)
        return memo[i]
    }
    return f(n)
}
```

<p class="dsa-note">Every state is solved once, so the work is linear.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bottom-up with two variables" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> build from F(0), F(1) upward, keeping only the last two values.</p>

<ol><li>a = F(0), b = F(1).</li><li>Repeat: (a, b) = (b, a + b).</li><li>Return b.</li></ol>

```swift
func fib(_ n: Int) -> Int {
    guard n >= 2 else { return n }
    var a = 0, b = 1  // F(i − 2), F(i − 1)
    for _ in 2...n { (a, b) = (b, a + b) }
    return b
}
```

<p class="dsa-note">The usual final form of a linear recurrence.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a</th><th>b</th></tr></thead><tbody><tr><td>start</td><td>0</td><td>1</td></tr><tr><td>2</td><td>1</td><td>1</td></tr><tr><td>3</td><td>1</td><td>2</td></tr><tr><td>4</td><td>2</td><td>3</td></tr><tr class="hit"><td>5</td><td>3</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Recursion</td><td>O(2ⁿ)</td><td>O(n)</td><td>Shows the recurrence</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Memo</td><td>O(n)</td><td>O(n)</td><td>Top-down DP</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two variables</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A recurrence whose subcalls <b>repeat</b> → memoise, then tabulate, then keep only the window you need.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 0 → 0 · n = 1 → 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/climbing-stairs/">#70 Climbing Stairs</a> · #1137 N-th Tribonacci Number · <a href="/notes/dsa/dp-foundations-and-1-d-dp/min-cost-climbing-stairs/">#746 Min Cost Climbing Stairs</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>a, b = 0, 1; repeat (a, b) = (b, a + b).</p></div></div>
