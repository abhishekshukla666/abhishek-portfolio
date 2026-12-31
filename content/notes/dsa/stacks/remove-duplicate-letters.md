---
{
 "title": "Remove Duplicate Letters",
 "lc": 316,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Greedy",
  "Last index"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 29,
 "technique": "Pop a bigger letter if it appears later",
 "description": "Remove duplicate letters so each appears exactly once, and return the lexicographically smallest such result (a subsequence of s).",
 "problem": [
  "Remove duplicate letters so each appears exactly once, and return the lexicographically smallest such result (a subsequence of s).",
  "Like Remove K Digits, but you may only drop a letter from the stack if another copy of it is still coming."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; lowercase letters.",
  "Same as #1081 Smallest Subsequence of Distinct Characters."
 ],
 "example": "\"bcabc\"    → \"abc\"\n\"cbacdcbc\" → \"acdb\"",
 "exampleNote": "In \"cbacdcbc\", the last d is the only d, so it stays before the final b.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1) (26 letters)"
 },
 "prev": {
  "title": "Remove K Digits",
  "url": "/notes/dsa/stacks/remove-k-digits/"
 },
 "next": {
  "title": "132 Pattern",
  "url": "/notes/dsa/stacks/132-pattern/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Pick the first letter, recurse" time="O(26 · n)" space="O(n)" >}}
<p><b>Idea.</b> the first letter of the answer is the smallest letter whose position still leaves every other letter after it. Take it, remove its other copies, and repeat on the rest.</p>

<ol><li>Scan, tracking the smallest letter; stop when some letter's last copy is passed.</li><li>first = that letter; rest = later chars without it.</li><li>first + recurse(rest).</li></ol>

```swift
func removeDuplicateLetters(_ s: String) -> String {
    let c = Array(s)
    guard !c.isEmpty else { return "" }
    var count: [Character: Int] = [:]
    for ch in c { count[ch, default: 0] += 1 }
    var pos = 0  // smallest letter before any last copy
    for (i, ch) in c.enumerated() {
        if ch < c[pos] { pos = i }
        count[ch]! -= 1
        if count[ch] == 0 { break }  // can't go further
    }
    let first = c[pos]
    let rest = c[(pos + 1)...].filter { $0 != first }
    return String(first) + removeDuplicateLetters(String(rest))
}
```

<p class="dsa-note">At most 26 rounds, each O(n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack + last index + inStack" time="O(n)" space="O(1) (26 letters)" >}}
<p><b>Idea.</b> build the answer on a stack. Skip letters already in it. Before pushing ch, pop letters that are bigger than ch <i>and</i> appear again later, since they can be placed after ch.</p>

<ol><li>last[ch] = final index of ch.</li><li>ch in stack → skip.</li><li>While top &gt; ch and last[top] &gt; i: pop.</li><li>Push ch.</li></ol>

```swift
func removeDuplicateLetters(_ s: String) -> String {
    let c = Array(s)
    var last: [Character: Int] = [:]
    for (i, ch) in c.enumerated() { last[ch] = i }
    var stack: [Character] = [], inStack = Set<Character>()
    for (i, ch) in c.enumerated() where !inStack.contains(ch) {
        while let top = stack.last, top > ch, last[top]! > i {
            inStack.remove(stack.removeLast())  // comes again
        }
        stack.append(ch)
        inStack.insert(ch)
    }
    return String(stack)
}
```

<p class="dsa-note">The "appears later" check is what makes popping safe.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"bcabc"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i, ch</th><th>Popped</th><th>Stack</th></tr></thead><tbody><tr><td>0, b</td><td></td><td>b</td></tr><tr><td>1, c</td><td></td><td>b c</td></tr><tr><td>2, a</td><td>c (again at 4), b (again at 3)</td><td>a</td></tr><tr><td>3, b</td><td></td><td>a b</td></tr><tr class="hit"><td>4, c</td><td></td><td>a b c ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Pick + recurse</td><td>O(26 · n)</td><td>O(n)</td><td>Clear greedy</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack + last index</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Smallest subsequence with each item once → <b>monotonic stack</b> that pops only items that <b>appear again later</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All distinct · all the same letter · already sorted.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-k-digits/">#402 Remove K Digits</a> · #1081 Smallest Subsequence of Distinct Characters · <a href="/notes/dsa/stacks/create-maximum-number/">#321 Create Maximum Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Skip if in stack; pop while top &gt; ch and last[top] &gt; i; push.</p></div></div>
