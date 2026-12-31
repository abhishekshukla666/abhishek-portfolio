---
{
 "title": "Reverse String",
 "lc": 344,
 "difficulty": "Easy",
 "tags": [
  "Two pointers",
  "In place"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 1,
 "technique": "Swap from both ends",
 "description": "Reverse an array of characters in place with O(1) extra memory.",
 "problem": [
  "Reverse an array of characters <b>in place</b> with O(1) extra memory.",
  "Like two people swapping cards from opposite ends of a row and walking towards each other until they meet."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; printable ASCII.",
  "Input is <code>inout [Character]</code>."
 ],
 "example": "Input:  [\"h\",\"e\",\"l\",\"l\",\"o\"]\nOutput: [\"o\",\"l\",\"l\",\"e\",\"h\"]",
 "exampleNote": "The middle 'l' stays put.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": null,
 "next": {
  "title": "Valid Palindrome",
  "url": "/notes/dsa/two-pointers/valid-palindrome/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Copy" hue="blue" title="Build a reversed copy" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> make a reversed array and assign it back.</p>

<ol><li><code>s = Array(s.reversed())</code>.</li></ol>

```swift
func reverseString(_ s: inout [Character]) {
    s = Array(s.reversed())  // builds a second array
}
```

<p class="dsa-note">Breaks the O(1) memory rule.</p>
{{< /approach >}}

{{< approach n="2" kind="Recursion" hue="blue" title="Swap the ends, recurse inward" time="O(n)" space="O(n) stack" >}}
<p><b>Idea.</b> swap the outermost pair, then reverse the inside the same way.</p>

<ol><li><code>l &gt;= r</code> → stop.</li><li>Swap, recurse on <code>l + 1, r - 1</code>.</li></ol>

```swift
func reverseString(_ s: inout [Character]) {
    func helper(_ l: Int, _ r: Int) {
        guard l < r else { return }
        s.swapAt(l, r)
        helper(l + 1, r - 1)
    }
    helper(0, s.count - 1)
}
```

<p class="dsa-note">n/2 stack frames: 50,000 for the largest input.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the same swaps in a loop: l from the left, r from the right, until they meet.</p>

<ol><li><code>swapAt(l, r)</code>.</li><li>l += 1, r −= 1 while <code>l &lt; r</code>.</li></ol>

```swift
func reverseString(_ s: inout [Character]) {
    var l = 0, r = s.count - 1
    while l < r {
        s.swapAt(l, r)
        l += 1
        r -= 1
    }
}
```

<p class="dsa-note">Exactly what <code>s.reverse()</code> does.</p><p class="dsa-why"><b>Swift detail:</b> a nested function may capture an <code>inout</code> parameter as long as it doesn't escape, which is why version 2 compiles. In real code, <code>s.reverse()</code> is the answer; write the loop to show you know what it does.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>[h, e, l, l, o]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>Swap</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td>4</td><td>h ↔ o</td><td>[o, e, l, l, h]</td></tr><tr><td>1</td><td>3</td><td>e ↔ l</td><td>[o, l, l, e, h]</td></tr><tr class="hit"><td>2</td><td>2</td><td>l == r → stop</td><td>[o, l, l, e, h] ✓</td></tr></tbody></table></div>

<p class="dsa-note">n / 2 swaps, rounded down.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Reversed copy</td><td>O(n)</td><td>O(n)</td><td>Not allowed here</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Recursion</td><td>O(n)</td><td>O(n) stack</td><td>Shows the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reverse or mirror in place → <b>two pointers from both ends</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One character · even vs odd length (the loop condition <code>l &lt; r</code> handles both) · empty input.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#541 Reverse String II · #345 Reverse Vowels of a String · <a href="/notes/dsa/arrays-and-strings-basics/reverse-words-in-a-string/">#151 Reverse Words in a String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>l = 0, r = n − 1; swap and move inward while l < r. O(n), O(1).</p></div></div>
