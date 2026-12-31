---
{
 "title": "Max Chunks To Make Sorted",
 "lc": 769,
 "difficulty": "Medium",
 "tags": [
  "Prefix max",
  "Monotonic stack"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 32,
 "technique": "Cut where max so far == index",
 "description": "arr is a permutation of 0…n − 1. Split it into the most chunks such that sorting each chunk and joining them gives the sorted array.",
 "problem": [
  "arr is a permutation of 0…n − 1. Split it into the most chunks such that sorting each chunk and joining them gives the sorted array.",
  "A cut after position i works exactly when arr[0…i] contains the values 0…i, which for a permutation means max(arr[0…i]) == i."
 ],
 "constraints": [
  "1 ≤ n ≤ 10; a permutation of 0…n − 1."
 ],
 "example": "[4, 3, 2, 1, 0] → 1\n[1, 0, 2, 3, 4] → 4\n  [1, 0] [2] [3] [4]",
 "exampleNote": "Any cut in the first example leaves a 0 on the wrong side.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Width Ramp",
  "url": "/notes/dsa/stacks/maximum-width-ramp/"
 },
 "next": {
  "title": "Shortest Unsorted Continuous Subarray",
  "url": "/notes/dsa/stacks/shortest-unsorted-continuous-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Stack of chunk maxima" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> each chunk is represented by its max. A new value smaller than some chunk maxima must merge those chunks (and itself) into one, keeping the largest max.</p>

<ol><li>top = x.</li><li>While stack.last &gt; x: top = max(top, pop).</li><li>Push top; answer = stack.count.</li></ol>

```swift
func maxChunksToSorted(_ arr: [Int]) -> Int {
    var stack: [Int] = []  // max of each chunk, increasing
    for x in arr {
        var top = x
        while let last = stack.last, last > x {
            top = max(top, stack.removeLast())  // merge chunks
        }
        stack.append(top)
    }
    return stack.count
}
```

<p class="dsa-note">Also works with duplicates and any values (#768 Max Chunks To Make Sorted II).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Prefix max equals index" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep the running maximum; whenever it equals i, the first i + 1 values are exactly 0…i, so a chunk can end here.</p>

<ol><li>maxSoFar = max(maxSoFar, x).</li><li>maxSoFar == i → chunks += 1.</li></ol>

```swift
func maxChunksToSorted(_ arr: [Int]) -> Int {
    var chunks = 0, maxSoFar = 0
    for (i, x) in arr.enumerated() {
        maxSoFar = max(maxSoFar, x)
        if maxSoFar == i { chunks += 1 }  // holds exactly 0…i
    }
    return chunks
}
```

<p class="dsa-note">Relies on the permutation; the stack version doesn't.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[1, 0, 2, 3, 4]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>x</th><th>maxSoFar</th><th>Cut?</th></tr></thead><tbody><tr><td>0</td><td>1</td><td>1</td><td>no</td></tr><tr><td>1</td><td>0</td><td>1</td><td>yes (1)</td></tr><tr><td>2</td><td>2</td><td>2</td><td>yes (2)</td></tr><tr><td>3</td><td>3</td><td>3</td><td>yes (3)</td></tr><tr class="hit"><td>4</td><td>4</td><td>4</td><td>yes → 4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Chunk-max stack</td><td>O(n)</td><td>O(n)</td><td>General (#768)</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix max</td><td>O(n)</td><td>O(1)</td><td>Best general choice here</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split into independently sortable chunks → cut where the <b>prefix max</b> fits (or merge chunks on a <b>stack of maxima</b>).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Already sorted (n chunks) · reversed (1 chunk) · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#768 Max Chunks To Make Sorted II · <a href="/notes/dsa/stacks/shortest-unsorted-continuous-subarray/">#581 Shortest Unsorted Continuous Subarray</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>chunks += 1 whenever max(arr[0…i]) == i.</p></div></div>
