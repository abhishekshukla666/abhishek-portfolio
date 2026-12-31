---
{
 "title": "Split Array into Consecutive Subsequences",
 "lc": 659,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Hash map",
  "Counting"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Running balance and grouping",
 "weight": 9,
 "technique": "Extend an existing run before starting a new one",
 "description": "nums is sorted. Can it be split into subsequences that are each consecutive increasing runs of length at least 3?",
 "problem": [
  "<code>nums</code> is sorted. Can it be split into subsequences that are each consecutive increasing runs of length at least 3?",
  "For each number x, extending a run that ends at x − 1 is always at least as good as starting a new run. If no run ends at x − 1, x must start a new run, and that run needs x + 1 and x + 2 right away."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁴; −1000 ≤ nums[i] ≤ 1000; sorted ascending."
 ],
 "example": "[1, 2, 3, 3, 4, 5] → true\n[1, 2, 3, 3, 4, 4, 5, 5] → true\n[1, 2, 3, 4, 4, 5] → false",
 "exampleNote": "First: 1 2 3 and 3 4 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Gas Station",
  "url": "/notes/dsa/greedy/gas-station/"
 },
 "next": {
  "title": "Avoid Flood in The City",
  "url": "/notes/dsa/greedy/avoid-flood-in-the-city/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Chains" hue="blue" title="Chains by end value, extend the shortest" time="O(n · k)" space="O(n)" >}}
<p><b>Idea.</b> keep, for each value, the lengths of chains ending there. Add x to the shortest chain ending at x − 1 (the one most in need), or start a chain of length 1.</p>

<ol><li>ends[v] = lengths of chains ending at v.</li><li>x: if a chain ends at x − 1, take the shortest, move it to x with length + 1.</li><li>Otherwise new chain [x]. At the end, all lengths ≥ 3?</li></ol>

```swift
func isPossible(_ nums: [Int]) -> Bool {
    var ends: [Int: [Int]] = [:]    // value -> chain lengths
    for x in nums {
        var len = 1
        if var prev = ends[x - 1], let m = prev.min() {
            prev.remove(at: prev.firstIndex(of: m)!)  // shortest
            ends[x - 1] = prev
            len = m + 1
        }
        ends[x, default: []].append(len)
    }
    return ends.values.allSatisfy { $0.allSatisfy { $0 >= 3 } }
}
```

<p class="dsa-note">Finding the shortest is a linear min here; a heap would make it O(n log n).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Counts left + chains waiting for the next number" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> <code>left[x]</code> = copies of x not yet used; <code>tails[x]</code> = runs (length ≥ 3) ending at x that want x + 1. Each x extends a waiting run if possible, else starts x, x + 1, x + 2 at once, else fails.</p>

<ol><li>Count every value in left.</li><li>For each x still left: use it.</li><li>tails[x − 1] &gt; 0 → move that run to x. Else if x + 1 and x + 2 are left → take them, tails[x + 2] += 1. Else false.</li></ol>

```swift
func isPossible(_ nums: [Int]) -> Bool {
    var left: [Int: Int] = [:], tails: [Int: Int] = [:]
    for x in nums { left[x, default: 0] += 1 }
    for x in nums where left[x, default: 0] > 0 {
        left[x]! -= 1
        if tails[x - 1, default: 0] > 0 {   // extend a run
            tails[x - 1]! -= 1
            tails[x, default: 0] += 1
        } else if left[x + 1, default: 0] > 0,
                  left[x + 2, default: 0] > 0 {
            left[x + 1]! -= 1               // start x, x+1, x+2
            left[x + 2]! -= 1
            tails[x + 2, default: 0] += 1
        } else {
            return false
        }
    }
    return true
}
```

<p class="dsa-note">Starting a run immediately with three numbers means no run is ever left too short.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[1, 2, 3, 3, 4, 4, 5, 5] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>Action</th><th>tails after</th></tr></thead><tbody><tr><td>1</td><td class=mono>start 1 2 3</td><td class=mono>{3: 1}</td></tr><tr><td>3</td><td class=mono>start 3 4 5</td><td class=mono>{3: 1, 5: 1}</td></tr><tr><td>4</td><td class=mono>extend run ending at 3</td><td class=mono>{4: 1, 5: 1}</td></tr><tr class="hit"><td>5</td><td class=mono>extend run ending at 4</td><td class=mono>{5: 2} → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">x = 2, 4 (first copy) and 5 (first copy) were already used when their runs started.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Chains, shortest first</td><td>O(n·k)</td><td>O(n)</td><td>Shows the idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>left + tails</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split a sorted multiset into <b>consecutive runs of length ≥ k</b> → extend a waiting run first, otherwise start a full-length run at once.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Fewer than 3 numbers → false · duplicates force parallel runs · gaps in values break runs.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#846 Hand of Straights · #1296 Divide Array in Sets of K Consecutive Numbers · #2007 Find Original Array From Doubled Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each x left: extend tails[x − 1]; else take x + 1, x + 2 and add tails[x + 2]; else false.</p></div></div>
