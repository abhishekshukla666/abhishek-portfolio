---
{
 "title": "Time Needed to Inform All Employees",
 "lc": 1376,
 "difficulty": "Medium",
 "tags": [
  "Tree DFS",
  "BFS"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Graph DFS",
 "weight": 11,
 "technique": "Answer = the costliest root-to-leaf path",
 "description": "n employees form a tree under headID (manager[i] is i's boss, −1 for the head). A manager needs informTime[i] minutes to tell all direct reports at once. R",
 "problem": [
  "n employees form a tree under headID (manager[i] is i's boss, −1 for the head). A manager needs informTime[i] minutes to tell all direct reports at once. Return the minutes until everyone knows.",
  "News reaches an employee after the sum of informTime along the chain of managers above them. Everyone is informed when the slowest such chain finishes, so the answer is the maximum root-to-leaf sum of manager times."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; informTime[i] = 0 exactly when i has no reports."
 ],
 "example": "n = 7, headID = 6\nmanager    = [1, 2, 3, 4, 5, 6, -1]\ninformTime = [0, 6, 5, 4, 3, 2, 1]\n→ 21",
 "exampleNote": "A single chain 6 → 5 → … → 0: 1 + 2 + 3 + 4 + 5 + 6.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Employee Importance",
  "url": "/notes/dsa/graphs-i-traversal/employee-importance/"
 },
 "next": {
  "title": "Longest Path With Different Adjacent Characters",
  "url": "/notes/dsa/graphs-i-traversal/longest-path-with-different-adjacent-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Walk up from every leaf" time="O(n · h)" space="O(1)" >}}
<p><b>Idea.</b> for each employee with no reports, add up informTime of every manager above them.</p>

<ol><li>Leaves: informTime[i] == 0.</li><li>Follow manager[] to −1, summing informTime.</li><li>Return the largest sum.</li></ol>

```swift
func numOfMinutes(_ n: Int, _ headID: Int, _ manager: [Int],
                  _ informTime: [Int]) -> Int {
    var best = 0
    for i in 0..<n where informTime[i] == 0 {  // leaves only
        var t = 0, cur = manager[i]
        while cur != -1 { t += informTime[cur]; cur = manager[cur] }
        best = max(best, t)
    }
    return best
}
```

<p class="dsa-note">h = tree height; a long chain makes this quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Children lists + BFS from the head" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> turn manager[] into children lists. BFS from the head carrying the time news arrives; a child hears at its manager's time plus the manager's informTime.</p>

<ol><li>kids[manager[i]].append(i).</li><li>Queue (head, 0); pop (u, t); best = max(best, t).</li><li>Queue (v, t + informTime[u]) for each child.</li></ol>

```swift
func numOfMinutes(_ n: Int, _ headID: Int, _ manager: [Int],
                  _ informTime: [Int]) -> Int {
    var kids = [[Int]](repeating: [], count: n)
    for i in 0..<n where manager[i] != -1 { kids[manager[i]].append(i) }
    var q = [(headID, 0)], head = 0, best = 0  // (employee, time)
    while head < q.count {
        let (u, t) = q[head]; head += 1
        best = max(best, t)
        for v in kids[u] { q.append((v, t + informTime[u])) }
    }
    return best
}
```

<p class="dsa-note">Each employee is processed once; no recursion depth issues.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop (u, t)</th><th>Child</th><th>Child hears at</th></tr></thead><tbody><tr><td>(6, 0)</td><td>5</td><td>0 + 1 = 1</td></tr><tr><td>(5, 1)</td><td>4</td><td>1 + 2 = 3</td></tr><tr><td>(4, 3)</td><td>3</td><td>6</td></tr><tr><td>(3, 6), (2, 10)</td><td>2, 1</td><td>10, 15</td></tr><tr><td>(1, 15)</td><td>0</td><td>15 + 6 = 21</td></tr><tr class="hit"><td>(0, 21)</td><td></td><td>best = 21 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Walk up from leaves</td><td>O(n · h)</td><td>O(1)</td><td>No extra structure</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Children + BFS</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Parent array + "time for something to reach everyone" → build children, <b>max root-to-leaf path sum</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 · a star (head informs everyone) · a long chain.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/employee-importance/">#690 Employee Importance</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/network-delay-time/">#743 Network Delay Time</a> · <a href="/notes/dsa/binary-tree/maximum-depth-of-binary-tree/">#104 Maximum Depth of Binary Tree</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>kids from manager[]; BFS (u, t) → children get t + informTime[u]; answer = max t.</p></div></div>
