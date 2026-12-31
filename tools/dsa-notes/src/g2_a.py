# Topic 24 · Graphs II, part A: Topological Sort and Union Find (17 problems).
# Tested in /home/claude/tests/g2_ports.py and g2_ports_b.py.

DSU_CODE = """struct DSU {  // union-find with path halving + union by size
    private var parent: [Int], size: [Int]
    private(set) var count: Int  // number of separate sets
    init(_ n: Int) {
        parent = Array(0..<n)
        size = [Int](repeating: 1, count: n)
        count = n
    }
    mutating func find(_ x: Int) -> Int {
        var x = x
        while parent[x] != x {
            parent[x] = parent[parent[x]]  // halve the path
            x = parent[x]
        }
        return x
    }
    @discardableResult
    mutating func union(_ a: Int, _ b: Int) -> Bool {
        var a = find(a), b = find(b)
        if a == b { return false }  // already joined
        if size[a] < size[b] { (a, b) = (b, a) }
        parent[b] = a; size[a] += size[b]; count -= 1
        return true
    }
    mutating func setSize(_ x: Int) -> Int { size[find(x)] }
}"""

COURSE2 = {
 "id": "course-schedule-ii", "lc": 210, "title": "Course Schedule II", "diff": "Medium",
 "tags": ["Topological sort", "Kahn", "DFS"], "tech": "Take courses whose prerequisites are all done",
 "problem": ["prerequisites[i] = [a, b] means take b before a. Return any order that finishes all numCourses courses, or [] if a cycle makes that impossible.",
             "This is a topological order of a directed graph b → a. Kahn's algorithm repeatedly takes a course with no unmet prerequisites; DFS outputs a course after everything that depends on it, so the reversed finish order works. Both detect a cycle."],
 "bullets": ["1 ≤ numCourses ≤ 2000; pairs are distinct."],
 "example": "4, [[1, 0], [2, 0], [3, 1], [3, 2]]\n→ [0, 1, 2, 3] (or [0, 2, 1, 3])\n2, [[1, 0], [0, 1]] → []",
 "example_note": "Course 3 needs both 1 and 2.",
 "approaches": [
  {"title": "DFS with three states, reversed post-order", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "visit a course, then everything after it; append it once all its dependents are finished. Meeting a course that is still \"in progress\" means a cycle.",
   "steps": ["state 0 = new, 1 = on the stack, 2 = done.", "Neighbour in state 1 → cycle → [].", "Append on finish; reverse at the end."],
   "note": "Recursion depth can reach V = 2000; fine in practice.",
   "code": """func findOrder(_ numCourses: Int,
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
}"""},
  {"title": "Kahn's algorithm (BFS on in-degrees)", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "count unmet prerequisites per course. Queue every course at 0; taking one lowers its dependents' counts, and any that reach 0 join the queue. If fewer than V courses come out, a cycle blocked the rest.",
   "steps": ["indeg[a] += 1 for each b → a.", "Queue all indeg 0; pop u, decrement its neighbours.", "Queue length == V ? queue : []."],
   "note": "The queue itself is the order.",
   "code": """func findOrder(_ numCourses: Int,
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
}"""},
 ],
 "dry": {"intro": "4, [[1, 0], [2, 0], [3, 1], [3, 2]] · approach 2",
  "headers": ["Pop", "In-degrees after (0 1 2 3)", "Queue"],
  "rows": [["start","0 1 1 2","0"],["0","· 0 0 2","1 2"],["1","· · 0 1","2"],["2","· · · 0","3"],["3","","order 0 1 2 3 ✓"]],
  "hit": 4},
 "side": [["DFS post-order", "O(V + E)", "O(V + E)", "Recursion is natural"],
          ["Kahn", "O(V + E)", "O(V + E)", "Default answer"]],
 "trigger": "\"Order tasks with dependencies\" / \"can all be finished?\" → <b>topological sort</b> (Kahn or DFS), which also detects cycles.",
 "edges": "No prerequisites → any order · self-dependency cycle · disconnected courses.",
 "related": "#207 Course Schedule · #1136 Parallel Courses · #269 Alien Dictionary",
 "recall": "indeg; queue zeros; pop → decrement neighbours, queue new zeros; count == V or [].",
}

PARALLEL = {
 "id": "parallel-courses", "lc": 1136, "title": "Parallel Courses", "diff": "Medium",
 "tags": ["Topological sort", "Levels", "Premium"], "tech": "Each Kahn level is one semester",
 "problem": ["n courses (1-indexed); relations[i] = [prev, next] means prev must come before next. In one semester you can take any number of courses whose prerequisites are done. Return the minimum number of semesters, or −1 if impossible.",
             "Take everything available each semester. That's Kahn's algorithm processed level by level: the number of levels is the length of the longest dependency chain, which is the answer."],
 "bullets": ["1 ≤ n ≤ 5000; up to 5000 relations.", "LeetCode Premium problem."],
 "example": "n = 3, [[1, 3], [2, 3]] → 2\nn = 3, [[1, 2], [2, 3], [3, 1]] → -1",
 "example_note": "First: take 1 and 2, then 3.",
 "approaches": [
  {"title": "Each semester, scan for ready courses", "time": "O(n · (n + E))", "space": "O(n)",
   "intuition": "repeatedly collect every untaken course whose prerequisites are all taken, take them together, count a semester. No ready course while some remain → a cycle.",
   "steps": ["ready = untaken courses with all prev taken.", "Empty → −1.", "Take them; semesters += 1."],
   "note": "Rescans all relations every semester.",
   "code": """func minimumSemesters(_ n: Int, _ relations: [[Int]]) -> Int {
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
}"""},
  {"title": "Kahn's algorithm, level by level", "time": "O(n + E)", "space": "O(n + E)",
   "intuition": "start with all courses of in-degree 0 as semester 1. Each level's courses unlock the next level. Count levels and courses taken.",
   "steps": ["cur = in-degree 0 courses.", "While cur: semesters += 1; build next from neighbours reaching 0.", "taken == n ? semesters : −1."],
   "note": "Equivalent to the longest path in the DAG.",
   "code": """func minimumSemesters(_ n: Int, _ relations: [[Int]]) -> Int {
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
}"""},
 ],
 "dry": {"intro": "n = 3, [[1, 3], [2, 3]] · approach 2",
  "headers": ["Semester", "Take", "Unlocked next"],
  "rows": [["1","1, 2","3"],["2","3","none → 2 ✓"]],
  "hit": 1},
 "side": [["Scan each semester", "O(n · (n + E))", "O(n)", "Brute force"],
          ["Kahn by levels", "O(n + E)", "O(n + E)", "Default answer"]],
 "trigger": "\"Minimum rounds when independent tasks run in parallel\" → <b>Kahn level by level</b> (longest chain).",
 "edges": "No relations → 1 · a cycle → −1 · one long chain → n.",
 "related": "#210 Course Schedule II · #2050 Parallel Courses III · #1494 Parallel Courses II",
 "recall": "Kahn with levels; answer = number of levels if all taken, else −1.",
}

