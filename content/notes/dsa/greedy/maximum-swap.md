---
{
 "title": "Maximum Swap",
 "lc": 670,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Digits"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Local choice",
 "weight": 11,
 "technique": "Leftmost digit with a bigger digit to its right",
 "description": "Swap two digits of num at most once to get the largest number.",
 "problem": [
  "Swap two digits of <code>num</code> at most once to get the largest number.",
  "The swap should improve the leftmost position possible. Find the first digit that has a larger digit somewhere to its right, and swap it with the <b>largest</b> such digit, taking its <b>last</b> occurrence so the smaller digit lands as far right as possible."
 ],
 "constraints": [
  "0 ≤ num ≤ 10⁸."
 ],
 "example": "2736 → 7236\n9973 → 9973\n1993 → 9913",
 "exampleNote": "1993: swap 1 with the last 9, not the first.",
 "approachCount": 3,
 "best": {
  "time": "O(d)",
  "space": "O(d)"
 },
 "prev": {
  "title": "Avoid Flood in The City",
  "url": "/notes/dsa/greedy/avoid-flood-in-the-city/"
 },
 "next": {
  "title": "Maximum Matrix Sum",
  "url": "/notes/dsa/greedy/maximum-matrix-sum/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every swap" time="O(d³)" space="O(d)" >}}
<p><b>Idea.</b> at most nine digits, so try every pair, build the number and keep the largest.</p>

<ol><li>For i &lt; j: swap, read the number, swap back.</li><li>Keep the maximum (starting from num).</li></ol>

```swift
func maximumSwap(_ num: Int) -> Int {
    var d = Array(String(num)), best = num
    for i in d.indices {
        for j in (i + 1)..<d.count {
            d.swapAt(i, j)
            best = max(best, Int(String(d))!)
            d.swapAt(i, j)
        }
    }
    return best
}
```

<p class="dsa-note">Only 36 pairs; fine, but doesn't show the idea.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Last index of each digit" time="O(10 · d)" space="O(10)" >}}
<p><b>Idea.</b> record where each digit last appears. Going left to right, look for a bigger digit (9 down) whose last index is to the right.</p>

<ol><li>last[x] = last position of digit x.</li><li>For each i, for big from 9 down to d[i] + 1: if last[big] &gt; i, swap and return.</li></ol>

```swift
func maximumSwap(_ num: Int) -> Int {
    var d = String(num).utf8.map { Int($0) - 48 }
    var last = [Int](repeating: -1, count: 10)
    for (i, x) in d.enumerated() { last[x] = i }
    for i in d.indices {
        for big in stride(from: 9, to: d[i], by: -1)
        where last[big] > i {
            d.swapAt(i, last[big])
            return d.reduce(0) { $0 * 10 + $1 }
        }
    }
    return num
}
```

<p class="dsa-note">Trying 9 first makes the swap the largest possible.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="One scan from the right" time="O(d)" space="O(d)" >}}
<p><b>Idea.</b> walking from the right, keep the index of the largest digit seen (rightmost on ties). Any digit smaller than it is a swap candidate; the leftmost candidate wins.</p>

<ol><li>maxIdx = last index.</li><li>For i from right to left: bigger → new maxIdx; smaller → candidate (i, maxIdx).</li><li>Swap the last candidate recorded (the leftmost).</li></ol>

```swift
func maximumSwap(_ num: Int) -> Int {
    var d = String(num).utf8.map { Int($0) - 48 }
    var maxIdx = d.count - 1, swapI = -1, swapJ = -1
    for i in stride(from: d.count - 2, through: 0, by: -1) {
        if d[i] > d[maxIdx] {
            maxIdx = i
        } else if d[i] < d[maxIdx] {
            swapI = i; swapJ = maxIdx   // leftmost so far
        }
    }
    if swapI >= 0 { d.swapAt(swapI, swapJ) }
    return d.reduce(0) { $0 * 10 + $1 }
}
```

<p class="dsa-note">Not updating maxIdx on equal digits keeps the rightmost copy.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">1993 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>d[i]</th><th>maxIdx (digit)</th><th>Candidate</th></tr></thead><tbody><tr><td>2</td><td>9</td><td>2 (9)</td><td>—</td></tr><tr><td>1</td><td>9</td><td>2 (9)</td><td>equal, none</td></tr><tr><td>0</td><td>1</td><td>2 (9)</td><td>(0, 2)</td></tr><tr class="hit"><td>swap</td><td>—</td><td>—</td><td>9913 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All swaps</td><td>O(d³)</td><td>O(d)</td><td>Quick check</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Last index</td><td>O(10·d)</td><td>O(10)</td><td>Also clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Right-to-left scan</td><td>O(d)</td><td>O(d)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One swap to <b>maximise</b> a number → fix the leftmost digit that can grow, with the largest, rightmost bigger digit.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already non-increasing (9973) → unchanged · repeated maximum digits → take the last · single digit.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/next-permutation/">#31 Next Permutation</a> · <a href="/notes/dsa/stacks/remove-k-digits/">#402 Remove K Digits</a> · #1323 Maximum 69 Number</p></div><div class="tk hue-green"><span class="num">In one line</span><p>From the right, track the max digit's index; a smaller digit records a swap; swap the leftmost one.</p></div></div>
