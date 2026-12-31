---
{
 "title": "Contiguous Array",
 "lc": 525,
 "difficulty": "Medium",
 "tags": [
  "Balance",
  "First index"
 ],
 "chapter": "Prefix Sum",
 "chapterNum": "06",
 "chapterSlug": "prefix-sum",
 "hue": "teal",
 "subtopic": "Prefix sum + hash map",
 "weight": 6,
 "technique": "Same balance twice = equal 0s and 1s",
 "description": "Binary array. Return the length of the longest contiguous subarray with equal numbers of 0s and 1s.",
 "problem": [
  "Binary array. Return the length of the longest contiguous subarray with <b>equal numbers of 0s and 1s</b>.",
  "Count 1 as a step up and 0 as a step down. A stretch with equal 0s and 1s starts and ends at the same height, so look for the farthest two points at the same height."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵."
 ],
 "example": "[0, 1]       → 2\n[0, 1, 0]    → 2\n[0, 0, 1, 0, 0, 0, 1, 1] → 6",
 "exampleNote": "In the last one, [1, 0, 0, 0, 1, 1] at indices 2–7.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Subarray Sum Equals K",
  "url": "/notes/dsa/prefix-sum/subarray-sum-equals-k/"
 },
 "next": {
  "title": "Subarray Sums Divisible by K",
  "url": "/notes/dsa/prefix-sum/subarray-sums-divisible-by-k/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Balance from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, keep balance (+1 for 1, −1 for 0); balance 0 means equal counts.</p>

<ol><li>Reset balance per start.</li><li>Balance 0 → record the length.</li></ol>

```swift
func findMaxLength(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var balance = 0
        for j in i..<nums.count {
            balance += nums[j] == 1 ? 1 : -1
            if balance == 0 { best = max(best, j - i + 1) }
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="First index of each balance (map)" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> if the running balance is the same at i and j, the stretch between them is balanced. Keep the first index of each balance; later matches give the longest stretch.</p>

<ol><li>first = [0: −1].</li><li>Balance seen → length i − first[b].</li><li>Else store first[b] = i.</li></ol>

```swift
func findMaxLength(_ nums: [Int]) -> Int {
    var first: [Int: Int] = [0: -1]  // balance → first index
    var balance = 0, best = 0
    for (i, x) in nums.enumerated() {
        balance += x == 1 ? 1 : -1
        if let j = first[balance] {
            best = max(best, i - j)
        } else {
            first[balance] = i
        }
    }
    return best
}
```

<p class="dsa-note">Only the first occurrence matters: it gives the longest stretch.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="First index in an array of size 2n + 1" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the balance stays within −n…n, so index an array by balance + n instead of hashing.</p>

<ol><li>first[n] = −1 (balance 0).</li><li>Same logic with balance + n as the index.</li></ol>

```swift
func findMaxLength(_ nums: [Int]) -> Int {
    let n = nums.count
    var first = [Int](repeating: -2, count: 2 * n + 1)  // −2: unseen
    first[n] = -1
    var balance = 0, best = 0
    for (i, x) in nums.enumerated() {
        balance += x == 1 ? 1 : -1
        if first[balance + n] != -2 {
            best = max(best, i - first[balance + n])
        } else {
            first[balance + n] = i
        }
    }
    return best
}
```

<p class="dsa-note">No hashing; faster in practice.</p><p class="dsa-why"><b>The general trick:</b> map values to ±1 and "equal counts" becomes "subarray sum 0". Then it's the prefix-sum + map pattern, keeping first indices for longest.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">nums = <code>[0, 0, 1, 0, 0, 0, 1, 1]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>Balance</th><th>First seen</th><th>Length</th><th>best</th></tr></thead><tbody><tr><td>0, 1</td><td>0, 0</td><td>−1, −2</td><td>stored</td><td>—</td><td>0</td></tr><tr><td>2</td><td>1</td><td>−1</td><td>0</td><td>2</td><td>2</td></tr><tr><td>3</td><td>0</td><td>−2</td><td>1</td><td>2</td><td>2</td></tr><tr><td>4, 5</td><td>0, 0</td><td>−3, −4</td><td>stored</td><td>—</td><td>2</td></tr><tr><td>6</td><td>1</td><td>−3</td><td>4</td><td>2</td><td>2</td></tr><tr class="hit"><td>7</td><td>1</td><td>−2</td><td>1</td><td>6</td><td>6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Balance −2 at indices 1 and 7: indices 2–7 are balanced.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Balance per start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>First index (map)</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>First index (array)</td><td>O(n)</td><td>O(n)</td><td>Faster constant</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Equal count of two things" → map to <b>+1 / −1</b>; longest zero-sum subarray via the <b>first index</b> of each prefix.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All 0s or all 1s → 0 · balanced whole array → n · seed balance 0 at index −1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/subarray-sum-equals-k/">#560 Subarray Sum Equals K</a> · #325 Maximum Size Subarray Sum Equals k · #1124 Longest Well-Performing Interval</p></div><div class="tk hue-green"><span class="num">In one line</span><p>balance ± 1; first = [0: −1]; if seen, best = max(i − first[b]) else first[b] = i. O(n).</p></div></div>
