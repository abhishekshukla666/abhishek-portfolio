---
{
 "title": "Number of Longest Increasing Subsequence",
 "lc": 673,
 "difficulty": "Medium",
 "tags": [
  "LIS",
  "Counting",
  "Fenwick tree"
 ],
 "chapter": "Longest Increasing Subsequence",
 "chapterNum": "29",
 "chapterSlug": "longest-increasing-subsequence",
 "hue": "coral",
 "subtopic": "",
 "weight": 2,
 "technique": "Track (length, count) of the best run ending at each element",
 "description": "Return how many longest strictly increasing subsequences nums has.",
 "problem": [
  "Return how many longest strictly increasing subsequences nums has.",
  "Extend the O(n²) LIS DP: alongside len[i] keep cnt[i], the number of runs of that length ending at i. A longer extension resets the count; an equal one adds to it. A Fenwick tree over value ranks gives the same (length, count) for all smaller values in O(log n)."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; −10⁶ ≤ nums[i] ≤ 10⁶; the answer fits a 32-bit integer."
 ],
 "example": "[1, 3, 5, 4, 7] → 2\n[2, 2, 2, 2, 2] → 5",
 "exampleNote": "First: 1 3 5 7 and 1 3 4 7. Second: each single 2.",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Increasing Subsequence",
  "url": "/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/"
 },
 "next": {
  "title": "Longest String Chain",
  "url": "/notes/dsa/longest-increasing-subsequence/longest-string-chain/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Enumerate every subsequence" time="O(2ⁿ · n)" space="O(n)" >}}
<p><b>Idea.</b> check each subset in order; track the longest increasing length and how many reach it.</p>

<ol><li>Each mask = one subsequence.</li><li>Skip if not strictly increasing.</li><li>Update (best, count).</li></ol>

```swift
func findNumberOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = 0, count = 0
    for mask in 1..<(1 << n) {
        let s = (0..<n).filter { mask >> $0 & 1 == 1 }.map { nums[$0] }
        guard zip(s, s.dropFirst()).allSatisfy({ $0 < $1 }) else {
            continue
        }
        if s.count > best { (best, count) = (s.count, 1) }
        else if s.count == best { count += 1 }
    }
    return count
}
```

<p class="dsa-note">Only for checking small inputs.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Length and count per index" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for every j &lt; i with nums[j] &lt; nums[i]: a longer run ending at i takes over cnt[j]; a tie adds cnt[j].</p>

<ol><li>len, cnt = all 1s.</li><li>Longer: len[i] = len[j] + 1, cnt[i] = cnt[j]; equal: cnt[i] += cnt[j].</li><li>Sum cnt where len is maximal.</li></ol>

```swift
func findNumberOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var len = [Int](repeating: 1, count: n), cnt = len
    for i in 0..<n {
        for j in 0..<i where nums[j] < nums[i] {
            if len[j] + 1 > len[i] {
                len[i] = len[j] + 1
                cnt[i] = cnt[j]  // a longer run takes over
            } else if len[j] + 1 == len[i] {
                cnt[i] += cnt[j]  // another way to tie
            }
        }
    }
    let best = len.max()!
    return (0..<n).filter { len[$0] == best }.reduce(0) { $0 + cnt[$1] }
}
```

<p class="dsa-note">The expected real-world answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Fenwick tree of (length, count)" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> rank the values. Querying ranks below x returns the best (length, count) among smaller values already seen; store (length + 1, count) at x's rank.</p>

<ol><li>merge: longer length wins; equal lengths add counts.</li><li>q = query(rank − 1); store (q.len + 1, max(q.cnt, 1)).</li><li>Answer = query(all).count.</li></ol>

```swift
func findNumberOfLIS(_ nums: [Int]) -> Int {
    let vals = Array(Set(nums)).sorted(), m = vals.count
    let rank = Dictionary(uniqueKeysWithValues:
                          vals.enumerated().map { ($1, $0 + 1) })
    var tree = [(len: Int, cnt: Int)](repeating: (0, 0), count: m + 1)
    func merge(_ a: (len: Int, cnt: Int), _ b: (len: Int, cnt: Int))
        -> (len: Int, cnt: Int) {
        if a.len != b.len { return a.len > b.len ? a : b }
        return (a.len, a.cnt + b.cnt)
    }
    func query(_ i: Int) -> (len: Int, cnt: Int) {
        var i = i, r = (len: 0, cnt: 0)
        while i > 0 { r = merge(r, tree[i]); i -= i & -i }
        return r
    }
    for x in nums {
        let q = query(rank[x]! - 1)  // best among smaller values
        var i = rank[x]!
        while i <= m {
            tree[i] = merge(tree[i], (q.len + 1, max(q.cnt, 1)))
            i += i & -i
        }
    }
    return query(m).cnt
}
```

<p class="dsa-note">Equal values share a rank, so they can't extend each other.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 3, 5, 4, 7] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>len</th><th>cnt</th><th>Why</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>1</td><td>1</td><td>start</td></tr><tr><td>1</td><td>3</td><td>2</td><td>1</td><td>after 1</td></tr><tr><td>2</td><td>5</td><td>3</td><td>1</td><td>after 3</td></tr><tr><td>3</td><td>4</td><td>3</td><td>1</td><td>after 3</td></tr><tr class="hit"><td>4</td><td>7</td><td>4</td><td>1 + 1 = 2</td><td>after 5 and after 4</td></tr><tr><td></td><td></td><td>best 4</td><td>2 ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All subsets</td><td>O(2ⁿ·n)</td><td>O(n)</td><td>Checking only</td></tr><tr><td><span class="dsa-dot hue-amber"></span>len + cnt</td><td>O(n²)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Fenwick</td><td>O(n log n)</td><td>O(n)</td><td>Large n</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>How many</b> optimal subsequences → carry a count beside each length: longer resets, equal adds.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All equal → n · strictly increasing → 1 · several ends share the max length.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/longest-increasing-subsequence/longest-increasing-subsequence/">#300 Longest Increasing Subsequence</a> · <a href="/notes/dsa/longest-increasing-subsequence/russian-doll-envelopes/">#354 Russian Doll Envelopes</a> · #2407 Longest Increasing Subsequence II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>len[j] + 1 &gt; len[i] → take cnt[j]; == → add cnt[j]; sum cnt at max len.</p></div></div>
