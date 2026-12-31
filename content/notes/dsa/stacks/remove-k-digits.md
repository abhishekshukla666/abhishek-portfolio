---
{
 "title": "Remove K Digits",
 "lc": 402,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Greedy"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 28,
 "technique": "Pop a bigger digit when a smaller one comes",
 "description": "Remove exactly k digits from the number string to make the smallest possible number. Return it without leading zeros (\"0\" if empty).",
 "problem": [
  "Remove exactly k digits from the number string to make the smallest possible number. Return it without leading zeros (\"0\" if empty).",
  "A smaller digit earlier always wins. So whenever a digit is smaller than the one before it, delete the one before it."
 ],
 "constraints": [
  "1 ≤ k ≤ n ≤ 10⁵; no leading zeros except \"0\"."
 ],
 "example": "\"1432219\", k = 3 → \"1219\"\n\"10200\",   k = 1 → \"200\"\n\"10\",      k = 2 → \"0\"",
 "exampleNote": "\"0200\" loses its leading zero.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Car Fleet",
  "url": "/notes/dsa/stacks/car-fleet/"
 },
 "next": {
  "title": "Remove Duplicate Letters",
  "url": "/notes/dsa/stacks/remove-duplicate-letters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="k rounds: delete the first peak" time="O(n · k)" space="O(n)" >}}
<p><b>Idea.</b> each round, delete the first digit that's bigger than its right neighbour (or the last digit if they never fall).</p>

<ol><li>Find the first i with c[i] &gt; c[i + 1].</li><li>Remove it; repeat k times.</li><li>Strip leading zeros.</li></ol>

```swift
func removeKdigits(_ num: String, _ k: Int) -> String {
    var c = Array(num)
    for _ in 0..<k {
        var i = 0
        while i + 1 < c.count && c[i] <= c[i + 1] { i += 1 }
        c.remove(at: i)  // the first digit bigger than its next
    }
    let result = c.drop(while: { $0 == "0" })
    return result.isEmpty ? "0" : String(result)
}
```

<p class="dsa-note">Correct greedy, but each round rescans.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Increasing stack, one pass" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep the digits on a non-decreasing stack. A smaller digit pops bigger ones while deletions remain. Leftover deletions come off the end, where the digits are largest.</p>

<ol><li>While k &gt; 0 and top &gt; d: pop, k −= 1.</li><li>Push d.</li><li>Drop k more from the end.</li><li>Strip leading zeros.</li></ol>

```swift
func removeKdigits(_ num: String, _ k: Int) -> String {
    var stack: [Character] = [], k = k
    for d in num {
        while k > 0, let top = stack.last, top > d {
            stack.removeLast(); k -= 1
        }
        stack.append(d)
    }
    stack.removeLast(k)  // still deleting: the end is largest
    let result = stack.drop(while: { $0 == "0" })
    return result.isEmpty ? "0" : String(result)
}
```

<p class="dsa-note">Each digit is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"1432219"</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Digit</th><th>Popped</th><th>k left</th><th>Stack</th></tr></thead><tbody><tr><td>1</td><td></td><td>3</td><td>1</td></tr><tr><td>4</td><td></td><td>3</td><td>1 4</td></tr><tr><td>3</td><td>4</td><td>2</td><td>1 3</td></tr><tr><td>2</td><td>3</td><td>1</td><td>1 2</td></tr><tr><td>2</td><td></td><td>1</td><td>1 2 2</td></tr><tr class="hit"><td>1</td><td>2</td><td>0</td><td>1 2 1</td></tr><tr><td>9</td><td></td><td>0</td><td>1 2 1 9 → "1219" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>k rounds</td><td>O(n · k)</td><td>O(n)</td><td>Greedy, slow</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Smallest (or largest) result after deleting k items, keeping order → <b>monotonic stack with a deletion budget</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k == n → "0" · leading zeros · non-decreasing digits (delete from the end).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-duplicate-letters/">#316 Remove Duplicate Letters</a> · <a href="/notes/dsa/stacks/create-maximum-number/">#321 Create Maximum Number</a> · <a href="/notes/dsa/queues/find-the-most-competitive-subsequence/">#1673 Find the Most Competitive Subsequence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>While k &gt; 0 and top &gt; d: pop; push d; drop k from the end; strip zeros.</p></div></div>
