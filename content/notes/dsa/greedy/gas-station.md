---
{
 "title": "Gas Station",
 "lc": 134,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Running balance"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Running balance and grouping",
 "weight": 8,
 "technique": "Reset the start after the tank goes negative",
 "description": "Stations on a circle give gas[i]; driving to the next costs cost[i]. Return the start index from which you can drive round once, or −1. The answer is uniqu",
 "problem": [
  "Stations on a circle give <code>gas[i]</code>; driving to the next costs <code>cost[i]</code>. Return the start index from which you can drive round once, or −1. The answer is unique if it exists.",
  "If the total gas is at least the total cost, some start works. Run a tank from a candidate start; if it goes negative at i, no start between the candidate and i can work either (each began with a non-negative tank and still failed). So restart from i + 1."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 0 ≤ gas[i], cost[i] ≤ 10⁴."
 ],
 "example": "gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2] → 3\ngas = [2, 3, 4], cost = [3, 4, 3] → −1",
 "exampleNote": "From 3: tank 3, 6, 4, 2, 0.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Jump Game VII",
  "url": "/notes/dsa/greedy/jump-game-vii/"
 },
 "next": {
  "title": "Split Array into Consecutive Subsequences",
  "url": "/notes/dsa/greedy/split-array-into-consecutive-subsequences/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Simulate from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> try each start, drive round, and stop as soon as the tank goes negative.</p>

<ol><li>For each start: tank += gas − cost around the circle.</li><li>Return the first start that never goes negative.</li></ol>

```swift
func canCompleteCircuit(_ gas: [Int], _ cost: [Int]) -> Int {
    let n = gas.count
    for start in 0..<n {
        var tank = 0, ok = true
        for k in 0..<n {
            let i = (start + k) % n
            tank += gas[i] - cost[i]
            if tank < 0 { ok = false; break }
        }
        if ok { return start }
    }
    return -1
}
```

<p class="dsa-note">10¹⁰ steps at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One pass with a reset" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> track the total balance and a running tank. When the tank drops below 0 at i, the start must be after i.</p>

<ol><li>total and tank add gas[i] − cost[i].</li><li>tank &lt; 0 → start = i + 1, tank = 0.</li><li>Return start if total ≥ 0, else −1.</li></ol>

```swift
func canCompleteCircuit(_ gas: [Int], _ cost: [Int]) -> Int {
    var total = 0, tank = 0, start = 0
    for i in gas.indices {
        let d = gas[i] - cost[i]
        total += d
        tank += d
        if tank < 0 {                   // nothing up to i works
            start = i + 1
            tank = 0
        }
    }
    return total >= 0 ? start : -1
}
```

<p class="dsa-note">No need to wrap around: total ≥ 0 guarantees the last start completes the circle.</p><p class="dsa-why"><b>Why skip all of start…i?</b> Starting at any k in between means arriving at k with tank ≥ 0 and dropping that gas, which can only make the failure at i come sooner.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">gas [1,2,3,4,5], cost [3,4,5,1,2] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>d</th><th>tank</th><th>start</th><th>total</th></tr></thead><tbody><tr><td>0</td><td>−2</td><td>−2 → 0</td><td>1</td><td>−2</td></tr><tr><td>1</td><td>−2</td><td>−2 → 0</td><td>2</td><td>−4</td></tr><tr><td>2</td><td>−2</td><td>−2 → 0</td><td>3</td><td>−6</td></tr><tr><td>3</td><td>3</td><td>3</td><td>3</td><td>−3</td></tr><tr class="hit"><td>4</td><td>3</td><td>6</td><td>3</td><td>0 ≥ 0 → 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Reset on negative</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Circular route with a <b>running balance</b> that must stay ≥ 0 → one pass; a negative balance rules out every start so far.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>total &lt; 0 → −1 · single station with gas ≥ cost → 0 · start can be the last index.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · #2202 Maximize the Topmost Element After K Moves · <a href="/notes/dsa/prefix-sum/car-pooling/">#1094 Car Pooling</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>total += d; tank += d; tank &lt; 0 → start = i + 1, tank = 0; answer total ≥ 0 ? start : −1.</p></div></div>
