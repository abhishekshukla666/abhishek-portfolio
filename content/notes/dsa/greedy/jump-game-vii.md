---
{
 "title": "Jump Game VII",
 "lc": 1871,
 "difficulty": "Medium",
 "tags": [
  "Sliding window",
  "Prefix count",
  "BFS"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Reachability",
 "weight": 7,
 "technique": "Count reachable indices in a sliding window",
 "description": "s is a binary string with s[0] = '0'. From i you may jump to j if i + minJump ≤ j ≤ i + maxJump and s[j] = '0'. Can you reach the last index?",
 "problem": [
  "<code>s</code> is a binary string with s[0] = '0'. From i you may jump to j if <code>i + minJump ≤ j ≤ i + maxJump</code> and s[j] = '0'. Can you reach the last index?",
  "Index i is reachable if s[i] = '0' and at least one reachable index lies in the window [i − maxJump, i − minJump]. That window slides right by one each step, so keep a running count of reachable indices inside it."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁵; 1 ≤ minJump ≤ maxJump &lt; n."
 ],
 "example": "s = \"011010\", minJump = 2, maxJump = 3 → true\ns = \"01101110\", minJump = 2, maxJump = 3 → false",
 "exampleNote": "First: 0 → 3 → 5.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Jump Game II",
  "url": "/notes/dsa/greedy/jump-game-ii/"
 },
 "next": {
  "title": "Gas Station",
  "url": "/notes/dsa/greedy/gas-station/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Mark from every reachable index" time="O(n · (maxJump − minJump))" space="O(n)" >}}
<p><b>Idea.</b> from each reachable index, mark every '0' within its jump range.</p>

<ol><li>ok[0] = true.</li><li>For reachable i: mark j in [i + minJump, i + maxJump] with s[j] = '0'.</li></ol>

```swift
func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    for i in 0..<n where ok[i] {
        let lo = i + minJump, hi = min(i + maxJump, n - 1)
        if lo > hi { continue }
        for j in lo...hi where c[j] == UInt8(ascii: "0") {
            ok[j] = true
        }
    }
    return ok[n - 1]
}
```

<p class="dsa-note">Up to 10¹⁰ steps when the range is wide.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="BFS that never rescans an index" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> ranges of later indices overlap earlier ones. Remember the farthest index already scanned and start each new range after it.</p>

<ol><li>Queue starts with 0; done = 0.</li><li>Pop i: scan j from max(i + minJump, done + 1) to min(i + maxJump, n − 1); queue the '0's.</li><li>done = max(done, that end).</li></ol>

```swift
func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var queue = [0], head = 0, done = 0    // scanned up to done
    while head < queue.count {
        let i = queue[head]; head += 1
        if i == n - 1 { return true }
        let lo = max(i + minJump, done + 1)
        let hi = min(i + maxJump, n - 1)
        if lo <= hi {
            for j in lo...hi where c[j] == UInt8(ascii: "0") {
                queue.append(j)
            }
        }
        done = max(done, hi)
    }
    return false
}
```

<p class="dsa-note">Each index is scanned once overall.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sliding window count of reachable indices" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> for each i, <code>live</code> counts reachable indices in [i − maxJump, i − minJump]. One index enters and one leaves per step.</p>

<ol><li>ok[0] = true; live = 0.</li><li>At i: add ok[i − minJump] (enters), subtract ok[i − maxJump − 1] (leaves).</li><li>ok[i] = live &gt; 0 and s[i] = '0'.</li></ol>

```swift
func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    var live = 0        // reachable in [i - maxJump, i - minJump]
    for i in 1..<n {
        if i >= minJump && ok[i - minJump] { live += 1 }
        if i > maxJump && ok[i - maxJump - 1] { live -= 1 }
        ok[i] = live > 0 && c[i] == UInt8(ascii: "0")
    }
    return ok[n - 1]
}
```

<p class="dsa-note">A prefix-sum array of ok gives the same count.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = "011010", minJump 2, maxJump 3 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Enters / leaves</th><th>live</th><th>s[i]</th><th>ok[i]</th></tr></thead><tbody><tr><td>1</td><td>—</td><td>0</td><td>1</td><td>no</td></tr><tr><td>2</td><td>+ok[0]</td><td>1</td><td>1</td><td>no</td></tr><tr><td>3</td><td>+ok[1] (no)</td><td>1</td><td>0</td><td>yes</td></tr><tr><td>4</td><td>+ok[2] (no), −ok[0]</td><td>0</td><td>1</td><td>no</td></tr><tr class="hit"><td>5</td><td>+ok[3]</td><td>1</td><td>0</td><td>yes ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Mark ranges</td><td>O(n·w)</td><td>O(n)</td><td>Narrow ranges</td></tr><tr><td><span class="dsa-dot hue-amber"></span>BFS, no rescans</td><td>O(n)</td><td>O(n)</td><td>BFS thinking</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sliding count</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Reachable if <b>any reachable index sits in a sliding range behind you</b> → keep a running count of reachable indices in that window.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Last character '1' → false at once · minJump = maxJump → fixed step · window starts once i ≥ minJump.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/greedy/jump-game/">#55 Jump Game</a> · <a href="/notes/dsa/dp-foundations-and-1-d-dp/jump-game-vi/">#1696 Jump Game VI</a> · #1306 Jump Game III</p></div><div class="tk hue-green"><span class="num">In one line</span><p>live += ok[i − minJump]; live −= ok[i − maxJump − 1]; ok[i] = live &gt; 0 && s[i] == '0'.</p></div></div>
