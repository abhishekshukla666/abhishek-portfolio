---
{
 "title": "Longest Happy String",
 "lc": 1405,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Max-heap"
 ],
 "chapter": "Heaps and Priority Queues",
 "chapterNum": "19",
 "chapterSlug": "heaps-and-priority-queues",
 "hue": "green",
 "subtopic": "Greedy + heap scheduling",
 "weight": 15,
 "technique": "Use the most plentiful letter unless it makes three in a row",
 "description": "Build the longest string using at most a 'a's, b 'b's and c 'c's with no \"aaa\", \"bbb\" or \"ccc\" inside. Return any longest one.",
 "problem": [
  "Build the longest string using at most a 'a's, b 'b's and c 'c's with no \"aaa\", \"bbb\" or \"ccc\" inside. Return any longest one.",
  "Spend the most plentiful letter first, since it's the one most likely to be stranded. When it would make three in a row, put one copy of the next letter in between and try again."
 ],
 "constraints": [
  "0 ≤ a, b, c ≤ 100; a + b + c &gt; 0."
 ],
 "example": "a = 1, b = 1, c = 7 → \"ccaccbcc\"\na = 7, b = 1, c = 0 → \"aabaa\"",
 "exampleNote": "Other answers of the same length are fine.",
 "approachCount": 2,
 "best": {
  "time": "O(a + b + c)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Reorganize String",
  "url": "/notes/dsa/heaps-and-priority-queues/reorganize-string/"
 },
 "next": {
  "title": "Single-Threaded CPU",
  "url": "/notes/dsa/heaps-and-priority-queues/single-threaded-cpu/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort the three counts every step" time="O(a + b + c)" space="O(a + b + c)" >}}
<p><b>Idea.</b> each step, sort the three counts and take the first letter that still has copies and wouldn't make three in a row.</p>

<ol><li>Sort (count, letter) descending.</li><li>First usable letter → append, decrement.</li><li>None usable → done.</li></ol>

```swift
func longestDiverseString(_ a: Int, _ b: Int, _ c: Int) -> String {
    var left: [(n: Int, ch: Character)] = [(a, "a"), (b, "b"), (c, "c")]
    var out: [Character] = []
    while true {
        left.sort { $0.n > $1.n }
        var pick = -1
        for i in 0..<3 where left[i].n > 0 {
            let ch = left[i].ch, m = out.count
            if m >= 2 && out[m - 1] == ch && out[m - 2] == ch {
                continue  // would make three in a row
            }
            pick = i; break
        }
        if pick < 0 { return String(out) }
        out.append(left[pick].ch); left[pick].n -= 1
    }
}
```

<p class="dsa-note">Sorting three items is constant time, so this is linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Max-heap: step aside when blocked" time="O(a + b + c)" space="O(1)" >}}
<p><b>Idea.</b> pop the most plentiful letter. If it's blocked, pop the second, write one of it, and push both back. If nothing else is left, stop.</p>

<ol><li>Heap of (count, letter) with count &gt; 0.</li><li>Top not blocked → write it, push back count − 1.</li><li>Blocked → write the second instead; push both back.</li><li>Blocked with no second → done.</li></ol>

```swift
func longestDiverseString(_ a: Int, _ b: Int, _ c: Int) -> String {
    var h = Heap<(Int, Character)> { $0.0 > $1.0 }
    let start: [(Int, Character)] = [(a, "a"), (b, "b"), (c, "c")]
    for (n, ch) in start where n > 0 { h.push((n, ch)) }
    var out: [Character] = []
    while let first = h.pop() {
        let m = out.count
        if m >= 2 && out[m - 1] == first.1 && out[m - 2] == first.1 {
            guard let second = h.pop() else { break }  // stuck
            out.append(second.1)
            if second.0 > 1 { h.push((second.0 - 1, second.1)) }
            h.push(first)  // retry it next round
        } else {
            out.append(first.1)
            if first.0 > 1 { h.push((first.0 - 1, first.1)) }
        }
    }
    return String(out)
}
```

<p class="dsa-note">The same rule as approach 1; the heap version scales to any alphabet.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">a = 7, b = 1, c = 0 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Heap</th><th>Top</th><th>Blocked?</th><th>Write</th><th>out</th></tr></thead><tbody><tr><td>a7 b1</td><td class=mono>a</td><td class=mono>no</td><td class=mono>a</td><td class=mono>a</td></tr><tr><td>a6 b1</td><td class=mono>a</td><td class=mono>no</td><td class=mono>a</td><td class=mono>aa</td></tr><tr><td>a5 b1</td><td class=mono>a</td><td class=mono>yes</td><td class=mono>b</td><td class=mono>aab</td></tr><tr><td>a5</td><td class=mono>a</td><td class=mono>no</td><td class=mono>a</td><td class=mono>aaba</td></tr><tr><td>a4</td><td class=mono>a</td><td class=mono>no</td><td class=mono>a</td><td class=mono>aabaa</td></tr><tr class="hit"><td>a3</td><td class=mono>a</td><td class=mono>yes, no second</td><td class=mono>stop</td><td class=mono>aabaa ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort 3 each step</td><td>O(n)</td><td>O(n)</td><td>Fine for 3 letters</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Max-heap</td><td>O(n log σ)</td><td>O(σ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Build a string with a "no run longer than r" rule → greedy on the <b>most remaining</b>, sidestep with the runner-up.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Two counts are zero → at most two copies · one huge count · all equal.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/reorganize-string/">#767 Reorganize String</a> · <a href="/notes/dsa/heaps-and-priority-queues/task-scheduler/">#621 Task Scheduler</a> · #984 String Without AAA or BBB</p></div><div class="tk hue-green"><span class="num">In one line</span><p>pop max; blocked → write the second, push both back; none → stop.</p></div></div>
