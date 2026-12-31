---
{
 "title": "Jump Game",
 "lc": 55,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Reachability"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Reachability",
 "weight": 5,
 "technique": "Track the farthest reachable index",
 "description": "From index i you may jump up to nums[i] steps forward. Starting at 0, can you reach the last index?",
 "problem": [
  "From index i you may jump up to <code>nums[i]</code> steps forward. Starting at 0, can you reach the last index?",
  "The reachable indices always form a prefix 0…far: if you can reach far, you can reach everything before it. So keep only far. If the scan ever reaches an index beyond far, you are stuck."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 10⁵."
 ],
 "example": "[2, 3, 1, 1, 4] → true\n[3, 2, 1, 0, 4] → false",
 "exampleNote": "Second: every path lands on the 0 at index 3.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Queue Reconstruction by Height",
  "url": "/notes/dsa/greedy/queue-reconstruction-by-height/"
 },
 "next": {
  "title": "Jump Game II",
  "url": "/notes/dsa/greedy/jump-game-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Mark reachable indices" time="O(n · max jump)" space="O(n)" >}}
<p><b>Idea.</b> from every reachable index, mark all the indices it can jump to.</p>

<ol><li>ok[0] = true.</li><li>For each reachable i, mark i + 1 … i + nums[i].</li><li>Return ok[n − 1].</li></ol>

```swift
func canJump(_ nums: [Int]) -> Bool {
    let n = nums.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    for i in 0..<n where ok[i] {
        let end = min(i + nums[i], n - 1)
        if i < end {
            for j in (i + 1)...end { ok[j] = true }
        }
    }
    return ok[n - 1]
}
```

<p class="dsa-note">Revisits the same indices many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Move the goal backwards" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> start with the goal at the end. Any index that can jump to the goal becomes the new goal. At the end, ask whether the goal moved to 0.</p>

<ol><li>goal = n − 1.</li><li>For i from n − 2 down: if i + nums[i] ≥ goal, goal = i.</li><li>Return goal == 0.</li></ol>

```swift
func canJump(_ nums: [Int]) -> Bool {
    var goal = nums.count - 1
    for i in stride(from: nums.count - 2, through: 0, by: -1)
    where i + nums[i] >= goal {
        goal = i                        // i can reach the goal
    }
    return goal == 0
}
```

<p class="dsa-note">Same answer, read from the other end.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Farthest reach, forward" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> walk forward keeping the farthest index reachable so far. An index beyond it can't be reached, and neither can anything after.</p>

<ol><li>far = 0.</li><li>For each i: if i &gt; far, return false; far = max(far, i + nums[i]).</li><li>Return true.</li></ol>

```swift
func canJump(_ nums: [Int]) -> Bool {
    var far = 0
    for i in nums.indices {
        if i > far { return false }     // stuck before i
        far = max(far, i + nums[i])
    }
    return true
}
```

<p class="dsa-note">Can also stop early once far ≥ n − 1.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[3, 2, 1, 0, 4] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>nums[i]</th><th>i > far?</th><th>far</th></tr></thead><tbody><tr><td>0</td><td>3</td><td>no</td><td>3</td></tr><tr><td>1</td><td>2</td><td>no</td><td>3</td></tr><tr><td>2</td><td>1</td><td>no</td><td>3</td></tr><tr><td>3</td><td>0</td><td>no</td><td>3</td></tr><tr class="hit"><td>4</td><td>4</td><td>4 > 3 yes</td><td>false ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Mark reachable</td><td>O(n·k)</td><td>O(n)</td><td>Small jumps</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Goal backwards</td><td>O(n)</td><td>O(1)</td><td>Also natural</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Farthest forward</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Can you reach the end?" with jump lengths → reachable set is a prefix; track only <b>the farthest index</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Single element → true · nums[0] = 0 with n &gt; 1 → false · zeros you can jump over are harmless.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/jump-game-ii/">#45 Jump Game II</a> · #1306 Jump Game III · <a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>far = 0; for i: if i &gt; far return false; far = max(far, i + nums[i]).</p></div></div>
