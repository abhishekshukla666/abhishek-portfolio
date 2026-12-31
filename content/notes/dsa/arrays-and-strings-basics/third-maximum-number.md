---
{
 "title": "Third Maximum Number",
 "lc": 414,
 "difficulty": "Easy",
 "tags": [
  "Top three",
  "Optionals"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 5,
 "technique": "Three distinct maxima",
 "description": "Return the third largest distinct value. If there are fewer than three distinct values, return the largest.",
 "problem": [
  "Return the <b>third largest distinct</b> value. If there are fewer than three distinct values, return the <b>largest</b>.",
  "Like a podium: duplicates share a step, so two people with the same score don't take two places."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; values span the full 32-bit range.",
  "Follow-up: O(n) time."
 ],
 "example": "Input:  [3, 2, 1]\nOutput: 1\n\nInput:  [2, 2, 3, 1]\nOutput: 1\n\nInput:  [1, 2]\nOutput: 2",
 "exampleNote": "In the second case the two 2s count once, so 1 is third.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find the Index of the First Occurrence in a String",
  "url": "/notes/dsa/arrays-and-strings-basics/find-the-index-of-the-first-occurrence-in-a-string/"
 },
 "next": {
  "title": "Missing Ranges",
  "url": "/notes/dsa/arrays-and-strings-basics/missing-ranges/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Distinct, then sort" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> remove duplicates with a Set, sort descending, take index 2 or fall back to index 0.</p>

<ol><li><code>Set(nums)</code>, sorted descending.</li><li>3 or more values → <code>d[2]</code>, else <code>d[0]</code>.</li></ol>

```swift
func thirdMax(_ nums: [Int]) -> Int {
    let d = Set(nums).sorted(by: >)
    return d.count >= 3 ? d[2] : d[0]
}
```

<p class="dsa-note">Sorts everything to read three values.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="A Set of at most three" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep a Set of the three largest distinct values. When it grows to four, drop the smallest.</p>

<ol><li>Insert x.</li><li>Size 4 → remove the min.</li><li>Size 3 → min; else max.</li></ol>

```swift
func thirdMax(_ nums: [Int]) -> Int {
    var top = Set<Int>()
    for x in nums {
        top.insert(x)
        if top.count > 3 { top.remove(top.min()!) }
    }
    return top.count == 3 ? top.min()! : top.max()!
}
```

<p class="dsa-note">The Set never holds more than 4 values, so each step is O(1).</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Three optionals" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> track <code>first &gt; second &gt; third</code>. Skip duplicates; a new value shifts the lower ones down.</p>

<ol><li>Equal to any of the three → skip.</li><li>Bigger than first → shift all down.</li><li>Else bigger than second, or third → shift from there.</li></ol>

```swift
func thirdMax(_ nums: [Int]) -> Int {
    var first: Int?, second: Int?, third: Int?
    for x in nums {
        if x == first || x == second || x == third { continue }
        if first == nil || x > first! {
            (first, second, third) = (x, first, second)
        } else if second == nil || x > second! {
            (second, third) = (x, second)
        } else if third == nil || x > third! {
            third = x
        }
    }
    return third ?? first!
}
```

<p class="dsa-note"><code>nil</code> means "not found yet".</p><p class="dsa-why"><b>Why optionals, not <code>Int.min</code>?</b> <code>Int.min</code> as "empty" breaks when the input really contains it (in Swift, <code>Int.min</code> is 64-bit, but a sentinel is still a bug waiting to happen). Optionals make "not found yet" explicit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[2, 2, 3, 1]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Branch</th><th>first</th><th>second</th><th>third</th></tr></thead><tbody><tr><td>2</td><td class=mono>new first</td><td class=mono>2</td><td class=mono>nil</td><td class=mono>nil</td></tr><tr><td>2</td><td class=mono>duplicate → skip</td><td class=mono>2</td><td class=mono>nil</td><td class=mono>nil</td></tr><tr><td>3</td><td class=mono>new first (2 shifts down)</td><td class=mono>3</td><td class=mono>2</td><td class=mono>nil</td></tr><tr class="hit"><td>1</td><td class=mono>new third</td><td class=mono>3</td><td class=mono>2</td><td class=mono>1 → return 1 ✓</td></tr></tbody></table></div>

<p class="dsa-note">The duplicate 2 is skipped, so it can't take two places.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Distinct + sort</td><td>O(n log n)</td><td>O(n)</td><td>Quick to write</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Set of three</td><td>O(n)</td><td>O(1)</td><td>Easy and linear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three optionals</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"kth largest for a small fixed k" → keep <b>k variables</b> (or a tiny Set or heap); larger k → a heap of size k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Duplicates count once · fewer than 3 distinct → the maximum · Int.min in the input · negative values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/divide-and-conquer/kth-largest-element-in-an-array/">#215 Kth Largest Element</a> · #628 Maximum Product of Three Numbers · #1796 Second Largest Digit in a String</p></div><div class="tk hue-green"><span class="num">In one line</span><p>first, second, third as optionals. Skip duplicates; shift down on a bigger value. Return third ?? first. O(n), O(1).</p></div></div>
