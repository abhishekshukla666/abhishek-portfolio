# Topic 25 · Graphs III: Advanced (AlgoMaster AM-600, sub-topic layout). 4 problems.
# Logic tested in /home/claude/tests/g3_sm_ports.py (Python ports vs brute force).

ITINERARY = {
 "id": "reconstruct-itinerary", "lc": 332, "title": "Reconstruct Itinerary", "diff": "Hard",
 "tags": ["Eulerian path", "Hierholzer", "DFS"], "tech": "Hierholzer: finish cities in post-order",
 "problem": ["Use every ticket <code>[from, to]</code> exactly once, starting from \"JFK\". Of all valid itineraries, return the lexicographically smallest.",
             "Using every edge once is an Eulerian path. Hierholzer's algorithm walks unused edges and adds a city to the route only when it has no unused tickets left. The finished route, read backwards, uses every edge. Trying the smallest destination first makes it the smallest route."],
 "bullets": ["1 ≤ tickets.length ≤ 300; city codes are three capital letters.", "At least one valid itinerary exists."],
 "example": "[[MUC,LHR], [JFK,MUC], [SFO,SJC], [LHR,SFO]]\n→ [JFK, MUC, LHR, SFO, SJC]\n[[JFK,SFO], [JFK,ATL], [SFO,ATL], [ATL,JFK], [ATL,SFO]]\n→ [JFK, ATL, JFK, SFO, ATL, SFO]",
 "example_note": "Second: JFK → SFO first would be smaller but leaves tickets unused, so ATL comes first.",
 "approaches": [
  {"title": "Backtracking in alphabetical order", "time": "exponential in the worst case", "space": "O(E)",
   "intuition": "from each city, try destinations from smallest; the first route that uses every ticket is the answer. Undo a choice when it gets stuck.",
   "steps": ["Sort each city's destinations.", "dfs(city): route full → true.", "For each unused ticket in order: use it, recurse, undo on failure."],
   "note": "Dead ends can cause a lot of undoing.",
   "code": """func findItinerary(_ tickets: [[String]]) -> [String] {
    var adj: [String: [String]] = [:]
    for t in tickets { adj[t[0], default: []].append(t[1]) }
    for k in adj.keys { adj[k]!.sort() }
    var used = adj.mapValues {
        [Bool](repeating: false, count: $0.count)
    }
    var route = ["JFK"]
    func dfs(_ at: String) -> Bool {
        if route.count == tickets.count + 1 { return true }
        guard let next = adj[at] else { return false }
        for i in next.indices where !used[at]![i] {
            used[at]![i] = true; route.append(next[i])
            if dfs(next[i]) { return true }
            used[at]![i] = false; route.removeLast()  // undo
        }
        return false
    }
    _ = dfs("JFK")
    return route
}"""},
  {"title": "Hierholzer with a stack", "time": "O(E log E)", "space": "O(E)",
   "intuition": "follow the smallest unused ticket from the city on top of the stack. When a city has none left, pop it onto the route. The route comes out reversed.",
   "steps": ["Sort destinations descending so <code>popLast()</code> gives the smallest.", "Top has a ticket → push its destination.",
             "Top has none → move it to the route.", "Return the route reversed."],
   "note": "A dead-end branch is finished first and so lands at the end of the route, where it belongs.",
   "why": "<b>Why post-order?</b> A city is added only when all its tickets are used, so any detour taken from it has already been placed after it.",
   "code": """func findItinerary(_ tickets: [[String]]) -> [String] {
    var adj: [String: [String]] = [:]
    for t in tickets { adj[t[0], default: []].append(t[1]) }
    for k in adj.keys { adj[k]!.sort(by: >) }  // smallest last
    var stack = ["JFK"], route: [String] = []
    while let top = stack.last {
        if let next = adj[top]?.popLast() {
            stack.append(next)              // use a ticket
        } else {
            route.append(stack.removeLast())  // city finished
        }
    }
    return route.reversed()
}"""},
 ],
 "dry": {"intro": "second example · approach 2", "headers": ["Stack", "Action", "Route (reversed)"],
         "rows": [["JFK", "ticket to ATL", "—"], ["JFK ATL", "ticket to JFK", "—"], ["JFK ATL JFK", "ticket to SFO", "—"], ["… SFO", "ticket to ATL", "—"],
                  ["… SFO ATL", "ticket to SFO", "—"], ["… ATL SFO", "none: pop × 6", "SFO ATL SFO JFK ATL JFK"], ["reversed", "—", "JFK ATL JFK SFO ATL SFO ✓"]], "hit": 6, "mono": True},
 "side": [["Backtracking", "exponential", "O(E)", "Few tickets"], ["Hierholzer", "O(E log E)", "O(E)", "Default answer"]],
 "trigger": "Use <b>every edge exactly once</b> in one route → Eulerian path; Hierholzer, adding nodes in post-order.",
 "edges": "Duplicate tickets → keep both in the list · a city reached but never left · the smallest choice can be a dead end (Hierholzer handles it).",
 "related": "#753 Cracking the Safe · #2097 Valid Arrangement of Pairs · #207 Course Schedule",
 "recall": "Sort destinations descending; while stack: popLast a ticket and push, else pop onto route; reverse.",
}

