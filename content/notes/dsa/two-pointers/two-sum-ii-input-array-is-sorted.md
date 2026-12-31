---
{
 "title": "Two Sum II - Input Array Is Sorted",
 "lc": 167,
 "difficulty": "Medium",
 "tags": [
  "Opposite ends",
  "Sorted"
 ],
 "chapter": "Two Pointers",
 "chapterNum": "04",
 "chapterSlug": "two-pointers",
 "hue": "blue",
 "subtopic": "Converging (opposite ends)",
 "weight": 5,
 "technique": "Too small → left++, too big → right−−",
 "description": "numbers is sorted. Return the 1-based indices of the two numbers that add up to target, using only O(1) extra space.",
 "problem": [
  "<code>numbers</code> is sorted. Return the <b>1-based</b> indices of the two numbers that add up to <code>target</code>, using only O(1) extra space.",
  "Like balancing a scale with one weight from each end of a sorted shelf: too light, swap the left weight for a heavier one; too heavy, swap the right for a lighter one."
 ],
 "constraints": [
  "2 ≤ n ≤ 3 × 10⁴; exactly one answer.",
  "Return [index1, index2] with index1 &lt; index2."
 ],
 "example": "numbers = [2, 7, 11, 15], target = 9\n→ [1, 2]\n\nnumbers = [-1, 0], target = -1\n→ [1, 2]",
 "exampleNote": "2 + 7 = 9; indices are 1-based.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Squares of a Sorted Array",
  "url": "/notes/dsa/two-pointers/squares-of-a-sorted-array/"
 },
 "next": {
  "title": "Container With Most Water",
  "url": "/notes/dsa/two-pointers/container-with-most-water/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> check all i &lt; j.</p>

<ol><li>Two loops; sum equals target → return 1-based indices.</li></ol>

```swift
func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    for i in numbers.indices {
        for j in (i + 1)..<numbers.count
        where numbers[i] + numbers[j] == target {
            return [i + 1, j + 1]
        }
    }
    return []
}
```

<p class="dsa-note">Ignores the sorting.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Binary search for the complement" time="O(n log n)" space="O(1)" >}}
<p><b>Idea.</b> for each i, binary search the rest of the array for target − numbers[i].</p>

<ol><li>need = target − numbers[i].</li><li>Binary search in i + 1 … n − 1.</li></ol>

```swift
func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    for i in numbers.indices {
        let need = target - numbers[i]
        var lo = i + 1, hi = numbers.count - 1
        while lo <= hi {
            let mid = (lo + hi) / 2
            if numbers[mid] == need { return [i + 1, mid + 1] }
            if numbers[mid] < need { lo = mid + 1 }
            else { hi = mid - 1 }
        }
    }
    return []
}
```

<p class="dsa-note">Uses the sorting, but only half as well as it could.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two pointers from both ends" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> start with the smallest and largest. Too small → the left value can't work with anything (r is its biggest partner), so move l. Too big → move r.</p>

<ol><li>l = 0, r = n − 1.</li><li>Sum &lt; target → l += 1; &gt; target → r −= 1; equal → done.</li></ol>

```swift
func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    var l = 0, r = numbers.count - 1
    while l < r {
        let sum = numbers[l] + numbers[r]
        if sum == target { return [l + 1, r + 1] }
        if sum < target { l += 1 } else { r -= 1 }
    }
    return []
}
```

<p class="dsa-note">Each step discards a whole value.</p><p class="dsa-why"><b>Why nothing is skipped:</b> if numbers[l] + numbers[r] &lt; target, then numbers[l] + numbers[k] &lt; target for every k ≤ r. So l pairs with nothing left and can be dropped. The "too big" case is the mirror image.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">numbers = <code>[2, 7, 11, 15]</code>, target = 9 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>l</th><th>r</th><th>Sum</th><th>Action</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>2 + 15 = 17</td><td>too big → r −= 1</td></tr><tr><td>0</td><td>2</td><td>2 + 11 = 13</td><td>too big → r −= 1</td></tr><tr class="hit"><td>0</td><td>1</td><td>2 + 7 = 9</td><td>→ [1, 2] ✓</td></tr></tbody></table></div>

<p class="dsa-note">15 and 11 were each ruled out with a single comparison.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every pair</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Binary search</td><td>O(n log n)</td><td>O(1)</td><td>Halfway there</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two pointers</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>Sorted</b> array, pair with a target sum → two pointers from both ends.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>1-based output · negative values · duplicates like [3, 3] with target 6 · answer at the two ends.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/two-sum/">#1 Two Sum</a> · <a href="/notes/dsa/two-pointers/3sum/">#15 3Sum</a> · #16 3Sum Closest · #923 3Sum With Multiplicity</p></div><div class="tk hue-green"><span class="num">In one line</span><p>l = 0, r = n − 1; sum < target → l++, sum > target → r−−; equal → [l + 1, r + 1]. O(n), O(1).</p></div></div>
