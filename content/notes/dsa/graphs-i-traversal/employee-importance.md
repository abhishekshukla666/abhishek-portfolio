---
{
 "title": "Employee Importance",
 "lc": 690,
 "difficulty": "Medium",
 "tags": [
  "Graph DFS",
  "BFS",
  "Hash map"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "Graph DFS",
 "weight": 10,
 "technique": "Index employees by id, then sum the subtree",
 "description": "Each Employee has an id, an importance value and a list of direct subordinates' ids. Return the total importance of employee id and everyone under them, di",
 "problem": [
  "Each Employee has an id, an importance value and a list of direct subordinates' ids. Return the total importance of employee id and everyone under them, directly or indirectly.",
  "The org chart is a tree given as id references. The work is a subtree sum; what makes it fast is looking employees up by id in O(1) instead of searching the array each time."
 ],
 "constraints": [
  "1 ≤ n ≤ 2000; ids are unique; no cycles."
 ],
 "example": "[[1, 5, [2, 3]],\n [2, 3, []],\n [3, 3, []]], id = 1 → 11",
 "exampleNote": "5 + 3 + 3.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "All Paths From Source to Target",
  "url": "/notes/dsa/graphs-i-traversal/all-paths-from-source-to-target/"
 },
 "next": {
  "title": "Time Needed to Inform All Employees",
  "url": "/notes/dsa/graphs-i-traversal/time-needed-to-inform-all-employees/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS with a linear search per id" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> find the employee by scanning the array, add their importance and recurse into subordinates.</p>

<ol><li>e = employees.first { $0.id == id }.</li><li>importance + sum of total(sub).</li></ol>

```swift
func getImportance(_ employees: [Employee], _ id: Int) -> Int {
    let e = employees.first { $0.id == id }!
    return e.importance + e.subordinates.reduce(0) {
        $0 + getImportance(employees, $1)
    }
}
```

<p class="dsa-note">Each lookup scans the whole list.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Dictionary + BFS" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> build id → employee once, then walk the subtree with a queue, adding importance as you go.</p>

<ol><li>byId = Dictionary(uniqueKeysWithValues:).</li><li>Queue id; pop, add importance, queue subordinates.</li></ol>

```swift
func getImportance(_ employees: [Employee], _ id: Int) -> Int {
    let byId = Dictionary(uniqueKeysWithValues:
                          employees.map { ($0.id, $0) })
    var q = [id], head = 0, total = 0
    while head < q.count {
        let e = byId[q[head]]!; head += 1
        total += e.importance
        q += e.subordinates
    }
    return total
}
```

<p class="dsa-note">A recursive DFS over byId works just as well.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop id</th><th>Importance</th><th>Queue adds</th><th>total</th></tr></thead><tbody><tr><td>1</td><td>5</td><td>2, 3</td><td>5</td></tr><tr><td>2</td><td>3</td><td></td><td>8</td></tr><tr class="hit"><td>3</td><td>3</td><td></td><td>11 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear search</td><td>O(n²)</td><td>O(n)</td><td>Tiny inputs</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Dictionary + BFS</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Tree given as <b>id references</b> → build an id → node map first, then DFS/BFS.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Employee with no subordinates · deep chain · negative importance values.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-i-traversal/time-needed-to-inform-all-employees/">#1376 Time Needed to Inform All Employees</a> · #339 Nested List Weight Sum · #559 Maximum Depth of N-ary Tree</p></div><div class="tk hue-green"><span class="num">In one line</span><p>byId map; BFS from id summing importance, queueing subordinates.</p></div></div>