CRACK_SAFE = {
 "id": "cracking-the-safe", "lc": 753, "title": "Cracking the Safe", "diff": "Hard",
 "tags": ["Eulerian path", "De Bruijn", "DFS"], "tech": "De Bruijn sequence: Euler circuit on (n − 1)-digit nodes",
 "problem": ["A safe's password has n digits, each in 0…k − 1. The safe checks the last n digits typed after every key. Return a shortest string that is guaranteed to open it.",
             "The string must contain every one of the kⁿ passwords as a substring, overlapping as much as possible. Make each (n − 1)-digit string a node and each password an edge (the node plus one digit). Walking every edge once is an Euler circuit, giving length kⁿ + n − 1."],
 "bullets": ["1 ≤ n ≤ 4; 1 ≤ k ≤ 10; kⁿ ≤ 4096."],
 "example": "n = 1, k = 2 → \"10\" (or \"01\")\nn = 2, k = 2 → \"01100\" (any valid answer)",
 "example_note": "\"01100\" contains 01, 11, 10 and 00.",
 "approaches": [
  {"title": "DFS over passwords with backtracking", "time": "O(kⁿ · k) in practice", "space": "O(kⁿ)",
   "intuition": "start with n zeros. Repeatedly append a digit whose new last-n-digit password is unseen; undo if stuck. Stop when all kⁿ are seen.",
   "steps": ["s = n zeros; seen = {s}.", "Try digits d: combo = last n − 1 digits + d; unseen → add and recurse.", "Undo on failure."],
   "note": "On this graph the first try never gets stuck, but the code doesn't rely on it.",
   "code": """func crackSafe(_ n: Int, _ k: Int) -> String {
    var total = 1
    for _ in 0..<n { total *= k }
    var s = [Character](repeating: "0", count: n)
    var seen: Set<String> = [String(s)]
    func dfs() -> Bool {
        if seen.count == total { return true }
        let tail = String(s.suffix(n - 1))
        for d in 0..<k {
            let combo = tail + String(d)
            if seen.contains(combo) { continue }
            seen.insert(combo); s.append(Character(String(d)))
            if dfs() { return true }
            seen.remove(combo); s.removeLast()   // undo
        }
        return false
    }
    _ = dfs()
    return String(s)
}"""},
  {"title": "Hierholzer on (n − 1)-digit nodes", "time": "O(kⁿ)", "space": "O(kⁿ)",
   "intuition": "encode a node as an integer. Edge node · k + d is a password; its last n − 1 digits (mod kⁿ⁻¹) are the next node. Post-order collects the digits of an Euler circuit.",
   "steps": ["mod = kⁿ⁻¹.", "dfs(node): for each d, edge = node · k + d; unseen → mark, dfs(edge % mod), then append d.",
             "Answer: n − 1 zeros + the digits reversed."],
   "note": "Every node has k edges in and k out, so an Euler circuit exists.",
   "code": """func crackSafe(_ n: Int, _ k: Int) -> String {
    var mod = 1                     // number of (n-1)-digit nodes
    for _ in 1..<n { mod *= k }
    var seen = Set<Int>(), out: [Int] = []
    func dfs(_ node: Int) {
        for d in 0..<k {
            let edge = node * k + d     // an n-digit password
            if seen.insert(edge).inserted {
                dfs(edge % mod)         // keep the last n-1 digits
                out.append(d)
            }
        }
    }
    dfs(0)
    let start = String(repeating: "0", count: n - 1)
    return start + out.reversed().map(String.init).joined()
}"""},
 ],
 "dry": {"intro": "n = 2, k = 2 · nodes 0 and 1 · approach 2", "headers": ["Step", "Event", "out"],
         "rows": [["dfs(0)", "edge 00 → node 0", "—"], ["dfs(0)", "edge 01 → node 1", "—"], ["dfs(1)", "edge 10 → node 0 (its edges are used): append 0", "[0]"],
                  ["dfs(1)", "edge 11 → node 1 (nothing left): append 1", "[0, 1]"], ["unwind", "append 1, then 0", "[0, 1, 1, 0]"], ["answer", "\"0\" + reversed", "\"00110\" ✓"]], "hit": 5, "mono": True},
 "side": [["Backtracking DFS", "≈ O(kⁿ · k)", "O(kⁿ)", "Direct idea"], ["Hierholzer", "O(kⁿ)", "O(kⁿ)", "Default answer"]],
 "trigger": "Shortest string containing <b>every combination</b> of length n → De Bruijn sequence; Euler circuit on (n − 1)-length nodes.",
 "edges": "n = 1 → all digits once · k = 1 → n zeros · recursion depth up to kⁿ = 4096 is fine.",
 "related": "#332 Reconstruct Itinerary · #2097 Valid Arrangement of Pairs · #1461 Check If a String Contains All Binary Codes of Size K",
 "recall": "Nodes = last n − 1 digits; dfs(node): for d, unseen edge → dfs(edge % mod), append d; answer zeros + reversed.",
}