RECIPES = {
 "id": "find-all-possible-recipes", "lc": 2115, "title": "Find All Possible Recipes from Given Supplies", "diff": "Medium",
 "tags": ["Topological sort", "Hash map"], "tech": "Ingredients unlock recipes; recipes become ingredients",
 "problem": ["recipes[i] needs every string in ingredients[i]. You start with unlimited supplies, and a recipe you can make becomes an ingredient too. Return all recipes you can make, in any order.",
             "Each recipe waits for a number of ingredients. Treat supplies as the starting queue: whenever an item becomes available, every recipe using it has one fewer missing ingredient, and a recipe with none missing is made and becomes available itself."],
 "bullets": ["1 ≤ recipes ≤ 100; ingredient lists ≤ 100; names are unique."],
 "example": "recipes = [bread, sandwich, burger]\nbread:    yeast, flour\nsandwich: bread, meat\nburger:   sandwich, meat, bread\nsupplies = [yeast, flour, meat]\n→ [bread, sandwich, burger]",
 "example_note": "A recipe stuck in a cycle with another recipe is never made.",
 "approaches": [
  {"title": "Repeat passes until nothing new is made", "time": "O(R² · I)", "space": "O(R + S)",
   "intuition": "keep a set of what you have; sweep over the recipes making any whose ingredients are all available. Stop when a sweep makes nothing.",
   "steps": ["have = Set(supplies).", "Sweep: unmade recipe with all ingredients in have → make it.", "Repeat until no progress."],
   "note": "Up to R sweeps of R recipes.",
   "code": """func findAllRecipes(_ recipes: [String], _ ingredients: [[String]],
                    _ supplies: [String]) -> [String] {
    var have = Set(supplies), out: [String] = []
    var made = [Bool](repeating: false, count: recipes.count)
    var progress = true
    while progress {
        progress = false
        for i in recipes.indices
        where !made[i] && ingredients[i].allSatisfy(have.contains) {
            made[i] = true; have.insert(recipes[i])
            out.append(recipes[i]); progress = true
        }
    }
    return out
}"""},
  {"title": "Kahn: count missing ingredients", "time": "O(R + I + S)", "space": "O(R + I)",
   "intuition": "need[i] = number of ingredients recipe i still lacks; usedBy[x] = recipes needing x. Pop available items from a queue seeded with the supplies; when a recipe's need hits 0 it's made and queued.",
   "steps": ["need[i] = ingredients[i].count; usedBy[x].append(i).", "Queue supplies; pop x → need[i] −= 1 for i in usedBy[x].", "need 0 → output, queue the recipe."],
   "note": "Each ingredient link is processed once.",
   "code": """func findAllRecipes(_ recipes: [String], _ ingredients: [[String]],
                    _ supplies: [String]) -> [String] {
    var need = ingredients.map(\\.count)  // still missing
    var usedBy: [String: [Int]] = [:]
    for (i, list) in ingredients.enumerated() {
        for x in list { usedBy[x, default: []].append(i) }
    }
    var q = supplies, head = 0, out: [String] = []
    while head < q.count {
        let x = q[head]; head += 1
        for i in usedBy[x] ?? [] {
            need[i] -= 1
            if need[i] == 0 { out.append(recipes[i]); q.append(recipes[i]) }
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (need: bread 2, sandwich 2, burger 3)",
  "headers": ["Pop", "Needs after", "Made"],
  "rows": [["yeast, flour","bread 0","bread"],["meat","sandwich 1, burger 2",""],["bread","sandwich 0, burger 1","sandwich"],["sandwich","burger 0","burger ✓"]],
  "hit": 3},
 "side": [["Repeated passes", "O(R² · I)", "O(R + S)", "Small input"],
          ["Kahn on needs", "O(R + I + S)", "O(R + I)", "Default answer"]],
 "trigger": "Items become available once <b>all</b> their inputs are → count missing inputs and run <b>Kahn</b> from what you start with.",
 "edges": "Recipes depending on each other in a cycle · ingredient never supplied · duplicate supply names.",
 "related": "#210 Course Schedule II · #802 Find Eventual Safe States · #1462 Course Schedule IV",
 "recall": "need[i] = missing count; BFS from supplies; need 0 → make and enqueue.",
}

COURSE4 = {
 "id": "course-schedule-iv", "lc": 1462, "title": "Course Schedule IV", "diff": "Medium",
 "tags": ["Transitive closure", "Floyd–Warshall", "Topological sort"], "tech": "Precompute who is an (indirect) prerequisite of whom",
 "problem": ["prerequisites[i] = [a, b] means a must come before b. For each query [u, v], answer whether u is a prerequisite of v, directly or through a chain.",
             "\"u reaches v in the DAG\". With many queries it pays to precompute the full reachability table (transitive closure): Floyd–Warshall in n³, or by passing ancestor sets down a topological order."],
 "bullets": ["2 ≤ n ≤ 100; up to 10⁴ queries; the graph has no cycles."],
 "example": "n = 3, prereqs [[1, 2], [1, 0], [2, 0]]\nqueries [[1, 0], [1, 2]] → [true, true]\nn = 2, [[1, 0]], [[0, 1], [1, 0]]\n→ [false, true]",
 "example_note": "1 → 2 → 0, so 1 is also a prerequisite of 0.",
 "approaches": [
  {"title": "DFS for every query", "time": "O(Q · (V + E))", "space": "O(V + E)",
   "intuition": "for each query, search from u and see whether v is reached.",
   "steps": ["Build u → v adjacency.", "Per query: stack DFS from u.", "Reached v → true."],
   "note": "Repeats work across queries.",
   "code": """func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var adj = [[Int]](repeating: [], count: n)
    for p in prerequisites { adj[p[0]].append(p[1]) }
    return queries.map { q in
        var seen: Set = [q[0]], stack = [q[0]]
        while let x = stack.popLast() {
            if x == q[1] { return true }
            for y in adj[x] where seen.insert(y).inserted { stack.append(y) }
        }
        return false
    }
}"""},
  {"title": "Floyd–Warshall reachability", "time": "O(n³ + Q)", "space": "O(n²)",
   "intuition": "reach[i][j] becomes true if i reaches k and k reaches j, for every middle course k.",
   "steps": ["reach[a][b] = true per edge.", "For k, i (if reach[i][k]), j: reach[i][j] ||= reach[k][j].", "Answer queries by lookup."],
   "note": "n ≤ 100 makes 10⁶ steps; queries are O(1).",
   "code": """func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var reach = [[Bool]](repeating: [Bool](repeating: false, count: n),
                         count: n)
    for p in prerequisites { reach[p[0]][p[1]] = true }
    for k in 0..<n {
        for i in 0..<n where reach[i][k] {
            for j in 0..<n where reach[k][j] { reach[i][j] = true }
        }
    }
    return queries.map { reach[$0[0]][$0[1]] }
}"""},
  {"title": "Ancestor sets along a topological order", "time": "O(n · E)", "space": "O(n²)",
   "intuition": "process courses in Kahn order; when an edge u → v is used, v inherits all of u's ancestors plus u itself.",
   "steps": ["Kahn order.", "On u → v: anc[v] ∪= anc[u] ∪ {u}.", "Query: u ∈ anc[v]."],
   "note": "Bitsets would make the unions fast for big n.",
   "code": """func checkIfPrerequisite(_ n: Int, _ prerequisites: [[Int]],
                         _ queries: [[Int]]) -> [Bool] {
    var adj = [[Int]](repeating: [], count: n)
    var indeg = [Int](repeating: 0, count: n)
    for p in prerequisites { adj[p[0]].append(p[1]); indeg[p[1]] += 1 }
    var anc = [Set<Int>](repeating: [], count: n)
    var q = (0..<n).filter { indeg[$0] == 0 }, head = 0
    while head < q.count {
        let u = q[head]; head += 1
        for v in adj[u] {
            anc[v].formUnion(anc[u]); anc[v].insert(u)  // inherit
            indeg[v] -= 1
            if indeg[v] == 0 { q.append(v) }
        }
    }
    return queries.map { anc[$0[1]].contains($0[0]) }
}"""},
 ],
 "dry": {"intro": "n = 3, [[1, 2], [1, 0], [2, 0]] · approach 3",
  "headers": ["Pop", "Edge", "anc after"],
  "rows": [["1","1 → 2, 1 → 0","anc[2] = {1}, anc[0] = {1}"],["2","2 → 0","anc[0] = {1, 2}"],["queries","1 ∈ anc[0]? 1 ∈ anc[2]?","true, true ✓"]],
  "hit": 2},
 "side": [["DFS per query", "O(Q · (V + E))", "O(V + E)", "Few queries"],
          ["Floyd–Warshall", "O(n³)", "O(n²)", "Default for n ≤ 100"],
          ["Ancestor sets", "O(n · E)", "O(n²)", "Sparse DAGs"]],
 "trigger": "Many \"does u reach v?\" queries on a small graph → precompute the <b>transitive closure</b>.",
 "edges": "No prerequisites → all false · long chains · repeated queries.",
 "related": "#210 Course Schedule II · #399 Evaluate Division · #1617 Count Subtrees With Max Distance Between Cities",
 "recall": "reach[i][j] |= reach[i][k] && reach[k][j]; or pass ancestor sets in topo order.",
}

SAFE_STATES = {
 "id": "find-eventual-safe-states", "lc": 802, "title": "Find Eventual Safe States", "diff": "Medium",
 "tags": ["Cycle detection", "Reverse topological sort"], "tech": "Safe = can't reach a cycle",
 "problem": ["A node is safe if every path from it ends at a terminal node (no outgoing edges). Return all safe nodes in ascending order.",
             "A node is unsafe exactly when it can reach a cycle. DFS with three states finds that directly. Or flip the edges and run Kahn from the terminal nodes: a node becomes safe once all of its outgoing edges lead to safe nodes."],
 "bullets": ["1 ≤ n ≤ 10⁴; up to 4 · 10⁴ edges; self-loops possible."],
 "example": "[[1, 2], [2, 3], [5], [0], [5], [], []]\n→ [2, 4, 5, 6]",
 "example_note": "0 → 1 → 3 → 0 is a cycle, so 0, 1, 3 are unsafe.",
 "approaches": [
  {"title": "DFS with three states", "time": "O(V + E)", "space": "O(V)",
   "intuition": "state 1 means \"on the current path\"; reaching such a node means a cycle, so everything on the path is unsafe. A node whose neighbours all finish as safe is safe (state 2). Unsafe nodes keep state 1.",
   "steps": ["safe(u): state set → return state == 2.", "Mark 1; any neighbour unsafe → false (stays 1).", "All safe → mark 2."],
   "note": "Leaving unsafe nodes at state 1 caches the bad answer too.",
   "code": """func eventualSafeNodes(_ graph: [[Int]]) -> [Int] {
    var state = [Int](repeating: 0, count: graph.count)
    func safe(_ u: Int) -> Bool {
        if state[u] != 0 { return state[u] == 2 }
        state[u] = 1  // on the path (stays 1 if unsafe)
        for v in graph[u] where !safe(v) { return false }
        state[u] = 2
        return true
    }
    return graph.indices.filter(safe)
}"""},
  {"title": "Kahn on the reversed graph", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "out[u] = how many edges leave u. Terminal nodes (out 0) are safe; for every safe v, each u pointing to v loses one unsafe-looking edge. When out[u] reaches 0, u is safe.",
   "steps": ["rev[v].append(u) for each u → v; out[u] = graph[u].count.", "Queue nodes with out 0.", "Pop v → safe; out[u] −= 1 for u in rev[v]; 0 → queue."],
   "note": "No recursion; cycle nodes never reach 0.",
   "code": """func eventualSafeNodes(_ graph: [[Int]]) -> [Int] {
    let n = graph.count
    var rev = [[Int]](repeating: [], count: n)
    var out = graph.map(\\.count)  // edges not yet known safe
    for u in 0..<n { for v in graph[u] { rev[v].append(u) } }
    var q = (0..<n).filter { out[$0] == 0 }, head = 0  // terminals
    var safe = [Bool](repeating: false, count: n)
    while head < q.count {
        let v = q[head]; head += 1
        safe[v] = true
        for u in rev[v] {
            out[u] -= 1
            if out[u] == 0 { q.append(u) }
        }
    }
    return (0..<n).filter { safe[$0] }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Pop (safe)", "Predecessors updated", "Queue adds"],
  "rows": [["5, 6","2 (out 0), 4 (out 0)","2, 4"],["2","0 (out 1), 1 (out 1)",""],["4","",""],["end","0, 1, 3 never reach 0","safe = 2, 4, 5, 6 ✓"]],
  "hit": 3},
 "side": [["Three-state DFS", "O(V + E)", "O(V)", "Shortest code"],
          ["Reverse Kahn", "O(V + E)", "O(V + E)", "No recursion"]],
 "trigger": "\"Nodes that can't reach a cycle\" → three-state DFS, or <b>Kahn backwards from sinks</b>.",
 "edges": "Self-loop → unsafe · all terminals → all safe · node pointing into a cycle.",
 "related": "#207 Course Schedule · #210 Course Schedule II · #2115 Find All Possible Recipes",
 "recall": "reverse edges; queue sinks; out[u] −= 1 per safe successor; out 0 → safe.",
}

