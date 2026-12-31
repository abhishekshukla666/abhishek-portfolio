---
{
 "title": "Parallel Courses",
 "lc": 1136,
 "difficulty": "Medium",
 "tags": [
  "Topological sort",
  "Levels",
  "Premium"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 2,
 "technique": "Each Kahn level is one semester",
 "description": "n courses (1-indexed); relations[i] = [prev, next] means prev must come before next. In one semester you can take any number of courses whose prerequisites",
 "problem": [
  "n courses (1-indexed); relations[i] = [prev, next] means prev must come before next. In one semester you can take any number of courses whose prerequisites are done. Return the minimum number of semesters, or −1 if impossible.",
  "Take everything available each semester. That's Kahn's algorithm processed level by level: the number of levels is the length of the longest dependency chain, which is the answer."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000; up to 5000 relations.",
  "LeetCode Premium problem."
 ],
 "example": "n = 3, [[1, 3], [2, 3]] → 2\nn = 3, [[1, 2], [2, 3], [3, 1]] → -1",
 "exampleNote": "First: take 1 and 2, then 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n + E)",
  "space": "O(n + E)"
 },
 "prev": {
  "title": "Course Schedule II",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/"
 },
 "next": {
  "title": "Find All Possible Recipes from Given Supplies",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/find-all-possible-recipes-from-given-supplies/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Each semester, scan for ready courses" time="O(n · (n + E))" space="O(n)" >}}
<p><b>Idea.</b> repeatedly collect every untaken course whose prerequisites are all taken, take them together, count a semester. No ready course while some remain → a cycle.</p>

<ol><li>ready = untaken courses with all prev taken.</li><li>Empty → −1.</li><li>Take them; semesters += 1.</li></ol>

```swift
func minimumSemesters(_ n: Int, _ relations: [[Int]]) -> Int {
    var done = [Bool](repeating: false, count: n + 1)
    var taken = 0, semesters = 0
    while taken < n {
        let ready = (1...n).filter { c in
            !done[c] && relations.allSatisfy { $0[1] != c || done[$0[0]] }
        }
        if ready.isEmpty { return -1 }  // blocked by a cycle
        for c in ready { done[c] = true }
        taken += ready.count; semesters += 1
    }
    return semesters
}
```

<p class="dsa-note">Rescans all relations every semester.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Kahn's algorithm, level by level" time="O(n + E)" space="O(n + E)" >}}
<p><b>Idea.</b> start with all courses of in-degree 0 as semester 1. Each level's courses unlock the next level. Count levels and courses taken.</p>

<ol><li>cur = in-degree 0 courses.</li><li>While cur: semesters += 1; build next from neighbours reaching 0.</li><li>taken == n ? semesters : −1.</li></ol>

```swift
func minimumSemesters(_ n: Int, _ relations: [[Int]]) -> Int {
    var adj = [[Int]](repeating: [], count: n + 1)
    var indeg = [Int](repeating: 0, count: n + 1)
    for r in relations { adj[r[0]].append(r[1]); indeg[r[1]] += 1 }
    var cur = (1...n).filter { indeg[$0] == 0 }
    var semesters = 0, taken = 0
    while !cur.isEmpty {
        semesters += 1; taken += cur.count
        var next: [Int] = []
        for u in cur {
            for v in adj[u] {
                indeg[v] -= 1
                if indeg[v] == 0 { next.append(v) }
            }
        }
        cur = next
    }
    return taken == n ? semesters : -1
}
```

<p class="dsa-note">Equivalent to the longest path in the DAG.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3, [[1, 3], [2, 3]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Semester</th><th>Take</th><th>Unlocked next</th></tr></thead><tbody><tr><td>1</td><td>1, 2</td><td>3</td></tr><tr class="hit"><td>2</td><td>3</td><td>none → 2 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan each semester</td><td>O(n · (n + E))</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Kahn by levels</td><td>O(n + E)</td><td>O(n + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Minimum rounds when independent tasks run in parallel" → <b>Kahn level by level</b> (longest chain).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No relations → 1 · a cycle → −1 · one long chain → n.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · #2050 Parallel Courses III · #1494 Parallel Courses II</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Kahn with levels; answer = number of levels if all taken, else −1.</p></div></div>