VALID_ARRANGEMENT = {
 "id": "valid-arrangement-of-pairs", "lc": 2097, "title": "Valid Arrangement of Pairs", "diff": "Hard",
 "tags": ["Eulerian path", "Hierholzer"], "tech": "Start where out-degree exceeds in-degree",
 "problem": ["Arrange <code>pairs[i] = [start, end]</code> so that each pair's end equals the next pair's start. A valid arrangement exists.",
             "Each pair is a directed edge; an arrangement uses every edge once in a chain: an Eulerian path. It must start at the node with one more outgoing than incoming edge, if there is one; otherwise anywhere. Hierholzer builds it in linear time."],
 "bullets": ["1 ≤ pairs.length ≤ 10⁵; 0 ≤ start, end ≤ 10⁹; no two pairs are equal."],
 "example": "[[5,1], [4,5], [11,9], [9,4]] → [[11,9], [9,4], [4,5], [5,1]]\n[[1,3], [3,2], [2,1]] → [[1,3], [3,2], [2,1]] (any valid)",
 "example_note": "11 has out 1, in 0, so the path starts there.",
 "approaches": [
  {"title": "Backtracking from every start", "time": "exponential in the worst case", "space": "O(E)",
   "intuition": "pick a first pair, then keep choosing an unused pair that starts where the chain ends; undo when stuck.",
   "steps": ["Index pairs by start.", "For each first pair: extend(end) tries every unused pair starting there.", "Return once all pairs are used."],
   "note": "Shows the problem; can't handle 10⁵ pairs.",
   "code": """func validArrangement(_ pairs: [[Int]]) -> [[Int]] {
    var byStart: [Int: [Int]] = [:]     // start -> pair indices
    for (i, p) in pairs.enumerated() {
        byStart[p[0], default: []].append(i)
    }
    var used = [Bool](repeating: false, count: pairs.count)
    var out: [[Int]] = []
    func extend(_ at: Int) -> Bool {
        if out.count == pairs.count { return true }
        for i in byStart[at] ?? [] where !used[i] {
            used[i] = true; out.append(pairs[i])
            if extend(pairs[i][1]) { return true }
            used[i] = false; out.removeLast()
        }
        return false
    }
    for i in pairs.indices {
        used[i] = true; out = [pairs[i]]
        if extend(pairs[i][1]) { return out }
        used[i] = false
    }
    return []
}"""},
  {"title": "Hierholzer from the right start", "time": "O(E)", "space": "O(E)",
   "intuition": "balance = out − in per node. The start is the node with balance +1 (or any node if all are 0). Run Hierholzer; the reversed node list turns into consecutive pairs.",
   "steps": ["Build adjacency and balances.", "start = node with balance 1, else pairs[0][0].", "Stack walk: push the next unused edge's end, or pop onto path.", "Reverse; pair up neighbours."],
   "note": "Iterative, so 10⁵ edges don't overflow the call stack.",
   "code": """func validArrangement(_ pairs: [[Int]]) -> [[Int]] {
    var adj: [Int: [Int]] = [:], balance: [Int: Int] = [:]
    for p in pairs {
        adj[p[0], default: []].append(p[1])
        balance[p[0], default: 0] += 1
        balance[p[1], default: 0] -= 1
    }
    let start = balance.first { $0.value == 1 }?.key ?? pairs[0][0]
    var stack = [start], path: [Int] = []
    while let top = stack.last {
        if let next = adj[top]?.popLast() {
            stack.append(next)
        } else {
            path.append(stack.removeLast())
        }
    }
    path.reverse()
    return (1..<path.count).map { [path[$0 - 1], path[$0]] }
}"""},
 ],
 "dry": {"intro": "[[5,1], [4,5], [11,9], [9,4]] · approach 2", "headers": ["Stack", "Action", "path"],
         "rows": [["11", "edge to 9", "—"], ["11 9", "edge to 4", "—"], ["11 9 4", "edge to 5", "—"], ["11 9 4 5", "edge to 1", "—"], ["… 5 1", "none: pop all", "1 5 4 9 11"], ["reversed", "pairs", "[11,9] [9,4] [4,5] [5,1] ✓"]], "hit": 5, "mono": True},
 "side": [["Backtracking", "exponential", "O(E)", "Tiny input"], ["Hierholzer", "O(E)", "O(E)", "Default answer"]],
 "trigger": "Chain pieces so each <b>end matches the next start</b>, using all of them → Eulerian path from the node with out − in = 1.",
 "edges": "All balances 0 → a circuit; start anywhere · large values → dictionary, not array · one pair → itself.",
 "related": "#332 Reconstruct Itinerary · #753 Cracking the Safe · #1743 Restore the Array From Adjacent Pairs",
 "recall": "balance = out − in; start at +1 (or anywhere); Hierholzer; reverse; zip neighbours into pairs.",
}

