---
{
 "title": "Number of People Aware of a Secret",
 "lc": 2327,
 "difficulty": "Medium",
 "tags": [
  "Sliding window",
  "DP",
  "Queue of days"
 ],
 "chapter": "Queues",
 "chapterNum": "14",
 "chapterSlug": "queues",
 "hue": "purple",
 "subtopic": "Queue simulation and design",
 "weight": 9,
 "technique": "Sharers = learned in [d − forget + 1, d − delay]",
 "description": "Day 1: one person knows a secret. A person starts sharing delay days after learning (one new person per day) and forgets forget days after learning. How ma",
 "problem": [
  "Day 1: one person knows a secret. A person starts sharing delay days after learning (one new person per day) and forgets forget days after learning. How many know it at the end of day n? (mod 10⁹ + 7)",
  "Group people by the day they learned. On day d, the sharers are exactly those who learned between d − forget + 1 and d − delay: a window that slides forward one day at a time."
 ],
 "constraints": [
  "2 ≤ n ≤ 1000; 1 ≤ delay &lt; forget ≤ n."
 ],
 "example": "n = 6, delay = 2, forget = 4 → 5\nn = 4, delay = 1, forget = 3 → 6",
 "exampleNote": "A person forgets before sharing on day forget after learning.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Design Circular Deque",
  "url": "/notes/dsa/queues/design-circular-deque/"
 },
 "next": {
  "title": "Longest Continuous Subarray With Absolute Diff ≤ Limit",
  "url": "/notes/dsa/queues/longest-continuous-subarray-with-absolute-diff-limit/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="For each day, sum the sharers" time="O(n · forget)" space="O(n)" >}}
<p><b>Idea.</b> learned[d] = Σ learned[j] for the j that can share on day d. The answer is everyone who learned in the last forget days.</p>

<ol><li>learned[1] = 1.</li><li>learned[d] = Σ learned[j], j ∈ [d − forget + 1, d − delay].</li><li>Sum learned over (n − forget, n].</li></ol>

```swift
func peopleAwareOfSecret(_ n: Int, _ delay: Int,
                         _ forget: Int) -> Int {
    let mod = 1_000_000_007
    var learned = [Int](repeating: 0, count: n + 1)
    learned[1] = 1
    for d in 2...n {
        for j in stride(from: max(1, d - forget + 1),
                        through: d - delay, by: 1) {
            learned[d] = (learned[d] + learned[j]) % mod
        }
    }
    return (max(1, n - forget + 1)...n)
        .reduce(0) { ($0 + learned[$1]) % mod }
}
```

<p class="dsa-note">Recomputes overlapping windows.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Running window of sharers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the sharer count changes by two groups per day: people from day d − delay start sharing, people from day d − forget forget. Keep it as a running sum.</p>

<ol><li>share += learned[d − delay].</li><li>share −= learned[d − forget].</li><li>learned[d] = share.</li></ol>

```swift
func peopleAwareOfSecret(_ n: Int, _ delay: Int,
                         _ forget: Int) -> Int {
    let mod = 1_000_000_007
    var learned = [Int](repeating: 0, count: n + 1)
    learned[1] = 1
    var share = 0  // people able to share today
    for d in 2...n {
        if d - delay >= 1 {  // they start sharing
            share = (share + learned[d - delay]) % mod
        }
        if d - forget >= 1 {  // they forget today
            share = (share - learned[d - forget] + mod) % mod
        }
        learned[d] = share
    }
    return (max(1, n - forget + 1)...n)
        .reduce(0) { ($0 + learned[$1]) % mod }
}
```

<p class="dsa-note">Like a queue of day-groups: join at the back after delay, leave at the front after forget.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 6, delay = 2, forget = 4 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Day</th><th>+ start</th><th>− forget</th><th>share = learned[d]</th></tr></thead><tbody><tr><td>2</td><td></td><td></td><td>0</td></tr><tr><td>3</td><td>day 1 (1)</td><td></td><td>1</td></tr><tr><td>4</td><td>day 2 (0)</td><td></td><td>1</td></tr><tr><td>5</td><td>day 3 (1)</td><td>day 1 (1)</td><td>1</td></tr><tr><td>6</td><td>day 4 (1)</td><td>day 2 (0)</td><td>2</td></tr><tr class="hit"><td>Answer</td><td></td><td></td><td>days 3…6: 1 + 1 + 1 + 2 = 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sum per day</td><td>O(n · forget)</td><td>O(n)</td><td>Direct</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Running window</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Groups that join after a delay and leave after a lifetime → a <b>sliding window over days</b> with a running sum.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>delay = 1 · forget = n · the modulo on subtraction (+ mod).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a> · #2244 Minimum Rounds to Complete All Tasks</p></div><div class="tk hue-green"><span class="num">In one line</span><p>share += learned[d − delay] − learned[d − forget]; learned[d] = share; answer = last forget days.</p></div></div>
