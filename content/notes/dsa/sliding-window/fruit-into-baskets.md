---
{
 "title": "Fruit Into Baskets",
 "lc": 904,
 "difficulty": "Medium",
 "tags": [
  "Variable window",
  "At most 2 kinds"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 11,
 "technique": "Longest window with ≤ 2 types",
 "description": "Walk along a row of trees, picking one fruit per tree. You have two baskets, each holding one fruit type. Start anywhere, stop at the first tree whose type",
 "problem": [
  "Walk along a row of trees, picking one fruit per tree. You have <b>two baskets</b>, each holding one fruit type. Start anywhere, stop at the first tree whose type fits neither basket. Return the most fruit you can pick.",
  "Rephrased: the longest subarray with <b>at most two distinct values</b>."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ fruits[i] &lt; n."
 ],
 "example": "[1, 2, 1]       → 3\n[0, 1, 2, 2]    → 3   ([1, 2, 2])\n[1, 2, 3, 2, 2] → 4   ([2, 3, 2, 2])",
 "exampleNote": "The story hides a standard window question.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Max Consecutive Ones III",
  "url": "/notes/dsa/sliding-window/max-consecutive-ones-iii/"
 },
 "next": {
  "title": "Longest Substring with At Most Two Distinct Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-most-two-distinct-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> from each start, extend until a third type appears.</p>

<ol><li>Set of types per start.</li><li>More than 2 → stop.</li></ol>

```swift
func totalFruit(_ fruits: [Int]) -> Int {
    var best = 0
    for i in fruits.indices {
        var types = Set<Int>()
        for j in i..<fruits.count {
            types.insert(fruits[j])
            if types.count > 2 { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Counts map, shrink above 2 types" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count types in the window; while there are 3 keys, drop from the left and delete keys at zero.</p>

<ol><li>counts[x] += 1.</li><li>While counts.count &gt; 2: drop fruits[l].</li><li>Record the length.</li></ol>

```swift
func totalFruit(_ fruits: [Int]) -> Int {
    var counts: [Int: Int] = [:]
    var l = 0, best = 0
    for (r, x) in fruits.enumerated() {
        counts[x, default: 0] += 1
        while counts.count > 2 {
            let y = fruits[l]
            counts[y]! -= 1
            if counts[y] == 0 { counts[y] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Works for any "at most k types" by changing 2.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Last two types + trailing run" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the window only needs the two types in it and the length of the trailing run of the latest type. A third type starts a new window: that run plus the new fruit.</p>

<ol><li>x is one of the two types → cur += 1; else cur = run + 1.</li><li>x is the latest type → run += 1; else run = 1, types shift.</li><li>Track the max.</li></ol>

```swift
func totalFruit(_ fruits: [Int]) -> Int {
    var a = -1, b = -1  // the two types; b is the latest
    var run = 0         // trailing run of type b
    var cur = 0, best = 0
    for x in fruits {
        cur = (x == a || x == b) ? cur + 1 : run + 1
        if x == b {
            run += 1
        } else {
            run = 1
            a = b; b = x
        }
        best = max(best, cur)
    }
    return best
}
```

<p class="dsa-note">No map at all.</p><p class="dsa-why"><b>Why run + 1?</b> When a third type arrives, the new window can only keep the unbroken trailing block of the latest type, plus the new fruit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">fruits = <code>[1, 2, 3, 2, 2]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Types (a, b)</th><th>run</th><th>cur</th><th>best</th></tr></thead><tbody><tr><td>1</td><td>(−, 1)</td><td>1</td><td>1</td><td>1</td></tr><tr><td>2</td><td>(1, 2)</td><td>1</td><td>2</td><td>2</td></tr><tr><td>3</td><td>(2, 3)</td><td>1</td><td>run 1 + 1 = 2</td><td>2</td></tr><tr><td>2</td><td>(3, 2)</td><td>1</td><td>3</td><td>3</td></tr><tr class="hit"><td>2</td><td>(3, 2)</td><td>2</td><td>4</td><td>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At 3, only the trailing [2] survives: the new window is [2, 3].</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Counts map</td><td>O(n)</td><td>O(1)</td><td>Generalises to k types</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last two types</td><td>O(n)</td><td>O(1)</td><td>Exactly two</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A story about baskets, colours, kinds → often "longest window with <b>at most k distinct</b> values".</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One type → n · all different → 2 · the third type resets to the trailing run.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-with-at-most-two-distinct-characters/">#159 Longest Substring with At Most Two Distinct Characters</a> · <a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 … At Most K Distinct Characters</a> · <a href="/notes/dsa/sliding-window/subarrays-with-k-different-integers/">#992 Subarrays with K Different Integers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Counts map, shrink while > 2 keys; or track two types and the trailing run (cur = run + 1 on a new type).</p></div></div>