CRITICAL_CONNECTIONS = {
 "id": "critical-connections-in-a-network", "lc": 1192, "title": "Critical Connections in a Network", "diff": "Hard",
 "tags": ["Bridges", "Tarjan", "DFS"], "tech": "Low-link: can the subtree climb above its parent?",
 "problem": ["n servers form a connected network of undirected <code>connections</code>. A connection is critical if removing it disconnects some servers. Return all critical connections.",
             "These are bridges. In a DFS tree, edge (u, v) is a bridge exactly when nothing in v's subtree has a back edge to u or above. Number nodes in DFS order (disc) and compute low[v], the smallest disc reachable from v's subtree with one back edge. Bridge ⇔ low[v] &gt; disc[u]."],
 "bullets": ["2 ≤ n ≤ 10⁵; n − 1 ≤ connections ≤ 10⁵; no repeated connections."],
 "example": "n = 4, connections = [[0,1], [1,2], [2,0], [1,3]] → [[1,3]]\nn = 2, connections = [[0,1]] → [[0,1]]",
 "example_note": "0, 1, 2 form a cycle; only the edge to 3 has no alternative.",
 "approaches": [
  {"title": "Remove each edge, test connectivity", "time": "O(E · (V + E))", "space": "O(V + E)",
   "intuition": "an edge is critical if the graph without it is disconnected. Try each edge with a DFS.",
   "steps": ["For each edge: build the graph without it.", "DFS from 0; fewer than n reached → critical."],
   "note": "10¹⁰ work at the limit.",
   "code": """func criticalConnections(_ n: Int,
                         _ connections: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for skip in connections.indices {
        var adj = [[Int]](repeating: [], count: n)
        for (i, e) in connections.enumerated() where i != skip {
            adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
        }
        var seen = [Bool](repeating: false, count: n)
        var stack = [0], count = 1
        seen[0] = true
        while let u = stack.popLast() {
            for v in adj[u] where !seen[v] {
                seen[v] = true; count += 1; stack.append(v)
            }
        }
        if count < n { out.append(connections[skip]) }
    }
    return out
}"""},
  {"title": "Tarjan's bridge algorithm", "time": "O(V + E)", "space": "O(V + E)",
   "intuition": "one DFS. low[u] starts at disc[u] and takes the minimum of children's low values and the disc of nodes reached by back edges. A child whose low is still greater than disc[u] can't get back without edge (u, v).",
   "steps": ["disc = low = visit time.", "Tree edge: dfs(v), low[u] = min(low[u], low[v]); low[v] &gt; disc[u] → bridge.",
             "Back edge (not to the parent): low[u] = min(low[u], disc[v])."],
   "note": "Skipping the parent by vertex is safe because there are no parallel edges. For very deep graphs an iterative DFS avoids stack overflow.",
   "why": "<b>Why &gt; and not ≥?</b> low[v] == disc[u] means v's subtree reaches u itself by another edge: a cycle through u, so (u, v) isn't needed.",
   "code": """func criticalConnections(_ n: Int,
                         _ connections: [[Int]]) -> [[Int]] {
    var adj = [[Int]](repeating: [], count: n)
    for e in connections {
        adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    }
    var disc = [Int](repeating: -1, count: n), low = disc
    var time = 0, out: [[Int]] = []
    func dfs(_ u: Int, _ parent: Int) {
        disc[u] = time; low[u] = time; time += 1
        for v in adj[u] where v != parent {
            if disc[v] == -1 {          // tree edge
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u] { out.append([u, v]) }
            } else {                    // back edge
                low[u] = min(low[u], disc[v])
            }
        }
    }
    dfs(0, -1)
    return out
}"""},
 ],
 "dry": {"intro": "edges 0-1, 1-2, 2-0, 1-3 · DFS 0 → 1 → 2, then 3 · approach 2", "headers": ["Node", "disc", "low", "Edge check"],
         "rows": [["0", "0", "0", "—"], ["1", "1", "0", "—"], ["2", "2", "0 (back edge to 0)", "low[2] = 0 ≤ disc[1]: not a bridge"], ["3", "3", "3", "low[3] = 3 &gt; disc[1] = 1 → [1,3] ✓"]], "hit": 3},
 "side": [["Remove and test", "O(E·(V+E))", "O(V+E)", "Tiny graphs"], ["Tarjan low-link", "O(V+E)", "O(V+E)", "Default answer"]],
 "trigger": "Edges (or nodes) whose removal <b>disconnects</b> the graph → bridges / articulation points with disc and low.",
 "edges": "A tree → every edge is a bridge · a single cycle → none · output order is free.",
 "related": "#1568 Minimum Number of Days to Disconnect Island · #547 Number of Provinces · #2360 Longest Cycle in a Graph",
 "recall": "disc = low = time; child: low[u] = min(low[u], low[v]), bridge if low[v] &gt; disc[u]; back edge: low[u] = min(low[u], disc[v]).",
}

