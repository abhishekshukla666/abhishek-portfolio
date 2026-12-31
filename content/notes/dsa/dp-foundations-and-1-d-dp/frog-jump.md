---
{
 "title": "Frog Jump",
 "lc": 403,
 "difficulty": "Hard",
 "tags": [
  "DP on (stone, last jump)",
  "Hash map"
 ],
 "chapter": "DP Foundations and 1-D DP",
 "chapterNum": "26",
 "chapterSlug": "dp-foundations-and-1-d-dp",
 "hue": "coral",
 "subtopic": "More 1-D DP",
 "weight": 10,
 "technique": "State = where you are and how far you last jumped",
 "description": "stones lists positions in increasing order, starting at 0. The first jump must be 1; after a jump of k the next must be k − 1, k or k + 1, forward only, la",
 "problem": [
  "stones lists positions in increasing order, starting at 0. The first jump must be 1; after a jump of k the next must be k − 1, k or k + 1, forward only, landing on a stone. Can the frog reach the last stone?",
  "Position alone isn't enough: the allowed next jumps depend on the last jump. So the state is (stone, last jump). Either search those states with memoisation, or record for every stone the set of jump sizes that can land on it."
 ],
 "constraints": [
  "2 ≤ n ≤ 2000; positions up to 2³¹ − 1; stones[0] = 0."
 ],
 "example": "[0, 1, 3, 5, 6, 8, 12, 17] → true\n[0, 1, 2, 3, 4, 8, 9, 11] → false",
 "exampleNote": "First: jumps 1, 2, 2, 3, 4, 5.",
 "approachCount": 2,
 "best": {
  "time": "O(n²)",
  "space": "O(n²)"
 },
 "prev": {
  "title": "Greatest Sum Divisible by Three",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/greatest-sum-divisible-by-three/"
 },
 "next": {
  "title": "Number of Ways to Paint N × 3 Grid",
  "url": "/notes/dsa/dp-foundations-and-1-d-dp/number-of-ways-to-paint-n-3-grid/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Memoised DFS on (stone, jump)" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> from stone i with last jump k, try k − 1, k, k + 1 to stones that exist. Cache failures and successes per state.</p>

<ol><li>at[position] = index.</li><li>go(i, k): last stone → true; cached → return.</li><li>Try each positive j landing on a stone.</li></ol>

```swift
func canCross(_ stones: [Int]) -> Bool {
    let at = Dictionary(uniqueKeysWithValues:
                        stones.enumerated().map { ($1, $0) })
    var memo: [Int: Bool] = [:]
    func go(_ i: Int, _ k: Int) -> Bool {  // on stone i, last jump k
        if i == stones.count - 1 { return true }
        let key = i * 2001 + k
        if let v = memo[key] { return v }
        var ok = false
        for j in [k - 1, k, k + 1] where j > 0 && !ok {
            if let next = at[stones[i] + j] { ok = go(next, j) }
        }
        memo[key] = ok
        return ok
    }
    return go(0, 0)  // from 0, only j = 1 is possible
}
```

<p class="dsa-note">k never exceeds n, so i · 2001 + k is a unique key.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Jump sizes that reach each stone" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> jumps[s] = set of jump lengths that land on stone s. Process stones in order; from each, every k extends to k − 1, k, k + 1 if a stone is there.</p>

<ol><li>jumps[0] = {0}.</li><li>For s in order, k in jumps[s], j in k − 1…k + 1 (j &gt; 0): add j to jumps[s + j].</li><li>Last stone's set non-empty → true.</li></ol>

```swift
func canCross(_ stones: [Int]) -> Bool {
    var jumps: [Int: Set<Int>] = [:]  // stone → jumps landing on it
    for s in stones { jumps[s] = [] }
    jumps[0] = [0]
    for s in stones {
        for k in jumps[s]! {
            for j in [k - 1, k, k + 1] where j > 0 && jumps[s + j] != nil {
                jumps[s + j]!.insert(j)
            }
        }
    }
    return !jumps[stones.last!]!.isEmpty
}
```

<p class="dsa-note">Stones are processed left to right, so every set is complete before it's used.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[0, 1, 3, 5, 6, 8, 12, 17] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Stone</th><th>Jumps landing here</th></tr></thead><tbody><tr><td>0</td><td>{0}</td></tr><tr><td>1</td><td>{1}</td></tr><tr><td>3, 5</td><td>{2}, {2}</td></tr><tr><td>6</td><td>{1, 3}</td></tr><tr><td>8</td><td>{2, 3}</td></tr><tr><td>12</td><td>{4}</td></tr><tr class="hit"><td>17</td><td>{5} → true ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Memo DFS</td><td>O(n²)</td><td>O(n²)</td><td>Stops early on success</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sets per stone</td><td>O(n²)</td><td>O(n²)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Moves depend on the <b>previous move</b> → put it in the state: (position, last step).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>stones[1] ≠ 1 → false · two stones [0, 1] → true · big gaps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/jump-game/">#55 Jump Game</a> · #1340 Jump Game V · <a href="/notes/dsa/greedy/jump-game-vii/">#1871 Jump Game VII</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>jumps[stone] = set; from k try k − 1, k, k + 1 onto existing stones.</p></div></div>