MHT = {
 "id": "minimum-height-trees", "lc": 310, "title": "Minimum Height Trees", "diff": "Medium",
 "tags": ["Leaf trimming", "Tree centre"], "tech": "Peel leaves layer by layer; the last one or two are the centres",
 "problem": ["A tree of n nodes (as edges) can be rooted anywhere. Return every root that gives the minimum height.",
             "The best roots sit in the middle of the longest path, so there are one or two of them. Peel away all current leaves at once, repeatedly, like an onion; the last one or two nodes left are the centres."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁴; the input is a valid tree."],
 "example": "n = 6, [[3, 0], [3, 1], [3, 2],\n        [3, 4], [5, 4]] → [3, 4]\nn = 4, [[1, 0], [1, 2], [1, 3]] → [1]",
 "example_note": "In the first, the longest path 0 – 3 – 4 – 5 has two middle nodes.",
 "approaches": [
  {"title": "BFS height from every root", "time": "O(n²)", "space": "O(n)",
   "intuition": "root the tree at each node, BFS to find the height, keep the roots with the minimum.",
   "steps": ["For each s: BFS distances; height = max.", "Return all s with the smallest height."],
   "note": "Clear, but too slow for 2 · 10⁴ nodes.",
   "code": """func findMinHeightTrees(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    let heights = (0..<n).map { s -> Int in
        var d = [Int](repeating: -1, count: n), q = [s], head = 0
        d[s] = 0
        while head < q.count {
            let u = q[head]; head += 1
            for v in adj[u] where d[v] < 0 { d[v] = d[u] + 1; q.append(v) }
        }
        return d.max()!
    }
    let best = heights.min()!
    return (0..<n).filter { heights[$0] == best }
}"""},
  {"title": "Trim leaves until one or two remain", "time": "O(n)", "space": "O(n)",
   "intuition": "track each node's degree. Remove all degree-1 nodes together; their neighbours that drop to degree 1 form the next layer. Stop when at most two nodes are left.",
   "steps": ["n == 1 → [0].", "leaves = degree-1 nodes; left = n.", "While left &gt; 2: remove the layer; collect new leaves.", "Return the final layer."],
   "note": "Degrees replace actually deleting edges.",
   "code": """func findMinHeightTrees(_ n: Int, _ edges: [[Int]]) -> [Int] {
    if n == 1 { return [0] }
    var adj = [[Int]](repeating: [], count: n)
    var degree = [Int](repeating: 0, count: n)
    for e in edges {
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
        degree[e[0]] += 1; degree[e[1]] += 1
    }
    var leaves = (0..<n).filter { degree[$0] == 1 }, left = n
    while left > 2 {  // peel one layer
        left -= leaves.count
        var next: [Int] = []
        for u in leaves {
            for v in adj[u] {
                degree[v] -= 1
                if degree[v] == 1 { next.append(v) }
            }
        }
        leaves = next
    }
    return leaves
}"""},
 ],
 "dry": {"intro": "n = 6, star at 3 plus 4 – 5 · approach 2",
  "headers": ["left", "Leaves removed", "New leaves"],
  "rows": [["6","0, 1, 2, 5","4 (degree 1)… and 3? degree 2"],["2","stop","[3, 4] ✓"]],
  "hit": 1},
 "side": [["BFS from every root", "O(n²)", "O(n)", "Brute force"],
          ["Leaf trimming", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Best root / centre of a tree → <b>trim leaves in layers</b> (Kahn on degrees); 1 or 2 nodes remain.",
 "edges": "n = 1 → [0] · n = 2 → both · a path of even length → two centres.",
 "related": "#2246 Longest Path With Different Adjacent Characters · #1245 Tree Diameter · #834 Sum of Distances in Tree",
 "recall": "remove all degree-1 nodes per round until ≤ 2 nodes remain; those are the answer.",
}

ALIEN = {
 "id": "alien-dictionary", "lc": 269, "title": "Alien Dictionary", "diff": "Hard",
 "tags": ["Topological sort", "Graph from order", "Premium"], "tech": "The first differing letter of neighbouring words gives one edge",
 "problem": ["words is sorted by an unknown alphabet. Return any letter order consistent with it, or \"\" if none exists. Every letter that appears must be in the answer.",
             "Two neighbouring words tell you exactly one thing: at their first differing position, the first word's letter comes before the second's. Collect these edges and topologically sort the letters. One trap: if a word is followed by its own prefix (\"abc\" before \"ab\"), no order works."],
 "bullets": ["1 ≤ words ≤ 100; lowercase; length ≤ 100.", "LeetCode Premium problem."],
 "example": "[\"wrt\", \"wrf\", \"er\", \"ett\", \"rftt\"]\n→ \"wertf\"\n[\"z\", \"x\", \"z\"] → \"\"",
 "example_note": "Edges: t → f, w → e, r → t, e → r.",
 "approaches": [
  {"title": "DFS post-order", "time": "O(C + total letters)", "space": "O(26 + edges)",
   "intuition": "build the letter graph, then DFS: a letter is appended after everything that must follow it; reverse at the end. A grey (in-progress) letter reached again means a cycle.",
   "steps": ["Edges from neighbouring words; prefix violation → \"\".", "DFS each letter with three states.", "Reverse the finish order."],
   "note": "C = number of neighbouring pairs compared.",
   "code": """func alienOrder(_ words: [String]) -> String {
    guard let adj = letterGraph(words) else { return "" }
    var state: [Character: Int] = [:], out: [Character] = []
    func dfs(_ c: Character) -> Bool {  // false = cycle
        state[c] = 1
        for d in adj[c]! {
            if state[d] == 1 { return false }
            if state[d] == nil && !dfs(d) { return false }
        }
        state[c] = 2; out.append(c)
        return true
    }
    for c in adj.keys where state[c] == nil {
        if !dfs(c) { return "" }
    }
    return String(out.reversed())
}

func letterGraph(_ words: [String]) -> [Character: Set<Character>]? {
    var adj: [Character: Set<Character>] = [:]
    for w in words { for c in w { adj[c, default: []] = adj[c] ?? [] } }
    for (a, b) in zip(words, words.dropFirst()) {
        if let (x, y) = zip(a, b).first(where: { $0 != $1 }) {
            adj[x]!.insert(y)  // x comes before y
        } else if a.count > b.count {
            return nil  // "abc" before "ab": impossible
        }
    }
    return adj
}"""},
  {"title": "Kahn on letters", "time": "O(C + total letters)", "space": "O(26 + edges)",
   "intuition": "same graph; repeatedly output a letter with no unprocessed predecessors. If not every letter comes out, there's a cycle.",
   "steps": ["indeg from the edge sets (a Set avoids double-counting).", "Queue in-degree 0 letters.", "Output length == letters ? order : \"\"."],
   "note": "Any order of equal-indegree letters is accepted.",
   "code": """func alienOrder(_ words: [String]) -> String {
    guard let adj = letterGraph(words) else { return "" }
    var indeg: [Character: Int] = [:]
    for (c, nexts) in adj {
        indeg[c, default: 0] += 0
        for d in nexts { indeg[d, default: 0] += 1 }
    }
    var q = adj.keys.filter { indeg[$0] == 0 }, head = 0
    while head < q.count {
        let c = q[head]; head += 1
        for d in adj[c]! {
            indeg[d]! -= 1
            if indeg[d] == 0 { q.append(d) }
        }
    }
    return q.count == adj.count ? String(q) : ""  // short → cycle
}"""},
 ],
 "dry": {"intro": "[\"wrt\", \"wrf\", \"er\", \"ett\", \"rftt\"] · approach 2",
  "headers": ["Pair", "First difference", "Edge"],
  "rows": [["wrt, wrf","t / f","t → f"],["wrf, er","w / e","w → e"],["er, ett","r / t","r → t"],["ett, rftt","e / r","e → r"],["Kahn","w, e, r, t, f","\"wertf\" ✓"]],
  "hit": 4},
 "side": [["DFS post-order", "O(C + L)", "O(26 + E)", "Recursion"],
          ["Kahn", "O(C + L)", "O(26 + E)", "Default answer"]],
 "trigger": "Recover an <b>unknown ordering</b> from sorted data → edges from first differences, then topological sort.",
 "edges": "Prefix before its extension is fine; extension before prefix → \"\" · a single word · letters with no constraints.",
 "related": "#953 Verifying an Alien Dictionary · #210 Course Schedule II · #444 Sequence Reconstruction",
 "recall": "edge at first mismatch of neighbours; prefix trap → \"\"; topo sort the letters.",
}

SORT_ITEMS = {
 "id": "sort-items-groups-dependencies", "lc": 1203, "title": "Sort Items by Groups Respecting Dependencies", "diff": "Hard",
 "tags": ["Two-level topological sort"], "tech": "Sort the groups, sort the items, then lay items out group by group",
 "problem": ["n items each belong to one of m groups or none (−1). beforeItems[i] lists items that must come before i. Return an order where items of the same group are next to each other and all dependencies hold, or [] if impossible.",
             "Give every ungrouped item a group of its own. A dependency inside a group orders items; a dependency across groups also orders the groups. Topologically sort both graphs, then output the groups in order with each group's items in item order."],
 "bullets": ["1 ≤ m ≤ n ≤ 3 · 10⁴; beforeItems[i] has no duplicates."],
 "example": "n = 8, m = 2\ngroup = [-1,-1,1,0,0,1,0,-1]\nbefore = [[],[6],[5],[6],[3,6],[],[],[]]\n→ [6,3,4,5,2,0,7,1] (one valid answer)",
 "example_note": "Group 0 = {3, 4, 6} stays together, so does group 1 = {2, 5}.",
 "approaches": [
  {"title": "Topologically sort groups and items", "time": "O(n + m + E)", "space": "O(n + m + E)",
   "intuition": "every edge b → i goes into the item graph; if b and i are in different groups it also adds group[b] → group[i]. Sorting items once gives a valid order inside each group; bucketing them by group in that order and following the group order puts the blocks together.",
   "steps": ["group −1 → a fresh group id.", "Item edges always; group edges when groups differ.", "topo(items), topo(groups); either fails → [].", "Bucket items by group in item order; concatenate in group order."],
   "note": "One Kahn helper serves both graphs.",
   "code": """func sortItems(_ n: Int, _ m: Int, _ group: [Int],
               _ beforeItems: [[Int]]) -> [Int] {
    var group = group, m = m
    for i in 0..<n where group[i] == -1 { group[i] = m; m += 1 }
    var itemAdj = [[Int]](repeating: [], count: n)
    var itemIn = [Int](repeating: 0, count: n)
    var groupAdj = [[Int]](repeating: [], count: m)
    var groupIn = [Int](repeating: 0, count: m)
    for i in 0..<n {
        for b in beforeItems[i] {
            itemAdj[b].append(i); itemIn[i] += 1
            if group[b] != group[i] {  // also orders the groups
                groupAdj[group[b]].append(group[i])
                groupIn[group[i]] += 1
            }
        }
    }
    guard let items = topo(itemAdj, itemIn),
          let groups = topo(groupAdj, groupIn) else { return [] }
    var byGroup = [[Int]](repeating: [], count: m)
    for i in items { byGroup[group[i]].append(i) }  // keeps order
    return groups.flatMap { byGroup[$0] }
}

func topo(_ adj: [[Int]], _ indeg: [Int]) -> [Int]? {  // Kahn
    var indeg = indeg, q = adj.indices.filter { indeg[$0] == 0 }
    var head = 0
    while head < q.count {
        let u = q[head]; head += 1
        for v in adj[u] {
            indeg[v] -= 1
            if indeg[v] == 0 { q.append(v) }
        }
    }
    return q.count == adj.count ? q : nil  // nil → a cycle
}""",
   "why": "<b>Why not one graph?</b> A single topological order of the items respects every dependency but can interleave two groups. Sorting the groups separately is what keeps each group contiguous."},
 ],
 "dry": {"intro": "the example · approach 1 (items 0, 1, 7 get groups 2, 3, 4)",
  "headers": ["Graph", "Edges", "Topological order"],
  "rows": [["items","6 → 1, 5 → 2, 6 → 3, 3 → 4, 6 → 4","0 5 6 7 2 1 3 4"],["groups","0 → 3 (6 → 1)","0 1 2 4 3"],["output","group 0: 6 3 4 · 1: 5 2 · 2: 0 · 4: 7 · 3: 1","6 3 4 5 2 0 7 1 ✓"]],
  "hit": 2, "mono": [2]},
 "side": [["Two-level topo sort", "O(n + m + E)", "O(n + m + E)", "Default answer"]],
 "trigger": "Order with dependencies <b>and</b> grouping/contiguity constraints → topological sort at two levels (groups, then items).",
 "edges": "All items ungrouped · a cycle among groups but not items · empty dependency lists.",
 "related": "#210 Course Schedule II · #269 Alien Dictionary · #2392 Build a Matrix With Conditions",
 "recall": "fresh group per −1; item edges + cross-group edges; topo both; bucket items by group, emit in group order.",
}

PROVINCES = {
 "id": "number-of-provinces", "lc": 547, "title": "Number of Provinces", "diff": "Medium",
 "tags": ["Union-find", "DFS", "Connected components"], "tech": "Count components; union-find counts merges",
 "problem": ["isConnected is an n × n adjacency matrix of cities. A province is a group of directly or indirectly connected cities. Return the number of provinces.",
             "Count connected components. DFS from each unvisited city works. Union-find does it by merging: start with n separate sets and lower the count every time two different sets join. This is also where the DSU struct reused below is defined."],
 "bullets": ["1 ≤ n ≤ 200; isConnected[i][i] = 1; symmetric."],
 "example": "[[1, 1, 0],\n [1, 1, 0],\n [0, 0, 1]] → 2\n[[1, 0, 0], [0, 1, 0], [0, 0, 1]] → 3",
 "example_note": "Cities 0 and 1 form one province, 2 another.",
 "approaches": [
  {"title": "DFS over the matrix", "time": "O(n²)", "space": "O(n)",
   "intuition": "each unvisited city starts a new province; mark everything reachable from it.",
   "steps": ["For each unvisited city: count += 1; DFS.", "DFS scans the city's row for connections."],
   "note": "The matrix makes every DFS step O(n).",
   "code": """func findCircleNum(_ isConnected: [[Int]]) -> Int {
    let n = isConnected.count
    var seen = [Bool](repeating: false, count: n), count = 0
    func dfs(_ u: Int) {
        seen[u] = true
        for v in 0..<n where isConnected[u][v] == 1 && !seen[v] { dfs(v) }
    }
    for u in 0..<n where !seen[u] {
        count += 1; dfs(u)
    }
    return count
}"""},
  {"title": "Union-find (the DSU used in this sub-topic)", "time": "O(n² α(n))", "space": "O(n)",
   "intuition": "union every connected pair; DSU.count drops by one on each real merge, so it ends at the number of provinces.",
   "steps": ["DSU(n).", "union(i, j) for every 1 above the diagonal.", "Return count."],
   "note": "α is the inverse Ackermann function, effectively a small constant.",
   "code": """func findCircleNum(_ isConnected: [[Int]]) -> Int {
    let n = isConnected.count
    var dsu = DSU(n)
    for i in 0..<n {
        for j in i + 1..<n where isConnected[i][j] == 1 {
            dsu.union(i, j)
        }
    }
    return dsu.count
}

""" + DSU_CODE,
   "why": "<b>Two optimisations:</b> path halving points nodes at their grandparents during find, and union by size hangs the smaller tree under the larger. Together they make each operation nearly O(1). <code>i + 1..&lt;n</code> is safe even when i = n − 1 because an empty range is allowed."},
 ],
 "dry": {"intro": "[[1, 1, 0], [1, 1, 0], [0, 0, 1]] · approach 2",
  "headers": ["Pair", "Union?", "count"],
  "rows": [["start","","3"],["(0, 1)","merge","2"],["(0, 2), (1, 2)","not connected","2 ✓"]],
  "hit": 2},
 "side": [["DFS", "O(n²)", "O(n)", "Matrix input"],
          ["Union-find", "O(n² α)", "O(n)", "Default; reusable"]],
 "trigger": "Count groups / \"are these connected?\" with merges → <b>union-find</b>, count = sets remaining.",
 "edges": "All isolated → n · all connected → 1 · n = 1.",
 "related": "#323 Number of Connected Components · #200 Number of Islands · #721 Accounts Merge",
 "recall": "DSU(n); union connected pairs; answer dsu.count.",
}

COMPONENTS = {
 "id": "connected-components-undirected", "lc": 323, "title": "Number of Connected Components in an Undirected Graph", "diff": "Medium",
 "tags": ["Union-find", "DFS", "Premium"], "tech": "n minus successful unions",
 "problem": ["Given n nodes and an edge list of an undirected graph, return the number of connected components.",
             "The same component count as Number of Provinces, but from an edge list. With union-find, every edge that joins two different components reduces the count by one."],
 "bullets": ["1 ≤ n ≤ 2000; up to 5000 edges; no repeated edges.", "LeetCode Premium problem."],
 "example": "n = 5, [[0, 1], [1, 2], [3, 4]] → 2\nn = 5, [[0, 1], [1, 2], [2, 3], [3, 4]] → 1",
 "example_note": "{0, 1, 2} and {3, 4}.",
 "approaches": [
  {"title": "Adjacency lists + DFS", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "build adjacency lists, then count how many DFS starts are needed to cover every node.",
   "steps": ["adj from edges.", "Each unvisited node → count += 1; iterative DFS."],
   "note": "Iterative DFS avoids deep recursion.",
   "code": """func countComponents(_ n: Int, _ edges: [[Int]]) -> Int {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var seen = [Bool](repeating: false, count: n), count = 0
    for s in 0..<n where !seen[s] {
        count += 1
        var stack = [s]
        seen[s] = true
        while let u = stack.popLast() {
            for v in adj[u] where !seen[v] { seen[v] = true; stack.append(v) }
        }
    }
    return count
}"""},
  {"title": "Union-find", "time": "O(E α(V))", "space": "O(V)",
   "intuition": "union both ends of every edge; the DSU's count is the answer.",
   "steps": ["DSU(n); union each edge.", "Return dsu.count."],
   "note": "No adjacency lists needed. DSU from Number of Provinces.",
   "code": """func countComponents(_ n: Int, _ edges: [[Int]]) -> Int {
    var dsu = DSU(n)
    for e in edges { dsu.union(e[0], e[1]) }
    return dsu.count
}"""},
 ],
 "dry": {"intro": "n = 5, [[0, 1], [1, 2], [3, 4]] · approach 2",
  "headers": ["Edge", "Merged?", "count"],
  "rows": [["start","","5"],["(0, 1)","yes","4"],["(1, 2)","yes","3"],["(3, 4)","yes","2 ✓"]],
  "hit": 3},
 "side": [["DFS", "O(V + E)", "O(V + E)", "Also lists members"],
          ["Union-find", "O(E α)", "O(V)", "Default answer"]],
 "trigger": "Component count from an <b>edge list</b> → union-find count (or DFS starts).",
 "edges": "No edges → n · a single node · a duplicate path between components.",
 "related": "#547 Number of Provinces · #261 Graph Valid Tree · #1319 Number of Operations to Make Network Connected",
 "recall": "count = n; each union that merges → count − 1.",
}

VALID_TREE = {
 "id": "graph-valid-tree", "lc": 261, "title": "Graph Valid Tree", "diff": "Medium",
 "tags": ["Union-find", "DFS", "Premium"], "tech": "A tree has n − 1 edges and no cycle",
 "problem": ["Given n nodes and an undirected edge list, return true if the edges form a valid tree.",
             "A tree on n nodes has exactly n − 1 edges and is connected; with that edge count, connected and acyclic are equivalent. So check the count, then either connectivity (DFS) or that no edge closes a cycle (union-find)."],
 "bullets": ["1 ≤ n ≤ 2000; up to 5000 edges; no self-loops or repeats.", "LeetCode Premium problem."],
 "example": "n = 5, [[0,1],[0,2],[0,3],[1,4]] → true\nn = 5, [[0,1],[1,2],[2,3],[1,3],[1,4]]\n→ false",
 "example_note": "The second has 5 edges and the cycle 1 – 2 – 3.",
 "approaches": [
  {"title": "Edge count + DFS connectivity", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "with exactly n − 1 edges, the graph is a tree iff it's connected: DFS from 0 must reach every node.",
   "steps": ["edges.count != n − 1 → false.", "DFS from 0; count visited.", "visited == n."],
   "note": "The count check rules out cycles for us.",
   "code": """func validTree(_ n: Int, _ edges: [[Int]]) -> Bool {
    guard edges.count == n - 1 else { return false }
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var seen: Set = [0], stack = [0]
    while let u = stack.popLast() {
        for v in adj[u] where seen.insert(v).inserted { stack.append(v) }
    }
    return seen.count == n
}"""},
  {"title": "Edge count + union-find cycle check", "time": "O(E α(V))", "space": "O(V)",
   "intuition": "with n − 1 edges, it's a tree iff no edge joins two nodes that are already connected.",
   "steps": ["edges.count != n − 1 → false.", "union each edge; a failed union = cycle → false.", "Otherwise true."],
   "note": "n − 1 edges and no cycle forces connectivity.",
   "code": """func validTree(_ n: Int, _ edges: [[Int]]) -> Bool {
    guard edges.count == n - 1 else { return false }
    var dsu = DSU(n)
    return edges.allSatisfy { dsu.union($0[0], $0[1]) }  // no cycle
}"""},
 ],
 "dry": {"intro": "the second example · approach 2",
  "headers": ["Check", "Result"],
  "rows": [["edges = 5, n − 1 = 4","false right away ✓"],["(if counted: (1, 3) after 1–2–3)","already joined → cycle"]],
  "hit": 0},
 "side": [["Count + DFS", "O(V + E)", "O(V + E)", "Connectivity view"],
          ["Count + union-find", "O(E α)", "O(V)", "Default answer"]],
 "trigger": "\"Is it a tree?\" → <b>n − 1 edges</b> plus connected (DFS) or acyclic (union-find).",
 "edges": "n = 1 with no edges → true · n − 1 edges but disconnected · extra edge.",
 "related": "#684 Redundant Connection · #323 Number of Connected Components · #1361 Validate Binary Tree Nodes",
 "recall": "edges == n − 1 && every union succeeds.",
}

REDUNDANT = {
 "id": "redundant-connection", "lc": 684, "title": "Redundant Connection", "diff": "Medium",
 "tags": ["Union-find", "Cycle detection"], "tech": "The first edge joining already-connected nodes",
 "problem": ["A tree of n nodes (1-indexed) had one extra edge added. Return the edge whose removal leaves a tree; if several qualify, the one that appears last in the input.",
             "Add edges in order. The first edge whose two ends are already connected closes the cycle, and it is also the last cycle edge in the input, because before it the graph was still a forest."],
 "bullets": ["3 ≤ n ≤ 1000; edges.length == n."],
 "example": "[[1, 2], [1, 3], [2, 3]] → [2, 3]\n[[1,2],[2,3],[3,4],[1,4],[1,5]] → [1, 4]",
 "example_note": "Second: 1 – 2 – 3 – 4 – 1 is the cycle.",
 "approaches": [
  {"title": "DFS before adding each edge", "time": "O(n²)", "space": "O(n)",
   "intuition": "before adding (u, v), search the graph built so far: if u already reaches v, this edge is redundant.",
   "steps": ["For each edge: DFS from u in the current graph.", "Reaches v → return the edge.", "Else add it."],
   "note": "A full search per edge.",
   "code": """func findRedundantConnection(_ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: edges.count + 1)
    for e in edges {
        var seen: Set = [e[0]], stack = [e[0]]
        while let x = stack.popLast() {
            if x == e[1] { return e }  // already connected
            for y in adj[x] where seen.insert(y).inserted {
                stack.append(y)
            }
        }
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    }
    return []
}"""},
  {"title": "Union-find: first failed union", "time": "O(n α(n))", "space": "O(n)",
   "intuition": "union each edge; the one whose union fails (ends already in one set) is the answer.",
   "steps": ["DSU(n + 1) for 1-indexed nodes.", "union fails → return that edge."],
   "note": "DSU from Number of Provinces.",
   "code": """func findRedundantConnection(_ edges: [[Int]]) -> [Int] {
    var dsu = DSU(edges.count + 1)
    for e in edges where !dsu.union(e[0], e[1]) {
        return e  // its ends were already connected
    }
    return []
}"""},
 ],
 "dry": {"intro": "[[1,2],[2,3],[3,4],[1,4],[1,5]] · approach 2",
  "headers": ["Edge", "union", "Sets after"],
  "rows": [["[1, 2]","merge","{1, 2}"],["[2, 3]","merge","{1, 2, 3}"],["[3, 4]","merge","{1, 2, 3, 4}"],["[1, 4]","fails","return [1, 4] ✓"]],
  "hit": 3},
 "side": [["DFS per edge", "O(n²)", "O(n)", "Brute force"],
          ["Union-find", "O(n α)", "O(n)", "Default answer"]],
 "trigger": "Find the edge that <b>creates a cycle</b> in an undirected graph → first failed union.",
 "edges": "The extra edge is the last one · the cycle is a triangle · long cycle.",
 "related": "#685 Redundant Connection II · #261 Graph Valid Tree · #1319 Number of Operations to Make Network Connected",
 "recall": "for e in edges: if !union(e) return e.",
}

ACCOUNTS = {
 "id": "accounts-merge", "lc": 721, "title": "Accounts Merge", "diff": "Medium",
 "tags": ["Union-find", "Hash map", "DFS"], "tech": "Union emails that share an account; group by root",
 "problem": ["accounts[i] = [name, email, email, …]. Accounts sharing any email belong to the same person. Merge them and return each person as [name] + their emails sorted. Same email always means the same name.",
             "Emails are nodes; every account links all its emails together. Give each email an index, union each email with the first email of its account, then group emails by their root."],
 "bullets": ["1 ≤ accounts ≤ 1000; up to 10 emails each."],
 "example": "[[\"John\", \"js@m\", \"jn@m\"],\n [\"John\", \"js@m\", \"j0@m\"],\n [\"Mary\", \"m@m\"],\n [\"John\", \"jb@m\"]]\n→ [[John, j0@m, jn@m, js@m],\n   [Mary, m@m], [John, jb@m]]",
 "example_note": "Two different Johns: jb@m shares nothing with the others.",
 "approaches": [
  {"title": "Email graph + DFS", "time": "O(N log N)", "space": "O(N)",
   "intuition": "link each email to the account's first email (both ways). Every DFS component is one person; sort its emails.",
   "steps": ["adj[first] ↔ adj[e] for each e; remember owner names.", "DFS each unseen email; collect its component.", "[owner] + sorted emails."],
   "note": "N = total emails; sorting dominates.",
   "code": """func accountsMerge(_ accounts: [[String]]) -> [[String]] {
    var adj: [String: [String]] = [:], owner: [String: String] = [:]
    for a in accounts {
        for e in a.dropFirst() {
            adj[a[1], default: []].append(e); adj[e, default: []].append(a[1])
            owner[e] = a[0]
        }
    }
    var seen = Set<String>(), out: [[String]] = []
    for e in adj.keys where !seen.contains(e) {
        var group: [String] = [], stack = [e]
        seen.insert(e)
        while let x = stack.popLast() {
            group.append(x)
            for y in adj[x]! where seen.insert(y).inserted { stack.append(y) }
        }
        out.append([owner[e]!] + group.sorted())
    }
    return out
}"""},
  {"title": "Union-find over email indices", "time": "O(N log N)", "space": "O(N)",
   "intuition": "give each new email an index; union it with the account's first email. Then bucket emails by root and sort each bucket.",
   "steps": ["id[email] on first sight; owner[email] = name.", "union(id[a[1]], id[e]).", "Group by find(id); emit [owner] + sorted."],
   "note": "Upper bound for the DSU size: total emails.",
   "code": """func accountsMerge(_ accounts: [[String]]) -> [[String]] {
    var id: [String: Int] = [:], owner: [String: String] = [:]
    var dsu = DSU(accounts.reduce(0) { $0 + $1.count })
    for a in accounts {
        for e in a.dropFirst() {
            if id[e] == nil { id[e] = id.count; owner[e] = a[0] }
            dsu.union(id[a[1]]!, id[e]!)  // same account → same person
        }
    }
    var groups: [Int: [String]] = [:]
    for (e, i) in id { groups[dsu.find(i), default: []].append(e) }
    return groups.values.map { g in [owner[g[0]]!] + g.sorted() }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Account", "New ids", "Unions"],
  "rows": [["John js, jn","js 0, jn 1","0–1"],["John js, j0","j0 2","0–2"],["Mary m","m 3",""],["John jb","jb 4",""],["groups","{js, jn, j0}, {m}, {jb}","3 people ✓"]],
  "hit": 4},
 "side": [["Graph + DFS", "O(N log N)", "O(N)", "Graph view"],
          ["Union-find", "O(N log N)", "O(N)", "Default answer"]],
 "trigger": "Merge records that <b>share any key</b> → union-find on the keys, then group by root.",
 "edges": "Same person listed many times · one account with one email · two people with the same name.",
 "related": "#547 Number of Provinces · #737 Sentence Similarity II · #1202 Smallest String With Swaps",
 "recall": "index emails; union each with the account's first; group by root; sort.",
}

STONES = {
 "id": "most-stones-removed", "lc": 947, "title": "Most Stones Removed with Same Row or Column", "diff": "Medium",
 "tags": ["Union-find", "Components"], "tech": "Answer = stones − components",
 "problem": ["Stones sit on integer grid points. A stone can be removed if another remaining stone shares its row or column. Return the maximum number of stones you can remove.",
             "Stones sharing a row or column form components. Within a component you can always remove stones one by one until a single stone remains (remove leaves of a spanning tree first). So the answer is the number of stones minus the number of components."],
 "bullets": ["1 ≤ stones ≤ 1000; 0 ≤ coordinates ≤ 10⁴; no two stones in the same spot."],
 "example": "[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]\n→ 5\n[[0,0],[0,2],[1,1],[2,0],[2,2]] → 3",
 "example_note": "First: one component of 6 stones.",
 "approaches": [
  {"title": "DFS over stones", "time": "O(n²)", "space": "O(n)",
   "intuition": "two stones are linked if they share a row or column; count components by DFS.",
   "steps": ["For each unseen stone: components += 1; DFS.", "Neighbours: any stone with the same x or y.", "n − components."],
   "note": "Every DFS step scans all stones.",
   "code": """func removeStones(_ stones: [[Int]]) -> Int {
    let n = stones.count
    var seen = [Bool](repeating: false, count: n), comps = 0
    for s in 0..<n where !seen[s] {
        comps += 1
        var stack = [s]
        seen[s] = true
        while let u = stack.popLast() {
            for v in 0..<n where !seen[v]
            && (stones[v][0] == stones[u][0] || stones[v][1] == stones[u][1]) {
                seen[v] = true; stack.append(v)
            }
        }
    }
    return n - comps
}"""},
  {"title": "Union-find on rows and columns", "time": "O(n α)", "space": "O(n)",
   "intuition": "treat each row and each column as a node; a stone unions its row with its column. Components of stones match components of these nodes that have stones.",
   "steps": ["Row x → node x; column y → node y + 10001.", "union(x, y + 10001) per stone.", "n − (distinct roots among used nodes)."],
   "note": "Offsets keep row and column ids from colliding.",
   "code": """func removeStones(_ stones: [[Int]]) -> Int {
    var dsu = DSU(20_002)  // rows 0…10⁴, columns 10001…20001
    for s in stones { dsu.union(s[0], s[1] + 10_001) }
    var roots = Set<Int>()
    for s in stones { roots.insert(dsu.find(s[0])) }
    return stones.count - roots.count
}"""},
 ],
 "dry": {"intro": "[[0,0],[0,2],[1,1],[2,0],[2,2]] · approach 2",
  "headers": ["Stone", "Union row – column", "Component"],
  "rows": [["(0, 0), (0, 2), (2, 0), (2, 2)","r0–c0, r0–c2, r2–c0, r2–c2","one: r0 r2 c0 c2"],["(1, 1)","r1–c1","second"],["answer","5 − 2","3 ✓"]],
  "hit": 2},
 "side": [["DFS over stones", "O(n²)", "O(n)", "Direct model"],
          ["Union rows/columns", "O(n α)", "O(n)", "Default answer"]],
 "trigger": "\"Remove while sharing something\" → it reduces to <b>items − components</b>.",
 "edges": "Single stone → 0 · all in one row → n − 1 · no shared rows or columns → 0.",
 "related": "#547 Number of Provinces · #200 Number of Islands · #1319 Number of Operations to Make Network Connected",
 "recall": "union(row, col + 10001) per stone; answer = n − distinct roots.",
}

DIVISION = {
 "id": "evaluate-division", "lc": 399, "title": "Evaluate Division", "diff": "Medium",
 "tags": ["Weighted graph", "DFS", "Weighted union-find"], "tech": "a / b = 2 is an edge a → b with weight 2 (and b → a with ½)",
 "problem": ["equations[i] = [a, b] with values[i] means a / b = values[i]. Answer each query x / y, or −1.0 if it can't be determined.",
             "Variables are nodes and each equation gives two weighted edges. x / y is the product of weights along any path from x to y. Answer with a DFS per query, or keep a weighted union-find where each node stores its ratio to its root."],
 "bullets": ["1 ≤ equations ≤ 20; values &gt; 0; up to 20 queries; no contradictions."],
 "example": "a / b = 2, b / c = 3\na / c → 6.0 · b / a → 0.5\na / e → -1.0 · a / a → 1.0\nx / x → -1.0",
 "example_note": "x is unknown, so even x / x is −1.",
 "approaches": [
  {"title": "DFS per query multiplying weights", "time": "O(Q · (V + E))", "space": "O(V + E)",
   "intuition": "search from x carrying the product so far; arriving at y gives the answer.",
   "steps": ["adj[a] += (b, v); adj[b] += (a, 1 / v).", "Unknown variable → −1.", "Stack of (node, product) until y."],
   "note": "Tiny inputs, so a search per query is fine.",
   "code": """func calcEquation(_ equations: [[String]], _ values: [Double],
                  _ queries: [[String]]) -> [Double] {
    var adj: [String: [(String, Double)]] = [:]
    for (e, v) in zip(equations, values) {
        adj[e[0], default: []].append((e[1], v))
        adj[e[1], default: []].append((e[0], 1 / v))
    }
    return queries.map { q in
        guard adj[q[0]] != nil, adj[q[1]] != nil else { return -1 }
        var seen: Set = [q[0]], stack = [(q[0], 1.0)]
        while let (u, p) = stack.popLast().map({ ($0.0, $0.1) }) {
            if u == q[1] { return p }
            for (v, w) in adj[u]! where seen.insert(v).inserted {
                stack.append((v, p * w))
            }
        }
        return -1
    }
}"""},
  {"title": "Weighted union-find", "time": "O((E + Q) α)", "space": "O(V)",
   "intuition": "weight[x] = x / parent[x]. find compresses paths and multiplies weights so weight[x] becomes x / root. Joining a / b = v sets weight[rootA] = v · weight[b] / weight[a]. A query is weight[x] / weight[y] when they share a root.",
   "steps": ["New variable: parent itself, weight 1.", "union: rootA → rootB with weight v · w[b] / w[a].", "Same root → w[x] / w[y]; else −1."],
   "note": "Path compression must update weights in the same pass.",
   "code": """func calcEquation(_ equations: [[String]], _ values: [Double],
                  _ queries: [[String]]) -> [Double] {
    var parent: [String: String] = [:], w: [String: Double] = [:]
    func find(_ x: String) -> String {  // w[x] becomes x / root
        let p = parent[x]!
        if p == x { return x }
        let root = find(p)
        w[x]! *= w[p]!; parent[x] = root
        return root
    }
    for (e, v) in zip(equations, values) {
        for z in e where parent[z] == nil { parent[z] = z; w[z] = 1 }
        let ra = find(e[0]), rb = find(e[1])
        if ra != rb {
            parent[ra] = rb
            w[ra] = v * w[e[1]]! / w[e[0]]!  // keeps a / b = v
        }
    }
    return queries.map { q in
        guard parent[q[0]] != nil, parent[q[1]] != nil,
              find(q[0]) == find(q[1]) else { return -1 }
        return w[q[0]]! / w[q[1]]!
    }
}"""},
 ],
 "dry": {"intro": "a / b = 2, b / c = 3 · approach 2",
  "headers": ["Step", "parent", "w (ratio to parent)"],
  "rows": [["a / b = 2","a → b","w[a] = 2"],["b / c = 3","b → c","w[b] = 3"],["query a / c","find(a): a → c","w[a] = 2 · 3 = 6 → 6 / 1 = 6.0 ✓"]],
  "hit": 2},
 "side": [["DFS per query", "O(Q · (V + E))", "O(V + E)", "Default for tiny input"],
          ["Weighted union-find", "O((E + Q) α)", "O(V)", "Many queries"]],
 "trigger": "Ratios / conversions between quantities → <b>weighted graph</b>; product of weights along a path.",
 "edges": "Unknown variable → −1 · x / x of a known variable → 1 · disconnected variables → −1.",
 "related": "#2307 Check for Contradictions in Equations · #1462 Course Schedule IV · #990 Satisfiability of Equality Equations",
 "recall": "edges a → b (v), b → a (1/v); query = product along a path; or w[x] = x / root in a DSU.",
}

ISLANDS2 = {
 "id": "number-of-islands-ii", "lc": 305, "title": "Number of Islands II", "diff": "Hard",
 "tags": ["Union-find", "Online connectivity", "Premium"], "tech": "Each new land cell: +1 island, −1 per merge",
 "problem": ["An m × n grid starts as water. positions[i] turns a cell into land. After each addition, return the number of islands.",
             "Recounting from scratch after every addition repeats work. Union-find handles growth: a new land cell is a new island (+1), and each union with a neighbouring island that succeeds merges two islands (−1). Adding the same cell twice changes nothing."],
 "bullets": ["1 ≤ m, n, positions ≤ 10⁴; m · n ≤ 10⁴.", "LeetCode Premium problem."],
 "example": "m = 3, n = 3\npositions = [[0,0],[0,1],[1,2],[2,1]]\n→ [1, 1, 2, 3]",
 "example_note": "(0, 1) joins (0, 0); the other two stay separate.",
 "approaches": [
  {"title": "Recount the islands after every addition", "time": "O(k · m · n)", "space": "O(m · n)",
   "intuition": "set the cell to land, then count islands with a flood fill over the whole grid.",
   "steps": ["Mark land.", "Count components with DFS over the grid.", "Append the count."],
   "note": "k additions × a full scan each.",
   "code": """func numIslands2(_ m: Int, _ n: Int,
                 _ positions: [[Int]]) -> [Int] {
    var land = [[Bool]](repeating: [Bool](repeating: false, count: n),
                        count: m)
    return positions.map { p in
        land[p[0]][p[1]] = true
        var seen = land.map { $0.map { !$0 } }  // water counts as seen
        var count = 0
        for r in 0..<m {
            for c in 0..<n where !seen[r][c] {
                count += 1
                var stack = [(r, c)]
                seen[r][c] = true
                while let (a, b) = stack.popLast().map({ ($0.0, $0.1) }) {
                    for (dr, dc) in dirs {
                        let x = a + dr, y = b + dc
                        if x >= 0, x < m, y >= 0, y < n, !seen[x][y] {
                            seen[x][y] = true; stack.append((x, y))
                        }
                    }
                }
            }
        }
        return count
    }
}"""},
  {"title": "Union-find, online", "time": "O(m · n + k α)", "space": "O(m · n)",
   "intuition": "index cells r · n + c. On a new land cell, count += 1; for each land neighbour, if union succeeds, count −= 1.",
   "steps": ["Already land → repeat the count.", "Mark land; count += 1.", "union with land neighbours; each success → count −= 1."],
   "note": "DSU from Number of Provinces (its own count isn't used here).",
   "code": """func numIslands2(_ m: Int, _ n: Int,
                 _ positions: [[Int]]) -> [Int] {
    var dsu = DSU(m * n)
    var land = [Bool](repeating: false, count: m * n), count = 0
    return positions.map { p in
        let i = p[0] * n + p[1]
        if !land[i] {
            land[i] = true; count += 1  // a new island
            for (dr, dc) in dirs {
                let r = p[0] + dr, c = p[1] + dc
                if r >= 0, r < m, c >= 0, c < n, land[r * n + c],
                   dsu.union(i, r * n + c) {
                    count -= 1  // two islands merged
                }
            }
        }
        return count
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Add", "Land neighbours", "count"],
  "rows": [["(0, 0)","none","1"],["(0, 1)","(0, 0) → merge","1"],["(1, 2)","none","2"],["(2, 1)","none","3 ✓"]],
  "hit": 3},
 "side": [["Recount each time", "O(k · mn)", "O(mn)", "Brute force"],
          ["Union-find", "O(mn + k α)", "O(mn)", "Default answer"]],
 "trigger": "Connectivity that <b>changes as things are added</b> → union-find, +1 per item, −1 per successful union.",
 "edges": "Same position twice · cells joining several islands at once · 1 × 1 grid.",
 "related": "#200 Number of Islands · #827 Making A Large Island · #1970 Last Day Where You Can Still Cross",
 "recall": "new land: count += 1; each successful union with a land neighbour: count −= 1.",
}

MALWARE = {
 "id": "minimize-malware-spread", "lc": 924, "title": "Minimize Malware Spread", "diff": "Hard",
 "tags": ["Union-find", "Component sizes"], "tech": "Only a component with exactly one infected node can be saved",
 "problem": ["graph is an n × n adjacency matrix; initial lists infected nodes. Malware spreads through whole components. Removing exactly one node from initial (it may still get infected later), return the node that minimises the final infection count; ties → smallest index.",
             "Removing an infected node helps only if it is the only initially infected node in its component; then that whole component is saved. So pick, among such nodes, the one in the largest component. If none qualifies, nothing can be saved: return the smallest index."],
 "bullets": ["2 ≤ n ≤ 300; initial has distinct nodes."],
 "example": "[[1,1,0],[1,1,0],[0,0,1]], [0, 1] → 0\n[[1,0,0],[0,1,0],[0,0,1]], [0, 2] → 0\n[[1,1,1],[1,1,1],[1,1,1]], [1, 2] → 1",
 "example_note": "First: 0 and 1 share a component, so removing either saves nothing; smallest index wins.",
 "approaches": [
  {"title": "Simulate removing each initial node", "time": "O(k · n²)", "space": "O(n)",
   "intuition": "for every candidate, spread from the other infected nodes with BFS and count; keep the minimum (smallest index on ties).",
   "steps": ["Sort initial (for ties).", "Spread from initial minus x over the matrix.", "Keep the x with the smallest count."],
   "note": "Each simulation scans the whole matrix.",
   "code": """func minMalwareSpread(_ graph: [[Int]], _ initial: [Int]) -> Int {
    let n = graph.count
    func spread(_ start: [Int]) -> Int {
        var infected = Set(start), q = start, head = 0
        while head < q.count {
            let u = q[head]; head += 1
            for v in 0..<n where graph[u][v] == 1 {
                if infected.insert(v).inserted { q.append(v) }
            }
        }
        return infected.count
    }
    var best = (count: Int.max, node: -1)
    for x in initial.sorted() {
        let c = spread(initial.filter { $0 != x })
        if c < best.count { best = (c, x) }
    }
    return best.node
}"""},
  {"title": "Union-find: component sizes and infected counts", "time": "O(n² α)", "space": "O(n)",
   "intuition": "build components, count initial nodes per root. A node alone in its component saves setSize(x) nodes when removed; take the biggest saving, smallest index first.",
   "steps": ["Union the matrix.", "infected[root] += 1 for each initial node.", "Sorted initial: count 1 and bigger size → best.", "Default: smallest initial."],
   "note": "Sorting first makes the strict > keep the smallest index on ties.",
   "code": """func minMalwareSpread(_ graph: [[Int]], _ initial: [Int]) -> Int {
    let n = graph.count
    var dsu = DSU(n)
    for i in 0..<n {
        for j in i + 1..<n where graph[i][j] == 1 { dsu.union(i, j) }
    }
    var infected: [Int: Int] = [:]  // root → initial nodes in it
    for x in initial { infected[dsu.find(x), default: 0] += 1 }
    var answer = initial.min()!, saved = 0
    for x in initial.sorted()
    where infected[dsu.find(x)] == 1 && dsu.setSize(x) > saved {
        saved = dsu.setSize(x); answer = x  // saves its whole component
    }
    return answer
}"""},
 ],
 "dry": {"intro": "[[1,1,0],[1,1,0],[0,0,1]], initial [0, 1] · approach 2",
  "headers": ["Component", "Size", "Infected in it", "Removable saving"],
  "rows": [["{0, 1}","2","2","none (still infected)"],["{2}","1","0",""],["answer","","","smallest initial → 0 ✓"]],
  "hit": 2},
 "side": [["Simulate each removal", "O(k · n²)", "O(n)", "Brute force"],
          ["Union-find sizes", "O(n² α)", "O(n)", "Default answer"]],
 "trigger": "Spread through whole components; one removal → think <b>per component</b>: size and how many sources it holds.",
 "edges": "All in one component · every initial node isolated · ties in size.",
 "related": "#928 Minimize Malware Spread II · #547 Number of Provinces · #2092 Find All People With Secret",
 "recall": "components via DSU; pick an initial node alone in its component with max size; else min(initial).",
}

TOPO = [COURSE2, PARALLEL, RECIPES, COURSE4, SAFE_STATES, MHT, ALIEN, SORT_ITEMS]
UNION_FIND = [PROVINCES, COMPONENTS, VALID_TREE, REDUNDANT, ACCOUNTS, STONES, DIVISION, ISLANDS2, MALWARE]
