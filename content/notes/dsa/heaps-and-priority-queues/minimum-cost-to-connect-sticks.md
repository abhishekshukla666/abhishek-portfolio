---
{
 "title": "Minimum Cost to Connect Sticks",
 "lc": 1167,
 "difficulty": "Medium",
 "tags": [
  "Min-heap",
  "Greedy",
  "Premium"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 18,
 "technique": "Always join the two shortest (Huffman)",
 "description": "Joining sticks of lengths x and y costs x + y and makes one stick of length x + y. Return the minimum cost to join all sticks into one.",
 "problem": [
  "Joining sticks of lengths x and y costs x + y and makes one stick of length x + y. Return the minimum cost to join all sticks into one.",
  "A stick's length is paid again every time it's part of a join, so long sticks should be joined as late as possible. Always joining the two shortest is Huffman coding."
 ],
 "constraints": [
  "1 ≤ sticks.length ≤ 10⁴; 1 ≤ sticks[i] ≤ 10⁴.",
  "LeetCode Premium problem."
 ],
 "example": "[2, 4, 3] → 14\n[1, 8, 3, 5] → 30\n[5] → 0",
 "exampleNote": "First: 2 + 3 = 5 (cost 5), then 5 + 4 = 9 (cost 9).",
 "approachCount": 3,
 "best": {
  "time": "O(n log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Process Tasks Using Servers",
  "url": "/notes/dsa/heaps-and-priority-queues/process-tasks-using-servers/"
 },
 "next": {
  "title": "Furthest Building You Can Reach",
  "url": "/notes/dsa/heaps-and-priority-queues/furthest-building-you-can-reach/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort every round" time="O(n² log n)" space="O(n)" >}}
<p><b>Idea.</b> sort descending, join the two at the end, append the result, repeat.</p>

<ol><li>Sort descending.</li><li>Pop the two shortest; cost += sum; append sum.</li><li>Repeat until one stick.</li></ol>

```swift
func connectSticks(_ sticks: [Int]) -> Int {
    var s = sticks, cost = 0
    while s.count > 1 {
        s.sort(by: >)
        let a = s.removeLast(), b = s.removeLast()
        cost += a + b; s.append(a + b)
    }
    return cost
}
```

<p class="dsa-note">Each round re-sorts nearly the same array.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Min-heap" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> pop the two shortest, pay their sum, push the joined stick back.</p>

<ol><li>Push all.</li><li>While 2+: joined = pop + pop; cost += joined; push joined.</li></ol>

```swift
func connectSticks(_ sticks: [Int]) -> Int {
    var h = Heap<Int>(by: <), cost = 0
    for s in sticks { h.push(s) }
    while h.count > 1 {
        let joined = h.pop()! + h.pop()!
        cost += joined; h.push(joined)
    }
    return cost
}
```

<p class="dsa-note">The standard answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort once + two queues" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> joined sticks come out in non-decreasing order, so they form a second sorted queue. The next shortest is at the front of one of the two queues.</p>

<ol><li>a = sticks sorted; b = joined sticks (append only).</li><li>takeSmallest compares a[i] and b[j].</li><li>n − 1 times: join two smallest, append to b.</li></ol>

```swift
func connectSticks(_ sticks: [Int]) -> Int {
    let a = sticks.sorted()  // originals, ascending
    var b: [Int] = []        // joined sticks, also ascending
    var i = 0, j = 0, cost = 0
    func takeSmallest() -> Int {
        if j >= b.count || (i < a.count && a[i] <= b[j]) {
            i += 1; return a[i - 1]
        }
        j += 1; return b[j - 1]
    }
    for _ in 1..<a.count {
        let joined = takeSmallest() + takeSmallest()
        cost += joined; b.append(joined)
    }
    return cost
}
```

<p class="dsa-note">After the sort, every step is O(1).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 8, 3, 5] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a front</th><th>b</th><th>Join</th><th>cost</th></tr></thead><tbody><tr><td>1 3 5 8</td><td></td><td>1 + 3 = 4</td><td>4</td></tr><tr><td>5 8</td><td>4</td><td>4 + 5 = 9</td><td>13</td></tr><tr class="hit"><td>8</td><td>9</td><td>8 + 9 = 17</td><td>30 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort each round</td><td>O(n² log n)</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Min-heap</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two queues</td><td>O(n log n)</td><td>O(n)</td><td>O(n) after sorting</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Merge items where each merge costs the combined size → <b>Huffman</b>: always combine the two smallest.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One stick → 0 · all equal · large values (sum fits Int).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/last-stone-weight/">#1046 Last Stone Weight</a> · #1000 Minimum Cost to Merge Stones · #2611 Mice and Cheese</p></div><div class="tk hue-green"><span class="num">In one line</span><p>min-heap; joined = pop + pop; cost += joined; push joined.</p></div></div>