TOPIC = {
 "num": "25", "name": "Graphs III: Advanced", "slug": "graphs3",
 "lead": "Two classic structural problems on graphs. An <b>Eulerian path</b> uses every edge exactly once; Hierholzer's algorithm finds it in linear time by adding nodes in post-order. A <b>bridge</b> is an edge whose removal disconnects the graph; Tarjan's low-link values find all of them in one DFS.",
 "subtopics": [
  {"name": "Eulerian Paths", "spot": "use every ticket, pair or combination exactly once in one chain.",
   "move": "start at the node with out − in = 1 (or anywhere); follow unused edges and add a node only when it has none left; reverse.",
   "template": "var stack = [start], path: [Node] = []\nwhile let top = stack.last {\n    if let next = adj[top]?.popLast() {\n        stack.append(next)       // use an edge\n    } else {\n        path.append(stack.removeLast())\n    }\n}\npath.reverse()",
   "ids": ["reconstruct-itinerary", "cracking-the-safe", "valid-arrangement-of-pairs"]},
  {"name": "Bridges and Strongly Connected Components", "spot": "edges or nodes whose removal disconnects the graph; groups that can all reach each other.",
   "move": "one DFS with discovery times and low-link values; compare low[child] with disc[parent].",
   "template": "func dfs(_ u: Int, _ parent: Int) {\n    disc[u] = time; low[u] = time; time += 1\n    for v in adj[u] where v != parent {\n        if disc[v] == -1 {\n            dfs(v, u)\n            low[u] = min(low[u], low[v])\n            if low[v] > disc[u] { bridges.append([u, v]) }\n        } else {\n            low[u] = min(low[u], disc[v])\n        }\n    }\n}",
   "ids": ["critical-connections-in-a-network"]},
 ],
}

_ALL = [ITINERARY, CRACK_SAFE, VALID_ARRANGEMENT, CRITICAL_CONNECTIONS]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
