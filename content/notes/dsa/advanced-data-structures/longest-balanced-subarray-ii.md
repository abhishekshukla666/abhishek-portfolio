---
{
 "title": "Longest Balanced Subarray II",
 "lc": 3721,
 "difficulty": "Hard",
 "tags": [
  "Segment tree",
  "Lazy propagation",
  "Sweep"
 ],
 "chapter": "Advanced Data Structures",
 "chapterNum": "33",
 "chapterSlug": "advanced-data-structures",
 "hue": "blue",
 "subtopic": "Fenwick and segment trees",
 "weight": 6,
 "technique": "Range add on first occurrences, find the leftmost zero",
 "description": "A subarray is balanced if its number of distinct even values equals its number of distinct odd values. Return the length of the longest balanced subarray.",
 "problem": [
  "A subarray is balanced if its number of distinct even values equals its number of distinct odd values. Return the length of the longest balanced subarray.",
  "Sweep the right end r. For each left end l keep D(l) = distinct odds − distinct evens in [l, r]. When nums[r] = v last appeared at p, v is new exactly for lefts p + 1…r, so add +1 (odd) or −1 (even) to that range. The answer for r is the leftmost l with D(l) = 0."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵."
 ],
 "example": "[2, 5, 4, 3] → 4\n[3, 2, 2, 5, 4] → 5\n[1, 2, 3, 2] → 3",
 "exampleNote": "Third: [2, 3, 2] has one even (2) and one odd (3).",
 "approachCount": 2,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Block Placement Queries",
  "url": "/notes/dsa/advanced-data-structures/block-placement-queries/"
 },
 "next": {
  "title": "Number of Pairs Satisfying Inequality",
  "url": "/notes/dsa/advanced-data-structures/number-of-pairs-satisfying-inequality/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Every subarray with running sets" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> fix l, extend r, and keep counts of new distinct odd and even values.</p>

<ol><li>For each l: an empty set, odd = even = 0.</li><li>Each new value bumps its parity's count.</li><li>odd == even → candidate length.</li></ol>

```swift
func longestBalanced(_ nums: [Int]) -> Int {
    var best = 0
    for l in nums.indices {
        var seen = Set<Int>(), odd = 0, even = 0
        for r in l..<nums.count {
            if seen.insert(nums[r]).inserted {
                if nums[r] % 2 == 0 { even += 1 } else { odd += 1 }
            }
            if odd == even { best = max(best, r - l + 1) }
        }
    }
    return best
}
```

<p class="dsa-note">10¹⁰ steps at the limit; fine for the n ≤ 1500 version.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Lazy segment tree over left ends" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> the tree holds D(l) for every l with range add, min and max. Neighbouring D values differ by at most 1, so a segment whose min ≤ 0 ≤ max must contain a zero; descend to the leftmost one at or before r.</p>

<ol><li>last[v] = previous index of v (−1 if none).</li><li>Add ±1 on [last[v] + 1, r]; update last[v].</li><li>firstZero(r): skip segments with min &gt; 0 or max &lt; 0; take the left child first.</li><li>Candidate r − l + 1.</li></ol>

```swift
func longestBalanced(_ nums: [Int]) -> Int {
    let n = nums.count
    var mn = [Int](repeating: 0, count: 4 * n), mx = mn, add = mn
    func apply(_ node: Int, _ v: Int) {
        mn[node] += v; mx[node] += v; add[node] += v
    }
    func push(_ node: Int) {
        guard add[node] != 0 else { return }
        apply(2 * node, add[node]); apply(2 * node + 1, add[node])
        add[node] = 0
    }
    func update(_ node: Int, _ lo: Int, _ hi: Int,
                _ l: Int, _ r: Int, _ v: Int) {
        if r < lo || hi < l { return }
        if l <= lo && hi <= r { apply(node, v); return }
        push(node)
        let mid = (lo + hi) / 2
        update(2 * node, lo, mid, l, r, v)
        update(2 * node + 1, mid + 1, hi, l, r, v)
        mn[node] = min(mn[2 * node], mn[2 * node + 1])
        mx[node] = max(mx[2 * node], mx[2 * node + 1])
    }
    func firstZero(_ node: Int, _ lo: Int, _ hi: Int, _ r: Int) -> Int {
        if lo > r || mn[node] > 0 || mx[node] < 0 { return -1 }
        if lo == hi { return lo }
        push(node)
        let mid = (lo + hi) / 2
        let left = firstZero(2 * node, lo, mid, r)
        return left != -1 ? left : firstZero(2 * node + 1, mid + 1, hi, r)
    }
    var last: [Int: Int] = [:], best = 0
    for (r, v) in nums.enumerated() {
        let p = last[v] ?? -1               // v is new for p+1...r
        update(1, 0, n - 1, p + 1, r, v % 2 == 1 ? 1 : -1)
        last[v] = r
        let l = firstZero(1, 0, n - 1, r)
        if l != -1 { best = max(best, r - l + 1) }
    }
    return best
}
```

<p class="dsa-note">The "steps of at most 1" property is what lets min and max find a zero.</p><p class="dsa-why"><b>Why do neighbours differ by at most 1?</b> Moving l one step right removes one element; at most one distinct value disappears, changing D by 1 or not at all.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 2] · D(l) for l = 0…r · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>v</th><th>Range add</th><th>D(0…r)</th><th>Leftmost 0 → length</th></tr></thead><tbody><tr><td>0</td><td class=mono>1 (odd)</td><td class=mono>+1 on [0, 0]</td><td class=mono>1</td><td class=mono>—</td></tr><tr><td>1</td><td class=mono>2 (even)</td><td class=mono>−1 on [0, 1]</td><td class=mono>0, −1</td><td class=mono>0 → 2</td></tr><tr><td>2</td><td class=mono>3 (odd)</td><td class=mono>+1 on [0, 2]</td><td class=mono>1, 0, 1</td><td class=mono>1 → 2</td></tr><tr class="hit"><td>3</td><td class=mono>2 (even, last 1)</td><td class=mono>−1 on [2, 3]</td><td class=mono>1, 0, 0, −1</td><td class=mono>1 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All subarrays</td><td>O(n²)</td><td>O(n)</td><td>n ≤ a few thousand</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Segment tree sweep</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest subarray where a <b>count of distinct values</b> balances → sweep r, range-update the lefts where the value is new, find the leftmost zero.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Repeats of a value only matter at their first occurrence after l · one element → never balanced · the answer can be the whole array.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/prefix-sum/contiguous-array/">#525 Contiguous Array</a> · #2262 Total Appeal of A String · <a href="/notes/dsa/stacks/sum-of-subarray-minimums/">#907 Sum of Subarray Minimums</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Add ±1 on [last[v] + 1, r]; leftmost l ≤ r with D(l) = 0 via min/max descent; length r − l + 1.</p></div></div>
