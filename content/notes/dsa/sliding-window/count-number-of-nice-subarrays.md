---
{
 "title": "Count Number of Nice Subarrays",
 "lc": 1248,
 "difficulty": "Medium",
 "tags": [
  "Exactly k",
  "atMost(k) − atMost(k − 1)"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Counting subarrays",
 "weight": 20,
 "technique": "Exactly = atMost − atMost",
 "description": "A subarray is nice if it contains exactly k odd numbers. Count the nice subarrays.",
 "problem": [
  "A subarray is <b>nice</b> if it contains exactly <b>k odd numbers</b>. Count the nice subarrays.",
  "\"Exactly k\" is awkward for a window (adding an even number keeps it valid, removing one too). \"At most k\" is easy, and exactly k = at most k − at most k − 1."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; 1 ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ n."
 ],
 "example": "[1, 1, 2, 1, 1], k = 3 → 2\n[2, 4, 6], k = 1 → 0\n[2,2,2,1,2,2,1,2,2,2], k = 2 → 16",
 "exampleNote": "[1, 1, 2, 1] and [1, 2, 1, 1].",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Subarray Product Less Than K",
  "url": "/notes/dsa/sliding-window/subarray-product-less-than-k/"
 },
 "next": {
  "title": "Subarrays with K Different Integers",
  "url": "/notes/dsa/sliding-window/subarrays-with-k-different-integers/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count odds from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend and count odd numbers; count the windows with exactly k.</p>

<ol><li>odd += a[j] &amp; 1.</li><li>odd == k → count += 1; odd &gt; k → stop.</li></ol>

```swift
func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var odd = 0
        for j in i..<nums.count {
            odd += nums[j] & 1
            if odd > k { break }
            if odd == k { count += 1 }
        }
    }
    return count
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix odd counts + a frequency table" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> let odd = odd numbers seen so far. A subarray ending here has k odds when an earlier prefix had odd − k. Count those earlier prefixes.</p>

<ol><li>seen[0] = 1.</li><li>odd += x &amp; 1; count += seen[odd − k].</li><li>seen[odd] += 1.</li></ol>

```swift
func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    var seen = [Int](repeating: 0, count: nums.count + 1)
    seen[0] = 1  // the empty prefix
    var odd = 0, count = 0
    for x in nums {
        odd += x & 1
        if odd >= k { count += seen[odd - k] }
        seen[odd] += 1
    }
    return count
}
```

<p class="dsa-note">The same prefix + hash idea as Subarray Sum Equals K.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="atMost(k) − atMost(k − 1)" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count subarrays with <b>at most</b> k odds using a window (each r adds r − l + 1). Subtracting at most k − 1 leaves exactly k.</p>

<ol><li>atMost(k): window with an odd budget.</li><li>Shrink while over budget.</li><li>Return atMost(k) − atMost(k − 1).</li></ol>

```swift
func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    func atMost(_ k: Int) -> Int {
        var budget = k, l = 0, count = 0
        for r in nums.indices {
            budget -= nums[r] & 1
            while budget < 0 {
                budget += nums[l] & 1
                l += 1
            }
            count += r - l + 1
        }
        return count
    }
    return atMost(k) - atMost(k - 1)
}
```

<p class="dsa-note">Reusable for any "exactly k" with a monotone measure.</p><p class="dsa-why"><b>Swift detail:</b> <code>x &amp; 1</code> is 1 for odd numbers and avoids a branch. All values are positive here, so <code>x % 2</code> would work too.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[1, 1, 2, 1, 1]</code>, k = 3 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>odd</th><th>seen[odd − 3]</th><th>count</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>—</td><td>0</td></tr><tr><td>1</td><td>2</td><td>—</td><td>0</td></tr><tr><td>2</td><td>2</td><td>—</td><td>0</td></tr><tr><td>1</td><td>3</td><td>seen[0] = 1</td><td>1</td></tr><tr class="hit"><td>1</td><td>4</td><td>seen[1] = 1</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">seen counts prefixes by their odd count: {0: 1, 1: 1, 2: 2, 3: 1, 4: 1}.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix + table</td><td>O(n)</td><td>O(n)</td><td>Subarray-sum pattern</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>atMost difference</td><td>O(n)</td><td>O(1)</td><td>Window pattern</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count subarrays with <b>exactly k</b> of something → atMost(k) − atMost(k − 1), or prefix counts + table.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No odd numbers → 0 · k larger than the number of odds → 0 · runs of even numbers multiply the count.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · #930 Binary Subarrays With Sum · <a href="/notes/dsa/sliding-window/subarrays-with-k-different-integers/">#992 Subarrays with K Different Integers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>count = atMost(k) − atMost(k − 1), atMost via a window adding r − l + 1. Or prefix odd counts: count += seen[odd − k].</p></div></div>
