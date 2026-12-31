---
{
 "title": "Subarray Sums Divisible by K",
 "lc": 974,
 "difficulty": "Medium",
 "tags": [
  "Prefix remainder",
  "Counting"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Prefix sum + hash map",
 "weight": 7,
 "technique": "Equal remainders pair up",
 "description": "Count the non-empty subarrays whose sum is divisible by k. Values can be negative.",
 "problem": [
  "Count the non-empty subarrays whose sum is divisible by <b>k</b>. Values can be negative.",
  "Two running totals with the same remainder mod k differ by a multiple of k, so the stretch between them is divisible by k. Count pairs of equal remainders."
 ],
 "constraints": [
  "1 ≤ n ≤ 3 × 10⁴; −10⁴ ≤ nums[i] ≤ 10⁴; 2 ≤ k ≤ 10⁴."
 ],
 "example": "[4, 5, 0, -2, -3, 1], k = 5 → 7\n[5], k = 9                  → 0",
 "exampleNote": "E.g. [5], [5, 0], [0], [−2, −3], [4, 5, 0, −2, −3, 1].",
 "approachCount": 3,
 "best": {
  "time": "O(n + k)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Contiguous Array",
  "url": "/notes/dsa/prefix-sum/contiguous-array/"
 },
 "next": {
  "title": "Continuous Subarray Sum",
  "url": "/notes/dsa/prefix-sum/continuous-subarray-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Running sum from each start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend and test sum % k == 0.</p>

<ol><li>sum += nums[j]; sum % k == 0 → count.</li></ol>

```swift
func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum % k == 0 { count += 1 }
        }
    }
    return count
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count map of prefix remainders" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> for each prefix, normalise its remainder into 0…k − 1 and add how many earlier prefixes had the same remainder.</p>

<ol><li>seen = [0: 1].</li><li>r = ((sum % k) + k) % k.</li><li>count += seen[r]; seen[r] += 1.</li></ol>

```swift
func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var seen: [Int: Int] = [0: 1]
    var sum = 0, count = 0
    for x in nums {
        sum += x
        let r = ((sum % k) + k) % k  // Swift's % can be negative
        count += seen[r, default: 0]
        seen[r, default: 0] += 1
    }
    return count
}
```

<p class="dsa-note">Normalising fixes negative remainders.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Array of k counters, running remainder" time="O(n + k)" space="O(k)" >}}
<p><b>Idea.</b> remainders are 0…k − 1, so a plain array replaces the dictionary; carry the remainder itself instead of the full sum.</p>

<ol><li>seen[0] = 1.</li><li>rem = ((rem + x) % k + k) % k.</li><li>count += seen[rem]; seen[rem] += 1.</li></ol>

```swift
func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var seen = [Int](repeating: 0, count: k)
    seen[0] = 1
    var rem = 0, count = 0
    for x in nums {
        rem = ((rem + x) % k + k) % k
        count += seen[rem]
        seen[rem] += 1
    }
    return count
}
```

<p class="dsa-note">No hashing, and the running value stays small.</p><p class="dsa-why"><b>Swift trap:</b> <code>%</code> keeps the sign of the left side, so −2 % 5 is −2, not 3. Without normalising, −2 and 3 would land in different buckets though they're the same remainder.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[4, 5, 0, -2, -3, 1]</code>, k = 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>rem</th><th>seen[rem] before</th><th>count</th></tr></thead><tbody><tr><td>4</td><td>4</td><td>0</td><td>0</td></tr><tr><td>5</td><td>4</td><td>1</td><td>1</td></tr><tr><td>0</td><td>4</td><td>2</td><td>3</td></tr><tr><td>−2</td><td>2</td><td>0</td><td>3</td></tr><tr><td>−3</td><td>4</td><td>3</td><td>6</td></tr><tr class="hit"><td>1</td><td>0</td><td>1 (the seed)</td><td>7 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Remainder 4 appears four times: 4 · 3 / 2 = 6 pairs, plus one from remainder 0.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Each start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Map of remainders</td><td>O(n)</td><td>O(k)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Array of remainders</td><td>O(n + k)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Subarray sum <b>divisible by k</b> → equal prefix remainders; normalise negatives.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Negative values (normalise %) · k larger than any sum · seed remainder 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/continuous-subarray-sum/">#523 Continuous Subarray Sum</a> · <a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · #1590 Make Sum Divisible by P</p></div><div class="tk hue-green"><span class="num">In one line</span><p>seen[0] = 1; rem = ((rem + x) % k + k) % k; count += seen[rem]; seen[rem]++. O(n).</p></div></div>
