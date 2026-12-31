---
{
 "title": "Next Greater Element I",
 "lc": 496,
 "difficulty": "Easy",
 "tags": [
  "Monotonic stack",
  "Hash map"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 21,
 "technique": "Pop smaller values when a bigger one arrives",
 "description": "nums1 is a subset of nums2 (all distinct). For each x in nums1, find the first value to the right of x in nums2 that is greater, or −1.",
 "problem": [
  "nums1 is a subset of nums2 (all distinct). For each x in nums1, find the first value to the right of x <i>in nums2</i> that is greater, or −1.",
  "Walk nums2 once. Values still waiting for something bigger sit on a stack; a bigger value answers all the smaller ones on top."
 ],
 "constraints": [
  "1 ≤ nums1 ≤ nums2 ≤ 1000; values distinct.",
  "Follow-up: O(nums1 + nums2)."
 ],
 "example": "nums1 = [4, 1, 2]\nnums2 = [1, 3, 4, 2]\n→ [-1, 3, -1]",
 "exampleNote": "4 and 2 have nothing bigger to their right in nums2.",
 "approachCount": 2,
 "best": {
  "time": "O(n₁ + n₂)",
  "space": "O(n₂)"
 },
 "prev": {
  "title": "Min Stack",
  "url": "/notes/dsa/stacks/min-stack/"
 },
 "next": {
  "title": "Final Prices With a Special Discount in a Shop",
  "url": "/notes/dsa/stacks/final-prices-with-a-special-discount-in-a-shop/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Find x in nums2, scan right" time="O(n₁ · n₂)" space="O(1) extra" >}}
<p><b>Idea.</b> for each query, locate it in nums2 and look right for the first bigger value.</p>

<ol><li>j = firstIndex(of: x).</li><li>First value &gt; x after j, else −1.</li></ol>

```swift
func nextGreaterElement(_ nums1: [Int],
                        _ nums2: [Int]) -> [Int] {
    nums1.map { x in
        let j = nums2.firstIndex(of: x)!
        return nums2[(j + 1)...].first { $0 > x } ?? -1
    }
}
```

<p class="dsa-note">Fine at 1000 × 1000; fails the follow-up.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Decreasing stack over nums2 + dictionary" time="O(n₁ + n₂)" space="O(n₂)" >}}
<p><b>Idea.</b> the stack holds values with no greater element yet, so it's decreasing. A new value pops every smaller one and is their answer.</p>

<ol><li>For x in nums2: while top &lt; x: next[pop] = x.</li><li>Push x.</li><li>Answer each query from the dictionary (−1 if missing).</li></ol>

```swift
func nextGreaterElement(_ nums1: [Int],
                        _ nums2: [Int]) -> [Int] {
    var next: [Int: Int] = [:]
    var stack: [Int] = []  // values still waiting, decreasing
    for x in nums2 {
        while let top = stack.last, top < x {
            next[stack.removeLast()] = x
        }
        stack.append(x)
    }
    return nums1.map { next[$0] ?? -1 }
}
```

<p class="dsa-note">Each value is pushed and popped once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums2 = <code>[1, 3, 4, 2]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Popped → answer</th><th>Stack</th></tr></thead><tbody><tr><td>1</td><td></td><td>1</td></tr><tr><td>3</td><td>1 → 3</td><td>3</td></tr><tr><td>4</td><td>3 → 4</td><td>4</td></tr><tr class="hit"><td>2</td><td></td><td>4 2 → 4, 2 get −1 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan right</td><td>O(n₁ · n₂)</td><td>O(1)</td><td>Small inputs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack + map</td><td>O(n₁ + n₂)</td><td>O(n₂)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Next greater to the right" → <b>decreasing stack</b>; a bigger arrival answers everything it pops.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Strictly increasing (all answered) · strictly decreasing (all −1) · single value.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/next-greater-element-ii/">#503 Next Greater Element II</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a> · #556 Next Greater Element III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>While top &lt; x: answer[pop] = x; push x. Unanswered → −1.</p></div></div>
