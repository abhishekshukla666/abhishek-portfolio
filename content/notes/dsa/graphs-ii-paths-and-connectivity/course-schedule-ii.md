---
{
 "title": "Course Schedule II",
 "lc": 210,
 "difficulty": "Medium",
 "tags": [
  "Topological sort",
  "Kahn",
  "DFS"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 1,
 "technique": "Take courses whose prerequisites are all done",
 "description": "prerequisites[i] = [a, b] means take b before a. Return any order that finishes all numCourses courses, or [] if a cycle makes that impossible.",
 "problem": [
  "prerequisites[i] = [a, b] means take b before a. Return any order that finishes all numCourses courses, or [] if a cycle makes that impossible.",
  "This is a topological order of a directed graph b → a. Kahn's algorithm repeatedly takes a course with no unmet prerequisites; DFS outputs a course after everything that depends on it, so the reversed finish order works. Both detect a cycle."
 ],
 "constraints": [
  "1 ≤ numCourses ≤ 2000; pairs are distinct."
 ],
 "example": "4, [[1, 0], [2, 0], [3, 1], [3, 2]]\n→ [0, 1, 2, 3] (or [0, 2, 1, 3])\n2, [[1, 0], [0, 1]] → []",
 "exampleNote": "Course 3 needs both 1 and 2.",
 "approachCount": 2,
 "best": {
  "time": "O(V + E)",
  "space": "O(V + E)"
 },
 "prev": null,
 "next": {
  "title": "Parallel Courses",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/parallel-courses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with three states, reversed post-order" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> visit a course, then everything after it; append it once all its dependents are finished. Meeting a course that is still "in progress" means a cycle.</p>

<ol><li>state 0 = new, 1 = on the stack, 2 = done.</li><li>Neighbour in state 1 → cycle → [].</li><li>Append on finish; reverse at the end.</li></ol>

```swift
func findOrder(_ numCourses: Int,
               _ prerequisites: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: numCourses)
    for p in prerequisites { adj[p[1]].append(p[0]) }  // b → a
    var state = [Int](repeating: 0, count: numCourses), order: [Int] = []
    func dfs(_ u: Int) -> Bool {  // false = found a cycle
        state[u] = 1
        for v in adj[u] {
            if state[v] == 1 { return false }
            if state[v] == 0 && !dfs(v) { return false }
        }
        state[u] = 2; order.append(u)
        return true
    }
    for u in 0..<numCourses where state[u] == 0 {
        if !dfs(u) { return [] }
    }
    return order.reversed()
}
```

<p class="dsa-note">Recursion depth can reach V = 2000; fine in practice.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Kahn's algorithm (BFS on in-degrees)" time="O(V + E)" space="O(V + E)" >}}
<p><b>Idea.</b> count unmet prerequisites per course. Queue every course at 0; taking one lowers its dependents' counts, and any that reach 0 join the queue. If fewer than V courses come out, a cycle blocked the rest.</p>

<ol><li>indeg[a] += 1 for each b → a.</li><li>Queue all indeg 0; pop u, decrement its neighbours.</li><li>Queue length == V ? queue : [].</li></ol>

```swift
func findOrder(_ numCourses: Int,
               _ prerequisites: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: numCourses)
    var indeg = [Int](repeating: 0, count: numCourses)
    for p in prerequisites { adj[p[1]].append(p[0]); indeg[p[0]] += 1 }
    var q = (0..<numCourses).filter { indeg[$0] == 0 }, head = 0
    while head < q.count {
        let u = q[head]; head += 1
        for v in adj[u] {
            indeg[v] -= 1
            if indeg[v] == 0 { q.append(v) }  // all its prereqs done
        }
    }
    return q.count == numCourses ? q : []  // short → cycle
}
```

<p class="dsa-note">The queue itself is the order.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">4, [[1, 0], [2, 0], [3, 1], [3, 2]] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>In-degrees after (0 1 2 3)</th><th>Queue</th></tr></thead><tbody><tr><td>start</td><td>0 1 1 2</td><td>0</td></tr><tr><td>0</td><td>· 0 0 2</td><td>1 2</td></tr><tr><td>1</td><td>· · 0 1</td><td>2</td></tr><tr><td>2</td><td>· · · 0</td><td>3</td></tr><tr class="hit"><td>3</td><td></td><td>order 0 1 2 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>DFS post-order</td><td>O(V + E)</td><td>O(V + E)</td><td>Recursion is natural</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Kahn</td><td>O(V + E)</td><td>O(V + E)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Order tasks with dependencies" / "can all be finished?" → <b>topological sort</b> (Kahn or DFS), which also detects cycles.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No prerequisites → any order · self-dependency cycle · disconnected courses.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#207 Course Schedule · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/parallel-courses/">#1136 Parallel Courses</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/alien-dictionary/">#269 Alien Dictionary</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>indeg; queue zeros; pop → decrement neighbours, queue new zeros; count == V or [].</p></div></div>
