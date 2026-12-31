---
{
 "title": "House Robber II",
 "lc": 213,
 "difficulty": "Medium",
 "tags": [
  "1-D DP",
  "Circular array"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "Linear recurrences",
 "weight": 5,
 "technique": "Break the circle: skip the first or skip the last",
 "description": "The houses are in a circle, so the first and last houses are adjacent. Return the most money you can rob without robbing two adjacent houses.",
 "problem": [
  "The houses are in a circle, so the first and last houses are adjacent. Return the most money you can rob without robbing two adjacent houses.",
  "The circle only adds one constraint: house 0 and house n − 1 can't both be robbed. So at least one of them is skipped. Run the straight-line House Robber twice (without the last house, without the first) and take the better."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 1000."
 ],
 "example": "[2, 3, 2] → 3\n[1, 2, 3, 1] → 4\n[1, 2, 3] → 3",
 "exampleNote": "First: 2 + 2 isn't allowed because they're neighbours.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "House Robber",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/house-robber/"
 },
 "next": {
  "title": "Delete and Earn",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/delete-and-earn/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised take/skip remembering house 0" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the usual recursion, plus a flag for whether house 0 was robbed. If it was, the last house is off-limits.</p>

<ol><li>f(i, tookFirst): past the end, or last house with tookFirst → 0.</li><li>max(skip, nums[i] + f(i + 2, tookFirst || i == 0)).</li><li>Memoise on (i, flag).</li></ol>

```swift
func rob(_ nums: [Int]) -> Int {
    let n = nums.count
    if n == 1 { return nums[0] }
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ tookFirst: Bool) -> Int {
        if i >= n || (i == n - 1 && tookFirst) { return 0 }
        let key = i * 2 + (tookFirst ? 1 : 0)
        if let v = memo[key] { return v }
        let v = max(f(i + 1, tookFirst),
                    nums[i] + f(i + 2, tookFirst || i == 0))
        memo[key] = v
        return v
    }
    return f(0, false)
}
```

<p class="dsa-note">Adding state to handle the wrap-around.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two straight-line passes" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> either the last house is unused (rob 0 … n − 2) or the first is unused (rob 1 … n − 1). Each is plain House Robber.</p>

<ol><li>n == 1 → nums[0].</li><li>line(slice) = two-variable House Robber.</li><li>max(line(dropLast), line(dropFirst)).</li></ol>

```swift
func rob(_ nums: [Int]) -> Int {
    if nums.count == 1 { return nums[0] }
    func line(_ a: ArraySlice<Int>) -> Int {
        var prev = 0, cur = 0
        for x in a { (prev, cur) = (cur, max(cur, prev + x)) }
        return cur
    }
    return max(line(nums.dropLast()), line(nums.dropFirst()))
}
```

<p class="dsa-note">ArraySlice avoids copying.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 1] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pass</th><th>Houses</th><th>Best</th></tr></thead><tbody><tr><td>without last</td><td>1 2 3</td><td>1 + 3 = 4</td></tr><tr><td>without first</td><td>2 3 1</td><td>3</td></tr><tr class="hit"><td>answer</td><td></td><td>max = 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo + flag</td><td>O(n)</td><td>O(n)</td><td>General technique</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two passes</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A <b>circular</b> version of a line DP → solve two lines that each drop one end (or add a flag).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One house → itself · two houses → the bigger · all equal.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/dp-foundations-and-1-d-dp/house-robber/">#198 House Robber</a> · <a href="/notes/dsa/advanced-dp/house-robber-iii/">#337 House Robber III</a> · #2560 House Robber IV</p></div><div class="tk hue-green"><span class="num">In one line</span><p>max(rob(0 … n − 2), rob(1 … n − 1)); n == 1 → nums[0].</p></div></div>
