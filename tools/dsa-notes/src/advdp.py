# Topic 32 · Advanced DP (AlgoMaster AM-600, sub-topic layout). 18 problems.
# Logic tested in /home/claude/tests/adp_ports.py (Python ports vs brute force).

ROBBER_III = {
 "id": "house-robber-iii", "lc": 337, "title": "House Robber III", "diff": "Medium",
 "tags": ["Tree DP", "Post-order"], "tech": "Each node returns (rob me, skip me)",
 "problem": ["Houses form a binary tree. Robbing two directly linked houses sets off the alarm. Return the most money you can rob.",
             "At each node there are two cases: rob it (then both children are skipped) or skip it (then each child does whatever is best for it). If every node returns both numbers, the parent combines them in O(1)."],
 "bullets": ["1 ≤ nodes ≤ 10⁴; 0 ≤ val ≤ 10⁴. Uses LeetCode's <code>TreeNode</code> (chapter 17)."],
 "example": "[3, 2, 3, null, 3, null, 1] → 7\n[3, 4, 5, 1, 3, null, 1] → 9",
 "example_note": "First: 3 + 3 + 1. Second: 4 + 5.",
 "approaches": [
  {"title": "Plain recursion: me + grandchildren vs children", "time": "exponential", "space": "O(h)",
   "intuition": "best(node) = max(node.val + best of the four grandchildren, best(left) + best(right)).",
   "steps": ["Nil → 0.", "take = val + rob(grandchildren).", "Return max(take, rob(left) + rob(right))."],
   "note": "Grandchildren are solved again from every ancestor.",
   "code": """func rob(_ root: TreeNode?) -> Int {
    guard let n = root else { return 0 }
    var take = n.val
    if let l = n.left { take += rob(l.left) + rob(l.right) }
    if let r = n.right { take += rob(r.left) + rob(r.right) }
    return max(take, rob(n.left) + rob(n.right))
}"""},
  {"title": "Same recursion, memoised by node", "time": "O(n)", "space": "O(n)", "tier": "Better",
   "intuition": "the recursion only has n different subproblems, one per node. Cache by object identity.",
   "steps": ["<code>memo[ObjectIdentifier(node)]</code>.", "Same formula; store before returning."],
   "note": "Hashing per node; the next version needs no cache.",
   "code": """func rob(_ root: TreeNode?) -> Int {
    var memo: [ObjectIdentifier: Int] = [:]
    func best(_ node: TreeNode?) -> Int {
        guard let n = node else { return 0 }
        if let v = memo[ObjectIdentifier(n)] { return v }
        var take = n.val
        if let l = n.left { take += best(l.left) + best(l.right) }
        if let r = n.right { take += best(r.left) + best(r.right) }
        let v = max(take, best(n.left) + best(n.right))
        memo[ObjectIdentifier(n)] = v
        return v
    }
    return best(root)
}"""},
  {"title": "Return (take, skip) from each node", "time": "O(n)", "space": "O(h)", "tier": "Optimal",
   "intuition": "take = val + left.skip + right.skip. skip = best of each child, chosen independently.",
   "steps": ["Nil → (0, 0).", "Post-order: compute both children first.", "Answer: max(take, skip) at the root."],
   "note": "The standard tree-DP shape: return a small tuple of states.",
   "code": """func rob(_ root: TreeNode?) -> Int {
    func dfs(_ node: TreeNode?) -> (take: Int, skip: Int) {
        guard let n = node else { return (0, 0) }
        let l = dfs(n.left), r = dfs(n.right)
        return (n.val + l.skip + r.skip,              // rob n
                max(l.take, l.skip) + max(r.take, r.skip))
    }
    let res = dfs(root)
    return max(res.take, res.skip)
}"""},
 ],
 "dry": {"intro": "[3, 4, 5, 1, 3, null, 1] · approach 3", "headers": ["Node", "(take, skip)", "Why"],
         "rows": [["1", "(1, 0)", "leaf"], ["3", "(3, 0)", "leaf"], ["4", "(4, 4)", "4 + 0 + 0; 1 + 3"], ["1 (right)", "(1, 0)", "leaf"],
                  ["5", "(5, 1)", "5 + 0; 1"], ["3 (root)", "(3 + 4 + 1, 4 + 5)", "(8, 9) → 9 ✓"]], "hit": 5, "mono": True},
 "side": [["Plain recursion", "exponential", "O(h)", "Never"], ["Memo by node", "O(n)", "O(n)", "From the formula"], ["(take, skip)", "O(n)", "O(h)", "Default answer"]],
 "trigger": "Pick nodes of a tree, <b>no two adjacent</b> → each node returns (with me, without me).",
 "edges": "Single node → its value · chain of nodes = House Robber on a line · skip isn't \"skip both children\": each child chooses freely.",
 "related": "#198 House Robber · #968 Binary Tree Cameras · #2646 Minimize the Total Price of the Trips",
 "recall": "take = val + l.skip + r.skip; skip = max(l) + max(r); answer max at the root.",
}

UNIQUE_BST_II = {
 "id": "unique-binary-search-trees-ii", "lc": 95, "title": "Unique Binary Search Trees II", "diff": "Medium",
 "tags": ["Tree DP", "Recursion", "Catalan"], "tech": "Pick a root, combine all left and right subtrees",
 "problem": ["Return every structurally different BST that stores exactly the values 1…n.",
             "Choosing root r forces 1…r − 1 into the left subtree and r + 1…n into the right one. So the trees for a range are: for each root, every left tree of its smaller range paired with every right tree of its larger range. The count is the Catalan number."],
 "bullets": ["1 ≤ n ≤ 8 (1430 trees at most). Uses LeetCode's <code>TreeNode</code>."],
 "example": "n = 3 → 5 trees:\n[1,null,2,null,3], [1,null,3,2], [2,1,3], [3,1,null,null,2], [3,2,null,1]",
 "example_note": "Catalan(3) = 5.",
 "approaches": [
  {"title": "Recursive generation per range", "time": "O(Catalan(n) · n)", "space": "O(Catalan(n) · n)",
   "intuition": "build(lo, hi): empty range → [nil]. Otherwise, for each root, cross every left tree with every right tree.",
   "steps": ["lo &gt; hi → [nil].", "For root in lo…hi: lefts = build(lo, root − 1), rights = build(root + 1, hi).", "One new root node per pair."],
   "note": "Small ranges are rebuilt many times.",
   "code": """func generateTrees(_ n: Int) -> [TreeNode?] {
    func build(_ lo: Int, _ hi: Int) -> [TreeNode?] {
        if lo > hi { return [nil] }
        var out: [TreeNode?] = []
        for v in lo...hi {
            let lefts = build(lo, v - 1), rights = build(v + 1, hi)
            for l in lefts {
                for r in rights {
                    let root = TreeNode(v)
                    root.left = l; root.right = r
                    out.append(root)
                }
            }
        }
        return out
    }
    return build(1, n)
}"""},
  {"title": "Memoise ranges, share subtrees", "time": "O(Catalan(n)) new roots", "space": "O(Catalan(n))",
   "intuition": "the list for a range never changes, so compute it once. Different trees may point to the same subtree objects; the answer only reads them.",
   "steps": ["key = lo · 100 + hi.", "Same loops as before, reading lists from the memo."],
   "note": "Sharing is fine for output. Copy subtrees if callers will mutate them.",
   "code": """func generateTrees(_ n: Int) -> [TreeNode?] {
    var memo: [Int: [TreeNode?]] = [:]
    func build(_ lo: Int, _ hi: Int) -> [TreeNode?] {
        if lo > hi { return [nil] }
        if let v = memo[lo * 100 + hi] { return v }
        var out: [TreeNode?] = []
        for v in lo...hi {
            for l in build(lo, v - 1) {
                for r in build(v + 1, hi) {
                    let root = TreeNode(v)
                    root.left = l; root.right = r   // shared subtrees
                    out.append(root)
                }
            }
        }
        memo[lo * 100 + hi] = out
        return out
    }
    return build(1, n)
}"""},
 ],
 "dry": {"intro": "n = 3 · approach 1", "headers": ["Root", "Left range → trees", "Right range → trees", "Trees"],
         "rows": [["1", "[] → 1", "2…3 → 2", "2"], ["2", "1 → 1", "3 → 1", "1"], ["3", "1…2 → 2", "[] → 1", "2"], ["total", "—", "—", "5 ✓"]], "hit": 3},
 "side": [["Plain recursion", "O(Cₙ·n)", "O(Cₙ·n)", "Small n"], ["Memo, shared", "O(Cₙ)", "O(Cₙ)", "Default answer"]],
 "trigger": "<b>List every</b> tree / bracketing / split of a range → choose the root (split point) and combine the lists of both sides.",
 "edges": "n = 1 → one node · the empty side must be [nil], not [] · sharing subtrees is allowed here.",
 "related": "#96 Unique Binary Search Trees · #241 Different Ways to Add Parentheses · #894 All Possible Full Binary Trees",
 "recall": "build(lo, hi): lo &gt; hi → [nil]; for each root, every left × every right; memo by range.",
}

WAYS_TO_ARRIVE = {
 "id": "number-of-ways-to-arrive-at-destination", "lc": 1976, "title": "Number of Ways to Arrive at Destination", "diff": "Medium",
 "tags": ["Dijkstra", "DP on shortest paths"], "tech": "Count paths while running Dijkstra",
 "problem": ["n intersections with undirected weighted roads. Return how many different shortest paths lead from 0 to n − 1, modulo 10⁹ + 7.",
             "Shortest-path edges (where dist[u] + w == dist[v]) form a DAG ordered by distance. The number of shortest ways to v is the sum over those incoming edges. Dijkstra settles nodes in exactly that order, so the counts can be added as it runs."],
 "bullets": ["1 ≤ n ≤ 200; 1 ≤ time ≤ 10⁹; connected. Uses <code>Heap&lt;T&gt;</code> from chapter 19."],
 "example": "n = 7, roads = [[0,6,7], [0,1,2], [1,2,3], [1,3,3], [6,3,3], [3,5,1], [6,5,1], [2,5,1], [0,4,5], [4,6,2]]\n→ 4",
 "example_note": "Four routes of length 7 reach 6.",
 "approaches": [
  {"title": "Dense Dijkstra, then DP in distance order", "time": "O(n²)", "space": "O(n²)",
   "intuition": "first find all shortest distances with the O(n²) array version of Dijkstra. Then visit nodes by distance and push each node's count along its shortest-path edges.",
   "steps": ["Adjacency matrix; dist by repeated minimum selection.", "ways[0] = 1.", "Nodes sorted by dist: for edges with dist[u] + w == dist[v], ways[v] += ways[u]."],
   "note": "With n ≤ 200 the matrix version is perfectly fine.",
   "code": """func countPaths(_ n: Int, _ roads: [[Int]]) -> Int {
    let mod = 1_000_000_007
    let row = [Int](repeating: -1, count: n)
    var w = [[Int]](repeating: row, count: n)
    for r in roads { w[r[0]][r[1]] = r[2]; w[r[1]][r[0]] = r[2] }
    var dist = [Int](repeating: Int.max, count: n)
    var done = [Bool](repeating: false, count: n)
    dist[0] = 0
    for _ in 0..<n {                    // O(n^2) Dijkstra
        var u = -1
        for v in 0..<n where !done[v] && (u == -1 || dist[v] < dist[u]) {
            u = v
        }
        done[u] = true
        for v in 0..<n where w[u][v] >= 0 {
            dist[v] = min(dist[v], dist[u] + w[u][v])
        }
    }
    var ways = [Int](repeating: 0, count: n)
    ways[0] = 1
    for u in (0..<n).sorted(by: { dist[$0] < dist[$1] }) {
        for v in 0..<n where w[u][v] >= 0 && dist[u] + w[u][v] == dist[v] {
            ways[v] = (ways[v] + ways[u]) % mod
        }
    }
    return ways[n - 1]
}"""},
  {"title": "Heap Dijkstra that counts as it goes", "time": "O(E log V)", "space": "O(V + E)",
   "intuition": "a strictly shorter route to v replaces its count; an equally short one adds to it. Each node's count is final when it is popped.",
   "steps": ["dist[0] = 0, ways[0] = 1.", "Pop (d, u); skip if stale.", "d + w &lt; dist[v] → dist[v] = d + w, ways[v] = ways[u], push. Equal → ways[v] += ways[u]."],
   "note": "Positive weights guarantee every predecessor is popped first.",
   "code": """func countPaths(_ n: Int, _ roads: [[Int]]) -> Int {
    let mod = 1_000_000_007
    var adj = [[(Int, Int)]](repeating: [], count: n)
    for r in roads {
        adj[r[0]].append((r[1], r[2])); adj[r[1]].append((r[0], r[2]))
    }
    var dist = [Int](repeating: Int.max, count: n)
    var ways = [Int](repeating: 0, count: n)
    dist[0] = 0; ways[0] = 1
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }   // (dist, node)
    h.push((0, 0))
    while let t = h.pop() {
        let (d, u) = t
        if d > dist[u] { continue }         // stale entry
        for (v, w) in adj[u] {
            if d + w < dist[v] {
                dist[v] = d + w; ways[v] = ways[u]
                h.push((d + w, v))
            } else if d + w == dist[v] {
                ways[v] = (ways[v] + ways[u]) % mod
            }
        }
    }
    return ways[n - 1]
}"""},
 ],
 "dry": {"intro": "the example · approach 2", "headers": ["Pop", "dist, ways", "Relaxes"],
         "rows": [["0", "0, 1", "6 → 7 (1 way), 1 → 2, 4 → 5"], ["1", "2, 1", "2 → 5, 3 → 5"], ["2", "5, 1", "5 → 6 (1 way)"], ["3", "5, 1", "5: tie → 2 ways"],
                  ["4", "5, 1", "6: tie → 2 ways"], ["5", "6, 2", "6: tie → 2 + 2 = 4 ways"], ["6", "7, 4", "answer 4 ✓"]], "hit": 6, "mono": True},
 "side": [["Dense Dijkstra + DP", "O(n²)", "O(n²)", "Small dense graphs"], ["Counting Dijkstra", "O(E log V)", "O(V+E)", "Default answer"]],
 "trigger": "<b>Count</b> shortest paths (or best paths) → DP over the shortest-path DAG, in Dijkstra order.",
 "edges": "n = 1 → 1 · large weights: distances need 64-bit Int · reset the count on a strictly better distance.",
 "related": "#743 Network Delay Time · #1786 Number of Restricted Paths From First to Last Node · #2045 Second Minimum Time to Reach Destination",
 "recall": "Dijkstra; shorter → copy ways[u]; equal → add ways[u]; answer ways[n − 1].",
}

CAMERAS = {
 "id": "binary-tree-cameras", "lc": 968, "title": "Binary Tree Cameras", "diff": "Hard",
 "tags": ["Tree DP", "Greedy"], "tech": "Three states per node: camera, covered, needs cover",
 "problem": ["A camera at a node watches the node, its parent and its children. Return the fewest cameras that watch every node.",
             "Work bottom-up. A leaf should never hold a camera: putting it on the leaf's parent covers strictly more. So from the bottom, a node either needs cover, is covered by a child, or must hold a camera because a child needs cover."],
 "bullets": ["1 ≤ nodes ≤ 1000; values are 0. Uses LeetCode's <code>TreeNode</code>."],
 "example": "[0, 0, null, 0, 0] → 1\n[0, 0, null, 0, null, 0, null, null, 0] → 2",
 "example_note": "First: one camera on the root's left child covers all four nodes.",
 "approaches": [
  {"title": "DP with three costs per node", "time": "O(n)", "space": "O(h)", "tier": "Tree DP",
   "intuition": "for each subtree, the fewest cameras when: the node has a camera, the node is covered by a child's camera, or the node is still open (its children are covered, it isn't).",
   "steps": ["Nil: camera impossible (∞), covered 0, open 0.", "cam = 1 + best of each child in any state.",
             "covered = one child has a camera, the other covered or camera.", "open = both children covered without cameras. Root: min(cam, covered)."],
   "note": "Exact and easy to extend (weighted cameras, for example).",
   "code": """func minCameraCover(_ root: TreeNode?) -> Int {
    let inf = 1_000_000
    // cam: camera here; covered: watched by a child; open: not watched
    func dfs(_ node: TreeNode?) -> (cam: Int, covered: Int, open: Int) {
        guard let n = node else { return (inf, 0, 0) }
        let l = dfs(n.left), r = dfs(n.right)
        let cam = 1 + min(l.cam, l.covered, l.open)
                    + min(r.cam, r.covered, r.open)
        let covered = min(l.cam + min(r.cam, r.covered),
                          r.cam + min(l.cam, l.covered))
        let open = l.covered + r.covered
        return (cam, covered, open)
    }
    let res = dfs(root)
    return min(res.cam, res.covered)
}"""},
  {"title": "Greedy post-order states", "time": "O(n)", "space": "O(h)", "tier": "Optimal",
   "intuition": "return 0 = needs cover, 1 = has camera, 2 = covered. If a child needs cover, place a camera here. If a child has a camera, this node is covered. Otherwise it needs cover from its parent.",
   "steps": ["Nil → 2 (covered, so leaves don't get cameras).", "Child 0 → camera here, return 1.", "Child 1 → return 2. Else return 0.", "Root returns 0 → one more camera."],
   "note": "Same answer as the DP, with one integer per node.",
   "why": "<b>Why is greedy right?</b> Moving a camera from a leaf to its parent never uncovers anything and covers more, so cameras go as high as the bottom-most uncovered nodes allow.",
   "code": """func minCameraCover(_ root: TreeNode?) -> Int {
    var cameras = 0
    // 0 = needs cover, 1 = has a camera, 2 = covered
    func dfs(_ node: TreeNode?) -> Int {
        guard let n = node else { return 2 }
        let l = dfs(n.left), r = dfs(n.right)
        if l == 0 || r == 0 { cameras += 1; return 1 }
        return (l == 1 || r == 1) ? 2 : 0
    }
    if dfs(root) == 0 { cameras += 1 }  // root still uncovered
    return cameras
}"""},
 ],
 "dry": {"intro": "chain root → a → b → c → d (second example) · approach 2", "headers": ["Node", "Children say", "Returns", "cameras"],
         "rows": [["d (leaf)", "2, 2", "0 needs cover", "0"], ["c", "0", "1 camera", "1"], ["b", "1", "2 covered", "1"], ["a", "2", "0 needs cover", "1"], ["root", "0", "1 camera", "2 ✓"]], "hit": 4},
 "side": [["Three-state DP", "O(n)", "O(h)", "Weighted variants"], ["Greedy states", "O(n)", "O(h)", "Default answer"]],
 "trigger": "<b>Cover</b> every node of a tree with items that watch neighbours → post-order with states: needs cover / has item / covered.",
 "edges": "Single node → 1 · nil children count as covered · root left uncovered needs its own camera.",
 "related": "#337 House Robber III · #979 Distribute Coins in Binary Tree · #2477 Minimum Fuel Cost to Report to the Capital",
 "recall": "Nil = covered; a child needs cover → camera; a child has a camera → covered; else needs cover; fix the root.",
}

SUM_DISTANCES = {
 "id": "sum-of-distances-in-tree", "lc": 834, "title": "Sum of Distances in Tree", "diff": "Hard",
 "tags": ["Tree DP", "Rerooting"], "tech": "Reroot: moving to a child shifts size nodes closer",
 "problem": ["For a tree with n nodes, return for every node the sum of its distances to all other nodes.",
             "Compute the answer for one root with subtree sizes. Moving the root from u to its child v makes the size[v] nodes in v's subtree one step closer and the other n − size[v] nodes one step farther. So ans[v] = ans[u] − size[v] + (n − size[v])."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁴; edges form a tree."],
 "example": "n = 6, edges = [[0,1], [0,2], [2,3], [2,4], [2,5]] → [8, 12, 6, 10, 10, 10]",
 "example_note": "From 2: 1 + 2 + 1 + 1 + 1 = 6.",
 "approaches": [
  {"title": "BFS from every node", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each source, BFS gives every distance; add them up.",
   "steps": ["For each src: BFS, sum dist.", "Collect the sums."],
   "note": "9 · 10⁸ steps at the limit.",
   "code": """func sumOfDistancesInTree(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    return (0..<n).map { src in
        var dist = [Int](repeating: -1, count: n)
        var queue = [src], head = 0, total = 0
        dist[src] = 0
        while head < queue.count {
            let u = queue[head]; head += 1
            total += dist[u]
            for v in adj[u] where dist[v] == -1 {
                dist[v] = dist[u] + 1; queue.append(v)
            }
        }
        return total
    }
}"""},
  {"title": "Two passes: subtree sizes, then reroot", "time": "O(n)", "space": "O(n)",
   "intuition": "pass 1 (from leaves up) gives subtree sizes and the root's answer = sum of depths. Pass 2 (from the root down) applies the shift formula to each child.",
   "steps": ["BFS from 0: parent, depth, and an order where parents come first.", "Reverse order: size[parent] += size[u].",
             "ans[0] = Σ depth; in order: ans[u] = ans[parent] − size[u] + (n − size[u])."],
   "note": "Iterative BFS order avoids deep recursion on a long chain.",
   "code": """func sumOfDistancesInTree(_ n: Int, _ edges: [[Int]]) -> [Int] {
    var adj = [[Int]](repeating: [], count: n)
    for e in edges { adj[e[0]].append(e[1]); adj[e[1]].append(e[0]) }
    var parent = [Int](repeating: -1, count: n)
    var depth = [Int](repeating: 0, count: n), order = [0], i = 0
    while i < order.count {             // BFS: parents first
        let u = order[i]; i += 1
        for v in adj[u] where v != parent[u] {
            parent[v] = u; depth[v] = depth[u] + 1; order.append(v)
        }
    }
    var size = [Int](repeating: 1, count: n)
    for u in order.reversed() where u != 0 { size[parent[u]] += size[u] }
    var ans = [Int](repeating: 0, count: n)
    ans[0] = depth.reduce(0, +)
    for u in order where u != 0 {       // move the root down
        ans[u] = ans[parent[u]] - size[u] + (n - size[u])
    }
    return ans
}"""},
 ],
 "dry": {"intro": "n = 6, root 0 · sizes: 1 → 1, 2 → 4 · approach 2", "headers": ["Node", "Parent", "Formula", "ans"],
         "rows": [["0", "—", "depths 1+1+2+2+2", "8"], ["1", "0", "8 − 1 + 5", "12"], ["2", "0", "8 − 4 + 2", "6"], ["3", "2", "6 − 1 + 5", "10 ✓"]], "hit": 3},
 "side": [["BFS from each node", "O(n²)", "O(n)", "Small trees"], ["Reroot", "O(n)", "O(n)", "Default answer"]],
 "trigger": "<b>The same quantity for every node as root</b> → compute it for one root, then derive each child's value from its parent's.",
 "edges": "n = 1 → [0] · a path graph is the deepest case for recursion · use sizes from the fixed root.",
 "related": "#310 Minimum Height Trees · #2581 Count Number of Possible Root Nodes · #2858 Minimum Edge Reversals So Every Node Is Reachable",
 "recall": "size by post-order; ans[0] = Σ depth; ans[child] = ans[parent] − size[child] + n − size[child].",
}

K_EQUAL_SUBSETS = {
 "id": "partition-to-k-equal-sum-subsets", "lc": 698, "title": "Partition to K Equal Sum Subsets", "diff": "Medium",
 "tags": ["Bitmask DP", "Backtracking"], "tech": "dp[mask] = fill of the bucket being built",
 "problem": ["Can <code>nums</code> be split into k non-empty subsets with equal sums?",
             "Each subset must sum to target = total / k. Fill buckets one after another: if the numbers in mask can fill whole buckets plus a partial one, all that matters is how full the partial bucket is, <code>sum(mask) % target</code>. So one value per mask is enough."],
 "bullets": ["1 ≤ k ≤ n ≤ 16; 1 ≤ nums[i] ≤ 10⁴; each value appears at most 4 times."],
 "example": "nums = [4, 3, 2, 3, 5, 2, 1], k = 4 → true\nnums = [1, 2, 3, 4], k = 3 → false",
 "example_note": "First: (5), (1, 4), (2, 3), (2, 3).",
 "approaches": [
  {"title": "Backtracking into k buckets", "time": "O(kⁿ) worst, fast with pruning", "space": "O(n + k)",
   "intuition": "place numbers, largest first, into buckets that still have room. If a number fails in an empty bucket, it fails in every empty bucket.",
   "steps": ["Sort descending; any number &gt; target → false.", "place(i): try each bucket with room.", "Undo; stop trying once an empty bucket failed."],
   "note": "Largest first fails early; the empty-bucket break removes symmetric work.",
   "code": """func canPartitionKSubsets(_ nums: [Int], _ k: Int) -> Bool {
    let total = nums.reduce(0, +)
    if total % k != 0 { return false }
    let target = total / k, a = nums.sorted(by: >)
    if a[0] > target { return false }
    var bucket = [Int](repeating: 0, count: k)
    func place(_ i: Int) -> Bool {
        if i == a.count { return true }
        for b in 0..<k where bucket[b] + a[i] <= target {
            bucket[b] += a[i]
            if place(i + 1) { return true }
            bucket[b] -= a[i]
            if bucket[b] == 0 { break }  // empty buckets are alike
        }
        return false
    }
    return place(0)
}"""},
  {"title": "Bitmask DP on the current bucket's fill", "time": "O(2ⁿ · n)", "space": "O(2ⁿ)",
   "intuition": "fill[mask] = how full the current bucket is after using mask, or −1 if mask can't be arranged. Adding number i is allowed if it fits in the current bucket.",
   "steps": ["fill[0] = 0.", "For reachable mask and unused i with fill + nums[i] ≤ target: fill[mask | bit] = (fill + nums[i]) % target.", "Answer: fill[all] == 0."],
   "note": "Masks only grow, so increasing order visits each before its supersets.",
   "code": """func canPartitionKSubsets(_ nums: [Int], _ k: Int) -> Bool {
    let total = nums.reduce(0, +), n = nums.count
    if total % k != 0 { return false }
    let target = total / k
    // fill of the bucket being built; -1 = mask impossible
    var fill = [Int](repeating: -1, count: 1 << n)
    fill[0] = 0
    for mask in 0..<(1 << n) where fill[mask] >= 0 {
        for i in 0..<n where mask & (1 << i) == 0
            && fill[mask] + nums[i] <= target {
            fill[mask | (1 << i)] = (fill[mask] + nums[i]) % target
        }
    }
    return fill[(1 << n) - 1] == 0
}"""},
 ],
 "dry": {"intro": "[1, 2, 3, 4], k = 2 (target 5) · approach 2, selected masks", "headers": ["mask (items)", "fill", "Add", "New mask → fill"],
         "rows": [["{}", "0", "4", "{4} → 4"], ["{4}", "4", "1", "{1,4} → 0 (bucket done)"], ["{1,4}", "0", "2", "{1,2,4} → 2"], ["{1,2,4}", "2", "3", "all → 0 ✓"]], "hit": 3, "mono": True},
 "side": [["Backtracking", "O(kⁿ) worst", "O(n + k)", "Usually fast"], ["Bitmask DP", "O(2ⁿ·n)", "O(2ⁿ)", "Default answer"]],
 "trigger": "Split up to ~16 items into <b>groups with a fixed sum</b> → bitmask over used items; store only the current group's fill.",
 "edges": "total % k ≠ 0 → false · an item bigger than target → false · k = 1 → true.",
 "related": "#416 Partition Equal Subset Sum · #473 Matchsticks to Square · #1986 Minimum Number of Work Sessions to Finish the Tasks",
 "recall": "fill[0] = 0; add i if fill + nums[i] ≤ target; new fill = (fill + nums[i]) % target; answer fill[all] == 0.",
}

WORK_SESSIONS = {
 "id": "minimum-number-of-work-sessions", "lc": 1986, "title": "Minimum Number of Work Sessions to Finish the Tasks", "diff": "Medium",
 "tags": ["Bitmask DP", "Bin packing"], "tech": "dp[mask] = (sessions, time used in the last one)",
 "problem": ["Each task takes <code>tasks[i]</code> hours and must be finished inside one work session of at most <code>sessionTime</code> hours. Return the fewest sessions for all tasks.",
             "This is bin packing with n ≤ 14. For a set of done tasks, the best state is the fewest sessions, and among those the least time used in the current session. Comparing (sessions, used) as a pair picks exactly that."],
 "bullets": ["1 ≤ n ≤ 14; 1 ≤ tasks[i] ≤ 10; max(tasks) ≤ sessionTime ≤ 15."],
 "example": "tasks = [1, 2, 3], sessionTime = 3 → 2\ntasks = [3, 1, 3, 1, 1], sessionTime = 8 → 2",
 "example_note": "First: (1, 2) and (3).",
 "approaches": [
  {"title": "Backtracking into sessions", "time": "exponential, pruned", "space": "O(n)",
   "intuition": "place tasks (longest first) into an existing session with room or a new one; stop any branch that already uses as many sessions as the best found.",
   "steps": ["Sort descending; best = n.", "place(i): try each open session with room, then a new session.", "Prune when sessions ≥ best."],
   "note": "Works well in practice for n ≤ 14.",
   "code": """func minSessions(_ tasks: [Int], _ sessionTime: Int) -> Int {
    let t = tasks.sorted(by: >)
    var sessions: [Int] = [], best = t.count
    func place(_ i: Int) {
        if sessions.count >= best { return }    // can't improve
        if i == t.count { best = sessions.count; return }
        for s in sessions.indices
        where sessions[s] + t[i] <= sessionTime {
            sessions[s] += t[i]; place(i + 1); sessions[s] -= t[i]
        }
        sessions.append(t[i]); place(i + 1); sessions.removeLast()
    }
    place(0)
    return best
}"""},
  {"title": "Bitmask DP with (sessions, used) pairs", "time": "O(2ⁿ · n)", "space": "O(2ⁿ)",
   "intuition": "from each state, add one more task: into the current session if it fits, otherwise into a new one. Keep the smallest pair for each mask.",
   "steps": ["dp[0] = (1, 0).", "For each mask and unused i: fits → (s, used + t), else (s + 1, t).", "Keep the smaller tuple; answer dp[all].0."],
   "note": "Swift compares tuples left to right, so <code>&lt;</code> does the right thing.",
   "code": """func minSessions(_ tasks: [Int], _ sessionTime: Int) -> Int {
    let n = tasks.count, full = 1 << n
    // (sessions used, hours in the current session)
    var dp = [(Int, Int)](repeating: (Int.max, 0), count: full)
    dp[0] = (1, 0)
    for mask in 0..<full where dp[mask].0 != Int.max {
        let (s, used) = dp[mask]
        for i in 0..<n where mask & (1 << i) == 0 {
            let next = used + tasks[i] <= sessionTime
                ? (s, used + tasks[i]) : (s + 1, tasks[i])
            let m = mask | (1 << i)
            if next < dp[m] { dp[m] = next }
        }
    }
    return dp[full - 1].0
}"""},
 ],
 "dry": {"intro": "tasks [1, 2, 3], sessionTime 3 · approach 2, selected masks", "headers": ["mask", "dp", "Add", "Result"],
         "rows": [["{}", "(1, 0)", "1", "{1} = (1, 1)"], ["{1}", "(1, 1)", "2", "{1,2} = (1, 3)"], ["{1,2}", "(1, 3)", "3", "all = (2, 3)"], ["all", "(2, 3)", "—", "2 ✓"]], "hit": 3, "mono": True},
 "side": [["Backtracking", "pruned exponential", "O(n)", "Often fast"], ["Bitmask (s, used)", "O(2ⁿ·n)", "O(2ⁿ)", "Default answer"]],
 "trigger": "Pack ≤ ~15 items into the <b>fewest bins</b> of a capacity → bitmask DP with (bins used, fill of the last bin).",
 "edges": "One task → 1 · all tasks fit in one session → 1 · every task needs its own → n.",
 "related": "#698 Partition to K Equal Sum Subsets · #2305 Fair Distribution of Cookies · #1723 Find Minimum Time to Finish All Jobs",
 "recall": "dp[0] = (1, 0); add task: fits → (s, used + t) else (s + 1, t); keep the min tuple.",
}

FAIR_COOKIES = {
 "id": "fair-distribution-of-cookies", "lc": 2305, "title": "Fair Distribution of Cookies", "diff": "Medium",
 "tags": ["Bitmask DP", "Backtracking"], "tech": "Give each child a submask; minimise the maximum",
 "problem": ["Give every bag of cookies to one of k children. The unfairness is the largest total any child gets. Return the minimum unfairness.",
             "With n ≤ 8 bags, think in subsets: the first j children get some set of bags. dp[j][mask] = best unfairness when j children share exactly mask. The next child takes any submask of what is left."],
 "bullets": ["2 ≤ n ≤ 8; 2 ≤ k ≤ n; 1 ≤ cookies[i] ≤ 10⁵."],
 "example": "cookies = [8, 15, 10, 20, 8], k = 2 → 31\ncookies = [6, 1, 3, 2, 2, 4, 1, 2], k = 3 → 7",
 "example_note": "First: [8, 15, 8] and [10, 20].",
 "approaches": [
  {"title": "Backtracking with pruning", "time": "O(kⁿ) worst", "space": "O(k)",
   "intuition": "give each bag to each child in turn; stop a branch once some child already has at least the best answer.",
   "steps": ["give(i): try every child.", "Recurse only if that child stays below best.", "An empty child that failed means every empty child fails."],
   "note": "8⁸ = 1.6 · 10⁷ before pruning; pruning cuts most of it.",
   "code": """func distributeCookies(_ cookies: [Int], _ k: Int) -> Int {
    var child = [Int](repeating: 0, count: k), best = Int.max
    func give(_ i: Int) {
        if i == cookies.count { best = min(best, child.max()!); return }
        for c in 0..<k {
            child[c] += cookies[i]
            if child[c] < best { give(i + 1) }  // prune
            child[c] -= cookies[i]
            if child[c] == 0 { break }          // empty children are alike
        }
    }
    give(0)
    return best
}"""},
  {"title": "Bitmask DP over submasks", "time": "O(k · 3ⁿ)", "space": "O(2ⁿ)",
   "intuition": "sum[mask] is precomputed. With one child, dp = sum. Each extra child splits mask into what earlier children got and a submask for the new one: new[mask] = min over sub of max(dp[mask ^ sub], sum[sub]).",
   "steps": ["sum[mask] from mask without its lowest bit.", "dp = sum.", "k − 1 times: enumerate submasks with <code>sub = (sub − 1) &amp; mask</code>."],
   "note": "Enumerating all submasks of all masks costs 3ⁿ in total.",
   "code": """func distributeCookies(_ cookies: [Int], _ k: Int) -> Int {
    let n = cookies.count, full = 1 << n
    var sum = [Int](repeating: 0, count: full)
    for mask in 1..<full {
        let low = mask.trailingZeroBitCount
        sum[mask] = sum[mask & (mask - 1)] + cookies[low]
    }
    var dp = sum                        // one child takes all of mask
    for _ in 1..<k {
        var next = [Int](repeating: Int.max, count: full)
        for mask in 0..<full {
            var sub = mask
            while true {                // the new child takes sub
                next[mask] = min(next[mask], max(dp[mask ^ sub], sum[sub]))
                if sub == 0 { break }
                sub = (sub - 1) & mask
            }
        }
        dp = next
    }
    return dp[full - 1]
}"""},
 ],
 "dry": {"intro": "[8, 15, 10, 20, 8], k = 2 · approach 2, mask = all", "headers": ["sub (second child)", "first child", "max"],
         "rows": [["{20}", "8 + 15 + 10 + 8 = 41", "41"], ["{10, 20}", "8 + 15 + 8 = 31", "31"], ["{15, 20}", "26", "35"], ["best", "—", "31 ✓"]], "hit": 1, "mono": True},
 "side": [["Backtracking", "O(kⁿ) worst", "O(k)", "Prunes well"], ["Submask DP", "O(k·3ⁿ)", "O(2ⁿ)", "Default answer"]],
 "trigger": "Assign ≤ ~12 items to k people to <b>minimise the worst load</b> → submask DP, or backtracking with pruning.",
 "edges": "k = n → largest bag · equal bags → spread evenly · every child must get a bag only matters when k ≤ n (always here).",
 "related": "#1723 Find Minimum Time to Finish All Jobs · #1986 Minimum Number of Work Sessions to Finish the Tasks · #410 Split Array Largest Sum",
 "recall": "dp = sum; k − 1 times: new[mask] = min over sub ⊆ mask of max(dp[mask ^ sub], sum[sub]).",
}

CAMPUS_BIKES_II = {
 "id": "campus-bikes-ii", "lc": 1066, "title": "Campus Bikes II", "diff": "Medium",
 "tags": ["Bitmask DP", "Assignment"], "tech": "dp[bikes used]; the next worker is popcount(mask)",
 "problem": ["Assign each worker a different bike to minimise the total Manhattan distance. Return that total.",
             "Workers can be handled in a fixed order. If mask is the set of bikes already taken, then popcount(mask) workers are done and the next one is worker popcount(mask). So the state is just the mask."],
 "bullets": ["1 ≤ workers ≤ bikes ≤ 10; coordinates in [0, 1000)."],
 "example": "workers = [[0,0], [2,1]], bikes = [[1,2], [3,3]] → 6\nworkers = [[0,0], [1,1], [2,0]], bikes = [[1,0], [2,2], [2,1]] → 4",
 "example_note": "First: worker 0 → bike 0 (3), worker 1 → bike 1 (3).",
 "approaches": [
  {"title": "Backtracking over bikes", "time": "O(m! / (m − n)!)", "space": "O(m)",
   "intuition": "give worker w each free bike in turn; stop when the running cost reaches the best total.",
   "steps": ["assign(w, cost): prune at cost ≥ best.", "w == n → best = cost.", "Try each free bike."],
   "note": "10! = 3.6 · 10⁶ leaves in the worst case.",
   "code": """func assignBikes(_ workers: [[Int]], _ bikes: [[Int]]) -> Int {
    func d(_ w: Int, _ b: Int) -> Int {
        abs(workers[w][0] - bikes[b][0]) + abs(workers[w][1] - bikes[b][1])
    }
    var used = [Bool](repeating: false, count: bikes.count)
    var best = Int.max
    func assign(_ w: Int, _ cost: Int) {
        if cost >= best { return }
        if w == workers.count { best = cost; return }
        for b in bikes.indices where !used[b] {
            used[b] = true; assign(w + 1, cost + d(w, b)); used[b] = false
        }
    }
    assign(0, 0)
    return best
}"""},
  {"title": "Bitmask DP on used bikes", "time": "O(2ᵐ · m)", "space": "O(2ᵐ)",
   "intuition": "dp[mask] = least cost for the first popcount(mask) workers using exactly those bikes. Extend by giving the next worker any free bike.",
   "steps": ["dp[0] = 0.", "w = mask.nonzeroBitCount; if w == n, it's a candidate answer.", "Else for each free bike b: relax dp[mask | bit]."],
   "note": "Different masks with n bits are different ways of choosing bikes; take the minimum.",
   "code": """func assignBikes(_ workers: [[Int]], _ bikes: [[Int]]) -> Int {
    let n = workers.count, m = bikes.count
    var dp = [Int](repeating: Int.max, count: 1 << m)
    dp[0] = 0
    var best = Int.max
    for mask in 0..<(1 << m) where dp[mask] != Int.max {
        let w = mask.nonzeroBitCount        // next worker
        if w == n { best = min(best, dp[mask]); continue }
        for b in 0..<m where mask & (1 << b) == 0 {
            let cost = dp[mask] + abs(workers[w][0] - bikes[b][0])
                                + abs(workers[w][1] - bikes[b][1])
            dp[mask | (1 << b)] = min(dp[mask | (1 << b)], cost)
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "workers (0,0), (2,1) · bikes (1,2), (3,3) · approach 2", "headers": ["mask", "dp", "Worker", "Moves"],
         "rows": [["00", "0", "0", "bike 0: 3, bike 1: 6"], ["01", "3", "1", "bike 1: 3 + 3 = 6"], ["10", "6", "1", "bike 0: 6 + 2 = 8"], ["11", "6", "done", "best 6 ✓"]], "hit": 3, "mono": True},
 "side": [["Backtracking", "O(m!/(m−n)!)", "O(m)", "Tiny input"], ["Bitmask DP", "O(2ᵐ·m)", "O(2ᵐ)", "Default answer"]],
 "trigger": "One-to-one <b>assignment</b> with ≤ ~15 on one side → bitmask of the used side; the other side's index is popcount.",
 "edges": "workers == bikes → a full permutation · ties don't matter, only the total · Manhattan distance, not Euclidean.",
 "related": "#1057 Campus Bikes · #1947 Maximum Compatibility Score Sum · #1879 Minimum XOR Sum of Two Arrays",
 "recall": "dp[mask] over bikes; worker = popcount(mask); relax each free bike; answer min over masks with n bits.",
}

ACCOUNT_BALANCING = {
 "id": "optimal-account-balancing", "lc": 465, "title": "Optimal Account Balancing", "diff": "Hard",
 "tags": ["Bitmask DP", "Backtracking"], "tech": "Most groups that sum to zero",
 "problem": ["Given transactions <code>[from, to, amount]</code>, return the fewest transfers that settle all debts.",
             "Only each person's net balance matters. A group of people whose balances sum to zero can be settled with (group size − 1) transfers. So the answer is n − (the most disjoint zero-sum groups the balances split into)."],
 "bullets": ["1 ≤ transactions ≤ 8; at most 12 people; 1 ≤ amount ≤ 100."],
 "example": "[[0,1,10], [2,0,5]] → 2\n[[0,1,10], [1,0,1], [1,2,5], [2,0,5]] → 1",
 "example_note": "Second: balances 0: −4, 1: +4, 2: 0 → one transfer.",
 "approaches": [
  {"title": "Backtracking: settle the first open balance", "time": "O(n!) worst", "space": "O(n)",
   "intuition": "take the first person with a non-zero balance and let them settle fully with some later person of the opposite sign; recurse.",
   "steps": ["Net balances, zeros dropped.", "settle(i): skip zeros; if done → 0.", "For j &gt; i with opposite sign: debt[j] += debt[i], 1 + settle(i + 1), undo."],
   "note": "The classic accepted solution for these small sizes.",
   "code": """func minTransfers(_ transactions: [[Int]]) -> Int {
    var bal: [Int: Int] = [:]
    for t in transactions {
        bal[t[0], default: 0] -= t[2]; bal[t[1], default: 0] += t[2]
    }
    var debt = bal.values.filter { $0 != 0 }
    func settle(_ i: Int) -> Int {
        var i = i
        while i < debt.count && debt[i] == 0 { i += 1 }
        if i == debt.count { return 0 }
        var best = Int.max
        for j in (i + 1)..<debt.count where debt[i] * debt[j] < 0 {
            debt[j] += debt[i]              // i settles with j
            best = min(best, 1 + settle(i + 1))
            debt[j] -= debt[i]
        }
        return best
    }
    return settle(0)
}"""},
  {"title": "Bitmask DP: most zero-sum groups", "time": "O(2ⁿ · n)", "space": "O(2ⁿ)",
   "intuition": "groups[mask] = the most zero-sum groups that mask can be split into. Removing any one person gives the best of the smaller mask; if mask itself sums to zero, one more group closes.",
   "steps": ["sum[mask] from mask without its lowest bit.", "groups[mask] = max over i in mask of groups[mask ^ bit], + 1 if sum[mask] == 0.", "Answer: n − groups[all]."],
   "note": "Adding people one at a time, a group closes exactly when the running sum hits zero.",
   "code": """func minTransfers(_ transactions: [[Int]]) -> Int {
    var bal: [Int: Int] = [:]
    for t in transactions {
        bal[t[0], default: 0] -= t[2]; bal[t[1], default: 0] += t[2]
    }
    let debt = bal.values.filter { $0 != 0 }
    let n = debt.count, full = 1 << n
    var sum = [Int](repeating: 0, count: full)
    var groups = [Int](repeating: 0, count: full)
    for mask in 1..<full {
        sum[mask] = sum[mask & (mask - 1)] + debt[mask.trailingZeroBitCount]
        var best = 0
        for i in 0..<n where mask & (1 << i) != 0 {
            best = max(best, groups[mask ^ (1 << i)])
        }
        groups[mask] = best + (sum[mask] == 0 ? 1 : 0)
    }
    return n - groups[full - 1]
}"""},
 ],
 "dry": {"intro": "balances [−4, +4] from the second example · approach 2", "headers": ["mask", "sum", "groups", "Why"],
         "rows": [["{a}", "−4", "0", "not zero"], ["{b}", "+4", "0", "not zero"], ["{a, b}", "0", "0 + 1 = 1", "closes a group"], ["answer", "—", "n − 1 = 1", "1 transfer ✓"]], "hit": 3, "mono": True},
 "side": [["Backtracking", "O(n!) worst", "O(n)", "Usual answer"], ["Zero-sum groups DP", "O(2ⁿ·n)", "O(2ⁿ)", "Default answer"]],
 "trigger": "Fewest transfers to <b>settle balances</b> → net balances; answer n − max number of zero-sum groups.",
 "edges": "Everyone already even → 0 · two people → 1 · drop zero balances first.",
 "related": "#1986 Minimum Number of Work Sessions to Finish the Tasks · #698 Partition to K Equal Sum Subsets · #2305 Fair Distribution of Cookies",
 "recall": "groups[mask] = max groups[mask − i] + (sum[mask] == 0); answer n − groups[all].",
}

PAINT_GRID = {
 "id": "painting-a-grid-with-three-different-colors", "lc": 1931, "title": "Painting a Grid With Three Different Colors", "diff": "Hard",
 "tags": ["Profile DP", "Bitmask DP"], "tech": "States are whole valid columns",
 "problem": ["Count the ways to colour an m × n grid with three colours so that no two adjacent cells match, modulo 10⁹ + 7.",
             "With m ≤ 5, a column has at most 3 · 2⁴ = 48 valid colourings. A column only interacts with its neighbour: two columns fit if they differ in every row. So count over columns, with the state being the last column's colouring."],
 "bullets": ["1 ≤ m ≤ 5; 1 ≤ n ≤ 1000."],
 "example": "m = 1, n = 1 → 3\nm = 1, n = 2 → 6\nm = 5, n = 5 → 580986",
 "example_note": "m = 1, n = 2: 3 choices, then 2.",
 "approaches": [
  {"title": "Fill cell by cell (backtracking)", "time": "O(3^(m·n))", "space": "O(m · n)",
   "intuition": "go column by column, top to bottom, trying every colour that differs from the cell above and the cell to the left.",
   "steps": ["Cell k: row k % m, column k / m.", "Try colours not equal to the top and left neighbours.", "Count completed grids."],
   "note": "Only for checking tiny grids.",
   "code": """func colorTheGrid(_ m: Int, _ n: Int) -> Int {
    let row = [Int](repeating: -1, count: n)
    var g = [[Int]](repeating: row, count: m)
    func fill(_ k: Int) -> Int {
        if k == m * n { return 1 }
        let r = k % m, c = k / m        // column by column
        var ways = 0
        for color in 0..<3 {
            if r > 0 && g[r - 1][c] == color { continue }
            if c > 0 && g[r][c - 1] == color { continue }
            g[r][c] = color
            ways = (ways + fill(k + 1)) % 1_000_000_007
        }
        g[r][c] = -1
        return ways
    }
    return fill(0)
}"""},
  {"title": "DP over valid columns", "time": "O(n · S²), S ≤ 48", "space": "O(S²)",
   "intuition": "list every valid column, precompute which pairs can stand side by side, then count column by column: ways[b] = sum of ways[a] over compatible a.",
   "steps": ["Build columns top to bottom, each colour differing from the one above.", "fits[a] = columns differing from a in every row.", "Start with 1 way per column; n − 1 transitions; sum."],
   "note": "A matrix power would make n huge feasible; not needed for n ≤ 1000.",
   "code": """func colorTheGrid(_ m: Int, _ n: Int) -> Int {
    let mod = 1_000_000_007
    var cols: [[Int]] = [[]]            // every valid column
    for _ in 0..<m {
        cols = cols.flatMap { c in
            (0..<3).filter { c.last != $0 }.map { c + [$0] }
        }
    }
    let s = cols.count
    var fits = [[Int]](repeating: [], count: s)
    for a in 0..<s {
        for b in 0..<s
        where zip(cols[a], cols[b]).allSatisfy({ $0 != $1 }) {
            fits[a].append(b)
        }
    }
    var ways = [Int](repeating: 1, count: s)
    for _ in 1..<n {
        var next = [Int](repeating: 0, count: s)
        for a in 0..<s {
            for b in fits[a] { next[b] = (next[b] + ways[a]) % mod }
        }
        ways = next
    }
    return ways.reduce(0) { ($0 + $1) % mod }
}"""},
 ],
 "dry": {"intro": "m = 1, n = 2 · approach 2", "headers": ["Step", "Columns", "ways"],
         "rows": [["valid columns", "[0], [1], [2]", "1, 1, 1"], ["fits", "each fits the other two", "—"], ["column 2", "2 + 2 + 2", "6 ✓"]], "hit": 2},
 "side": [["Cell by cell", "O(3^(mn))", "O(mn)", "Checking only"], ["Column-state DP", "O(n·S²)", "O(S²)", "Default answer"]],
 "trigger": "Count fillings of a <b>narrow grid</b> with local rules → the state is a whole column (row); precompute which states can be neighbours.",
 "edges": "m = 1 → 3 · 2ⁿ⁻¹ · n = 1 → number of valid columns · take the modulus at every addition.",
 "related": "#1411 Number of Ways to Paint N × 3 Grid · #1659 Maximize Grid Happiness · #935 Knight Dialer",
 "recall": "Enumerate valid columns; fits = differ in every row; ways[b] = Σ ways[a] over fits; n − 1 rounds.",
}

VISIT_ALL_NODES = {
 "id": "shortest-path-visiting-all-nodes", "lc": 847, "title": "Shortest Path Visiting All Nodes", "diff": "Hard",
 "tags": ["Bitmask", "BFS", "Graph"], "tech": "BFS over (node, visited mask)",
 "problem": ["Return the length of the shortest walk that visits every node of a connected undirected graph. You may start and end anywhere and reuse nodes and edges.",
             "Where you are and which nodes you have seen is all that matters, so the state is (node, mask). Every edge costs 1, so a BFS from all n start states at once finds the first state whose mask has every bit set."],
 "bullets": ["1 ≤ n ≤ 12; the graph is connected."],
 "example": "[[1, 2, 3], [0], [0], [0]] → 4\n[[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]] → 4",
 "example_note": "First: 1 → 0 → 2 → 0 → 3.",
 "approaches": [
  {"title": "All-pairs distances + try every order", "time": "O(n³ + n! · n)", "space": "O(n²)",
   "intuition": "the best walk visits the nodes in some order, moving along shortest paths between them. Compute all distances, then try every order with pruning.",
   "steps": ["Floyd–Warshall distances.", "Backtrack over orders; cost adds d[previous][next].", "Prune once cost ≥ best."],
   "note": "12! orders without pruning: only for small n. Held-Karp DP over (mask, last) fixes it.",
   "code": """func shortestPathLength(_ graph: [[Int]]) -> Int {
    let n = graph.count
    let row = [Int](repeating: n * n, count: n)
    var d = [[Int]](repeating: row, count: n)
    for u in 0..<n {
        d[u][u] = 0
        for v in graph[u] { d[u][v] = 1 }
    }
    for k in 0..<n {
        for i in 0..<n {
            for j in 0..<n { d[i][j] = min(d[i][j], d[i][k] + d[k][j]) }
        }
    }
    var best = Int.max, order: [Int] = []
    var used = [Bool](repeating: false, count: n)
    func tour(_ cost: Int) {
        if cost >= best { return }
        if order.count == n { best = cost; return }
        for v in 0..<n where !used[v] {
            let step = order.last.map { d[$0][v] } ?? 0
            used[v] = true; order.append(v)
            tour(cost + step)
            order.removeLast(); used[v] = false
        }
    }
    tour(0)
    return best
}"""},
  {"title": "Multi-source BFS over (node, mask)", "time": "O(2ⁿ · n²)", "space": "O(2ⁿ · n)",
   "intuition": "start from every (v, {v}) at distance 0. Each move goes to a neighbour and adds it to the mask. The first full mask popped gives the answer.",
   "steps": ["Queue all (v, 1 &lt;&lt; v); mark seen.", "Process level by level; full mask → return steps.", "Push unseen (neighbour, mask | bit)."],
   "note": "2¹² · 12 = 49 152 states.",
   "code": """func shortestPathLength(_ graph: [[Int]]) -> Int {
    let n = graph.count, all = (1 << n) - 1
    let row = [Bool](repeating: false, count: 1 << n)
    var seen = [[Bool]](repeating: row, count: n)
    var queue: [(Int, Int)] = []        // (node, visited mask)
    for v in 0..<n { queue.append((v, 1 << v)); seen[v][1 << v] = true }
    var head = 0, steps = 0
    while head < queue.count {
        let levelEnd = queue.count
        while head < levelEnd {
            let (u, mask) = queue[head]; head += 1
            if mask == all { return steps }
            for v in graph[u] {
                let m = mask | (1 << v)
                if !seen[v][m] { seen[v][m] = true; queue.append((v, m)) }
            }
        }
        steps += 1
    }
    return 0
}"""},
 ],
 "dry": {"intro": "star: 0 joined to 1, 2, 3 · approach 2", "headers": ["Steps", "Some states reached", "Full?"],
         "rows": [["0", "(1, {1}), (2, {2}), (3, {3}), (0, {0})", "no"], ["1", "(0, {0,1})", "no"], ["2", "(2, {0,1,2})", "no"], ["3", "(0, {0,1,2})", "no"], ["4", "(3, {0,1,2,3})", "yes → 4 ✓"]], "hit": 4, "mono": True},
 "side": [["Floyd + orders", "O(n!·n)", "O(n²)", "Very small n"], ["BFS (node, mask)", "O(2ⁿ·n²)", "O(2ⁿ·n)", "Default answer"]],
 "trigger": "Shortest walk that must <b>visit every node</b> of a small graph → state (node, visited mask); BFS if edges cost 1.",
 "edges": "n = 1 → 0 · revisiting nodes is allowed (the mask handles it) · start anywhere: seed every node.",
 "related": "#943 Find the Shortest Superstring · #1494 Parallel Courses II · #864 Shortest Path to Get All Keys",
 "recall": "Seed (v, {v}) for all v; BFS by levels; push (nbr, mask | bit) once; first full mask → steps.",
}

UNIQUE_DIGITS = {
 "id": "count-numbers-with-unique-digits", "lc": 357, "title": "Count Numbers with Unique Digits", "diff": "Medium",
 "tags": ["Digit DP", "Combinatorics"], "tech": "Choices per position: 9, 9, 8, 7, …",
 "problem": ["Count the numbers x with 0 ≤ x &lt; 10ⁿ whose digits are all different.",
             "Count by length. One-digit numbers: 10 (including 0). For length L ≥ 2, the first digit has 9 choices (not 0) and each next digit has one fewer than before: 9, then 9, 8, 7, … Add the counts for lengths 1 to n."],
 "bullets": ["0 ≤ n ≤ 8."],
 "example": "n = 2 → 91\nn = 0 → 1",
 "example_note": "100 numbers below 100, minus 11, 22, …, 99.",
 "approaches": [
  {"title": "Check every number", "time": "O(10ⁿ · n)", "space": "O(1)",
   "intuition": "test each number's digits with a 10-bit mask.",
   "steps": ["For x below 10ⁿ: take digits; a repeated bit → not unique.", "Count the unique ones."],
   "note": "10⁸ numbers at n = 8: slow.",
   "code": """func countNumbersWithUniqueDigits(_ n: Int) -> Int {
    var limit = 1
    for _ in 0..<n { limit *= 10 }
    var count = 0
    for x in 0..<limit {
        var seen = 0, y = x, unique = true
        repeat {
            let d = y % 10
            if seen & (1 << d) != 0 { unique = false; break }
            seen |= 1 << d
            y /= 10
        } while y > 0
        if unique { count += 1 }
    }
    return count
}"""},
  {"title": "Count by length", "time": "O(n)", "space": "O(1)",
   "intuition": "length L contributes 9 · 9 · 8 · … (L factors). Build each term from the previous one.",
   "steps": ["n = 0 → 1.", "total = 10 (lengths 0 and 1), term = 9.", "For L = 2…n: term *= 11 − L; total += term."],
   "note": "Beyond 10 digits a repeat is forced, so the count stops growing.",
   "code": """func countNumbersWithUniqueDigits(_ n: Int) -> Int {
    if n == 0 { return 1 }
    var total = 10, term = 9            // 0...9, first digit 1...9
    for len in stride(from: 2, through: min(n, 10), by: 1) {
        term *= 11 - len                // 9, 8, 7, ... digits left
        total += term
    }
    return total
}"""},
 ],
 "dry": {"intro": "n = 3 · approach 2", "headers": ["Length", "term", "total"],
         "rows": [["1", "—", "10"], ["2", "9 · 9 = 81", "91"], ["3", "81 · 8 = 648", "739 ✓"]], "hit": 2},
 "side": [["Check all", "O(10ⁿ·n)", "O(1)", "Verifying"], ["Count by length", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Count numbers below 10ⁿ with a <b>digit rule</b> that only depends on which digits are used → count position by position.",
 "edges": "n = 0 → 1 (just 0) · n &gt; 10 → same as n = 10 · leading zeros don't count as digits.",
 "related": "#233 Number of Digit One · #902 Numbers At Most N Given Digit Set · #1012 Numbers With Repeated Digits",
 "recall": "total = 10, term = 9; for L ≥ 2: term *= 11 − L, total += term.",
}

DIGIT_ONE = {
 "id": "number-of-digit-one", "lc": 233, "title": "Number of Digit One", "diff": "Hard",
 "tags": ["Digit DP", "Math"], "tech": "Count ones position by position",
 "problem": ["Count how many times the digit 1 appears in all numbers from 0 to n.",
             "Look at one position at a time, say the tens. Split n into the digits above it (high), the digit there (cur) and below it (low). The ones at this position come in full cycles of 10 each per value of high, plus a partial cycle that depends on cur."],
 "bullets": ["0 ≤ n ≤ 10⁹."],
 "example": "n = 13 → 6\nn = 0 → 0",
 "example_note": "1, 10, 11 (two), 12, 13.",
 "approaches": [
  {"title": "Count digits of every number", "time": "O(n log n)", "space": "O(1)",
   "intuition": "walk 1…n and count the 1s in each.",
   "steps": ["For x in 1…n: peel digits, count 1s."],
   "note": "10⁹ numbers: too slow.",
   "code": """func countDigitOne(_ n: Int) -> Int {
    var total = 0
    for x in stride(from: 1, through: n, by: 1) {
        var y = x
        while y > 0 {
            if y % 10 == 1 { total += 1 }
            y /= 10
        }
    }
    return total
}"""},
  {"title": "Digit DP with a tight flag", "time": "O(d² · 10)", "space": "O(d²)", "tier": "Better",
   "intuition": "build numbers digit by digit from the left. While still equal to n's prefix (tight), the next digit is at most n's; once below, any digit works and the result can be memoised by (position, ones so far).",
   "steps": ["f(pos, ones, tight): end → ones.", "Try digits 0…(tight ? n[pos] : 9).", "Memoise only when not tight."],
   "note": "The general template for counting numbers ≤ n with a digit property.",
   "code": """func countDigitOne(_ n: Int) -> Int {
    let d = String(n).utf8.map { Int($0) - 48 }
    let row = [Int?](repeating: nil, count: d.count + 1)
    var memo = [[Int?]](repeating: row, count: d.count)
    func f(_ pos: Int, _ ones: Int, _ tight: Bool) -> Int {
        if pos == d.count { return ones }
        if !tight, let v = memo[pos][ones] { return v }
        var total = 0
        for digit in 0...(tight ? d[pos] : 9) {
            total += f(pos + 1, ones + (digit == 1 ? 1 : 0),
                       tight && digit == d[pos])
        }
        if !tight { memo[pos][ones] = total }
        return total
    }
    return f(0, 0, true)
}"""},
  {"title": "Formula per position", "time": "O(log n)", "space": "O(1)", "tier": "Optimal",
   "intuition": "at position p (1, 10, 100, …): high · p ones from complete cycles; plus p more if cur &gt; 1, or low + 1 if cur == 1.",
   "steps": ["high = n / (10p), cur = (n / p) % 10, low = n % p.", "total += high · p.", "cur &gt; 1 → + p; cur == 1 → + low + 1."],
   "note": "Same idea works for any digit d ≥ 1 by comparing cur with d.",
   "code": """func countDigitOne(_ n: Int) -> Int {
    var total = 0, p = 1
    while p <= n {
        let high = n / (p * 10), cur = (n / p) % 10, low = n % p
        total += high * p               // full cycles at this place
        if cur > 1 {
            total += p
        } else if cur == 1 {
            total += low + 1
        }
        p *= 10
    }
    return total
}"""},
 ],
 "dry": {"intro": "n = 13 · approach 3", "headers": ["p", "high, cur, low", "Adds", "total"],
         "rows": [["1", "1, 3, 0", "1 · 1 + 1 (cur &gt; 1)", "2"], ["10", "0, 1, 3", "0 + (3 + 1)", "6 ✓"]], "hit": 1},
 "side": [["Count each number", "O(n log n)", "O(1)", "Tiny n"], ["Digit DP", "O(d²·10)", "O(d²)", "General template"], ["Per-position formula", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Count a <b>digit's occurrences</b> (or a digit property) over 0…n → split n at each position into high, cur, low; or digit DP with a tight flag.",
 "edges": "n = 0 → 0 · watch p · 10 overflow only near Int.max · cur == 1 is the partial case.",
 "related": "#357 Count Numbers with Unique Digits · #902 Numbers At Most N Given Digit Set · #2376 Count Special Integers",
 "recall": "For p = 1, 10, …: total += high · p + (cur &gt; 1 ? p : cur == 1 ? low + 1 : 0).",
}

DIGIT_SET = {
 "id": "numbers-at-most-n-given-digit-set", "lc": 902, "title": "Numbers At Most N Given Digit Set", "diff": "Hard",
 "tags": ["Digit DP", "Counting"], "tech": "All shorter numbers, then walk n's digits",
 "problem": ["Using digits from the sorted set <code>digits</code> (any number of times), how many positive integers ≤ n can be written?",
             "Numbers shorter than n always fit: k¹ + k² + … for lengths below n's. For n's own length, go digit by digit: every allowed digit smaller than n's digit there frees all later positions (k^rest each); a digit equal to n's keeps you tight; if none is equal, stop."],
 "bullets": ["1 ≤ digits.length ≤ 9; digits are '1'…'9', sorted and unique.", "1 ≤ n ≤ 10⁹."],
 "example": "digits = [1, 3, 5, 7], n = 100 → 20\ndigits = [1, 4, 9], n = 1 000 000 000 → 29523",
 "example_note": "4 one-digit + 16 two-digit numbers; none of length 3 is ≤ 100.",
 "approaches": [
  {"title": "Generate numbers level by level", "time": "O(answer)", "space": "O(kᴸ)",
   "intuition": "start from 0 and keep appending digits while the number stays ≤ n, counting every number made.",
   "steps": ["frontier = [0].", "Next level: x · 10 + d for allowed d, if ≤ n.", "Add each level's size."],
   "note": "The answer can be 10⁸⁺ for nine digits: only for small n.",
   "code": """func atMostNGivenDigitSet(_ digits: [String], _ n: Int) -> Int {
    let ds = digits.map { Int($0)! }
    var count = 0, frontier = [0]
    while !frontier.isEmpty {
        var next: [Int] = []
        for x in frontier {
            for d in ds where x * 10 + d <= n { next.append(x * 10 + d) }
        }
        count += next.count
        frontier = next
    }
    return count
}"""},
  {"title": "Shorter lengths + tight walk", "time": "O(L · k)", "space": "O(L)",
   "intuition": "count k^len for every shorter length. Then for each position of n: (digits smaller than n's) · k^(remaining), and continue only if n's digit is allowed. Reaching the end counts n itself.",
   "steps": ["total = k + k² + … + k^(L − 1).", "Position i: total += smaller · k^(L − i − 1).", "n's digit not allowed → return; finished → total + 1."],
   "note": "The tight-prefix walk is the hand-written form of digit DP.",
   "code": """func atMostNGivenDigitSet(_ digits: [String], _ n: Int) -> Int {
    let s = String(n).utf8.map { Int($0) - 48 }
    let ds = digits.map { Int($0)! }, k = ds.count, L = s.count
    var total = 0, power = 1
    for _ in 1..<L { power *= k; total += power }   // shorter
    for (i, digit) in s.enumerated() {  // same length, stay tight
        var rest = 1
        for _ in 0..<(L - i - 1) { rest *= k }
        total += ds.filter { $0 < digit }.count * rest
        if !ds.contains(digit) { return total }
    }
    return total + 1                    // n itself is writable
}"""},
 ],
 "dry": {"intro": "digits [1, 3, 5, 7], n = 100 · approach 2", "headers": ["Step", "Adds", "total"],
         "rows": [["lengths 1, 2", "4 + 16", "20"], ["pos 0 (n digit 1)", "0 smaller · 16", "20"], ["pos 1 (n digit 0)", "0 smaller · 4; 0 not allowed → stop", "20 ✓"]], "hit": 2},
 "side": [["Generate", "O(answer)", "O(kᴸ)", "Small n"], ["Count + tight walk", "O(L·k)", "O(L)", "Default answer"]],
 "trigger": "Count numbers ≤ n made from <b>allowed digits</b> → all shorter lengths, then a tight walk along n's digits.",
 "edges": "n's first digit smaller than every allowed digit → only shorter ones · n made entirely of allowed digits → +1 · one-digit n.",
 "related": "#233 Number of Digit One · #357 Count Numbers with Unique Digits · #600 Non-negative Integers without Consecutive Ones",
 "recall": "Σ k^len for shorter; per position add smaller · k^rest; stop if n's digit isn't allowed; else + 1.",
}

KNIGHT_PROBABILITY = {
 "id": "knight-probability-in-chessboard", "lc": 688, "title": "Knight Probability in Chessboard", "diff": "Medium",
 "tags": ["Probability DP", "Grid"], "tech": "Spread probability one move at a time",
 "problem": ["A knight starts at (row, column) on an n × n board and makes k random moves, each of the 8 directions with probability 1/8, even off the board. Return the probability it is still on the board after k moves.",
             "Track a probability for every square. After each move, each square sends 1/8 of its probability to each of its 8 targets; mass sent off the board is lost. The answer is the mass left after k rounds."],
 "bullets": ["1 ≤ n ≤ 25; 0 ≤ k ≤ 100."],
 "example": "n = 3, k = 2, row = 0, column = 0 → 0.0625\nn = 1, k = 0 → 1",
 "example_note": "From a corner of 3 × 3, 2 of 8 moves stay on; then 2 of 8 again: 1/16.",
 "approaches": [
  {"title": "Recursion over every move sequence", "time": "O(8ᵏ)", "space": "O(k)",
   "intuition": "p(r, c, left) = 0 if off the board, 1 if no moves left, else the average of p over the 8 moves.",
   "steps": ["Off the board → 0.", "left == 0 → 1.", "Average the eight recursive calls."],
   "note": "Memoising on (r, c, left) turns this into the DP below.",
   "code": """func knightProbability(_ n: Int, _ k: Int,
                       _ row: Int, _ column: Int) -> Double {
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    func p(_ r: Int, _ c: Int, _ left: Int) -> Double {
        if r < 0 || r >= n || c < 0 || c >= n { return 0 }
        if left == 0 { return 1 }
        return moves.reduce(0) { $0 + p(r + $1.0, c + $1.1, left - 1) } / 8
    }
    return p(row, column, k)
}"""},
  {"title": "Board of probabilities, k rounds", "time": "O(k · n² · 8)", "space": "O(n²)",
   "intuition": "cur[r][c] = probability of being on (r, c) now. Each round builds next by spreading cur / 8 along the moves that stay on the board.",
   "steps": ["cur = 1 at the start square.", "k times: next[target] += cur[r][c] / 8 for each move on the board.", "Sum the board."],
   "note": "Two n × n boards are all the memory needed.",
   "code": """func knightProbability(_ n: Int, _ k: Int,
                       _ row: Int, _ column: Int) -> Double {
    let moves = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
    let empty = [[Double]](repeating: [Double](repeating: 0, count: n),
                           count: n)
    var cur = empty
    cur[row][column] = 1
    for _ in 0..<k {
        var next = empty
        for r in 0..<n {
            for c in 0..<n where cur[r][c] > 0 {
                for (dr, dc) in moves {
                    let nr = r + dr, nc = c + dc
                    if nr >= 0, nr < n, nc >= 0, nc < n {
                        next[nr][nc] += cur[r][c] / 8
                    }
                }
            }
        }
        cur = next
    }
    return cur.flatMap { $0 }.reduce(0, +)
}"""},
 ],
 "dry": {"intro": "n = 3, k = 2, start (0, 0) · approach 2", "headers": ["Round", "Squares with mass", "Total on board"],
         "rows": [["0", "(0,0) = 1", "1"], ["1", "(1,2) = 1/8, (2,1) = 1/8", "0.25"], ["2", "(0,0) = 1/32, (0,2) = 1/64, (2,0) = 1/64", "1/16 = 0.0625 ✓"]], "hit": 2},
 "side": [["Recursion", "O(8ᵏ)", "O(k)", "k ≤ 5"], ["Board DP", "O(k·n²·8)", "O(n²)", "Default answer"]],
 "trigger": "Probability after <b>k random steps</b> on a board → keep a probability per cell, spread it one step per round.",
 "edges": "k = 0 → 1 · n = 1 or 2: every move leaves the board · use Double throughout.",
 "related": "#576 Out of Boundary Paths · #935 Knight Dialer · #808 Soup Servings",
 "recall": "cur[start] = 1; k rounds: next[move] += cur / 8 if on board; answer Σ cur.",
}

SOUP_SERVINGS = {
 "id": "soup-servings", "lc": 808, "title": "Soup Servings", "diff": "Medium",
 "tags": ["Probability DP", "Memoisation"], "tech": "Units of 25 ml, and a cut-off for large n",
 "problem": ["Soups A and B start with n ml each. Each turn, with probability 1/4, serve (100, 0), (75, 25), (50, 50) or (25, 75) ml of (A, B), or what is left. Return P(A runs out first) + ½ · P(both run out together).",
             "All amounts are multiples of 25, so work in units: four steps (4,0), (3,1), (2,2), (1,3). On average A loses more, so for large n the answer is essentially 1; past about 4800 ml it is within 10⁻⁵ of 1, which is the allowed error."],
 "bullets": ["0 ≤ n ≤ 10⁹; answers within 10⁻⁵ are accepted."],
 "example": "n = 50 → 0.625\nn = 100 → 0.71875",
 "example_note": "n = 50: two units each; (4,0) and (3,1) empty A first, (2,2) empties both, (1,3) empties B.",
 "approaches": [
  {"title": "Memoised recursion in 25 ml units", "time": "O(m²), m = ⌈n / 25⌉ ≤ 192", "space": "O(m²)",
   "intuition": "p(a, b) = ½ if both are empty, 1 if only A is, 0 if only B is, else the average of the four next states.",
   "steps": ["n ≥ 4800 → 1.", "m = ⌈n / 25⌉.", "Memoise p(a, b) on the four moves."],
   "note": "The cut-off is what makes 10⁹ manageable.",
   "code": """func soupServings(_ n: Int) -> Double {
    if n >= 4800 { return 1 }           // within 1e-5 of 1
    let m = (n + 24) / 25               // 25 ml units
    let row = [Double?](repeating: nil, count: m + 1)
    var memo = [[Double?]](repeating: row, count: m + 1)
    func p(_ a: Int, _ b: Int) -> Double {
        if a <= 0 && b <= 0 { return 0.5 }
        if a <= 0 { return 1 }
        if b <= 0 { return 0 }
        if let v = memo[a][b] { return v }
        let v = 0.25 * (p(a - 4, b) + p(a - 3, b - 1)
                        + p(a - 2, b - 2) + p(a - 1, b - 3))
        memo[a][b] = v
        return v
    }
    return p(m, m)
}"""},
  {"title": "Bottom-up table", "time": "O(m²)", "space": "O(m²)",
   "intuition": "every move lowers a, so filling rows a = 1, 2, … in order has all needed values ready.",
   "steps": ["n == 0 → 0.5; n ≥ 4800 → 1.", "at(a, b) handles the empty cases, else reads dp.", "Fill dp[a][b] for a, b in 1…m."],
   "note": "No recursion; same table.",
   "code": """func soupServings(_ n: Int) -> Double {
    if n == 0 { return 0.5 }
    if n >= 4800 { return 1 }
    let m = (n + 24) / 25
    let row = [Double](repeating: 0, count: m + 1)
    var dp = [[Double]](repeating: row, count: m + 1)
    func at(_ a: Int, _ b: Int) -> Double {
        if a <= 0 && b <= 0 { return 0.5 }
        if a <= 0 { return 1 }
        if b <= 0 { return 0 }
        return dp[a][b]
    }
    for a in 1...m {
        for b in 1...m {
            dp[a][b] = 0.25 * (at(a - 4, b) + at(a - 3, b - 1)
                               + at(a - 2, b - 2) + at(a - 1, b - 3))
        }
    }
    return dp[m][m]
}"""},
 ],
 "dry": {"intro": "n = 50 → m = 2 · approach 1", "headers": ["Move", "Next (a, b)", "Value"],
         "rows": [["(4, 0)", "(−2, 2)", "1"], ["(3, 1)", "(−1, 1)", "1"], ["(2, 2)", "(0, 0)", "0.5"], ["(1, 3)", "(1, −1)", "0"], ["average", "—", "2.5 / 4 = 0.625 ✓"]], "hit": 4},
 "side": [["Memo recursion", "O(m²)", "O(m²)", "Default answer"], ["Bottom-up", "O(m²)", "O(m²)", "No recursion"]],
 "trigger": "Probability over a <b>random process on amounts</b> with a tolerance → DP on the state, plus a cut-off where the answer stops changing.",
 "edges": "n = 0 → 0.5 · round up to whole units · the threshold is checked, not guessed (1 − p(4800) &lt; 10⁻⁵).",
 "related": "#688 Knight Probability in Chessboard · #837 New 21 Game · #1227 Airplane Seat Assignment Probability",
 "recall": "Units of 25; p(a, b) = average of 4 moves; empty cases 0.5 / 1 / 0; n ≥ 4800 → 1.",
}

NEW_21_GAME = {
 "id": "new-21-game", "lc": 837, "title": "New 21 Game", "diff": "Medium",
 "tags": ["Probability DP", "Sliding window"], "tech": "p[x] = (window sum of drawing states) / maxPts",
 "problem": ["Start at 0 points and draw a uniform random integer from 1 to maxPts while your points are below k. Return the probability that you finish with at most n points.",
             "p[x] = probability of ever having exactly x points. You reach x by a draw from some y in [x − maxPts, x − 1] that was still drawing (y &lt; k). So p[x] is a window sum divided by maxPts, and the window slides by one each step."],
 "bullets": ["0 ≤ k ≤ n ≤ 10⁴; 1 ≤ maxPts ≤ 10⁴."],
 "example": "n = 10, k = 1, maxPts = 10 → 1.0\nn = 6, k = 1, maxPts = 10 → 0.6\nn = 21, k = 17, maxPts = 10 → 0.73278",
 "example_note": "Second: one draw, 6 of 10 values are ≤ 6.",
 "approaches": [
  {"title": "DP summing every predecessor", "time": "O(n · maxPts)", "space": "O(n)",
   "intuition": "p[x] = Σ p[x − card] / maxPts over cards with x − card in [0, k).",
   "steps": ["k == 0, or n ≥ k − 1 + maxPts → 1.", "p[0] = 1.", "Fill p[1…n]; answer Σ p[k…n]."],
   "note": "10⁸ steps at the limit.",
   "code": """func new21Game(_ n: Int, _ k: Int, _ maxPts: Int) -> Double {
    if k == 0 || n >= k - 1 + maxPts { return 1 }
    var p = [Double](repeating: 0, count: n + 1)
    p[0] = 1
    for x in stride(from: 1, through: n, by: 1) {
        for card in 1...maxPts where x - card >= 0 && x - card < k {
            p[x] += p[x - card] / Double(maxPts)   // came from y < k
        }
    }
    return p[k...n].reduce(0, +)
}"""},
  {"title": "Sliding window of drawing states", "time": "O(n)", "space": "O(n)",
   "intuition": "keep window = Σ p[y] for y in [x − maxPts, x − 1] with y &lt; k. p[x] = window / maxPts. Then x joins the window if x &lt; k (it keeps drawing) or counts toward the answer if x ≥ k.",
   "steps": ["window = 1 (p[0]).", "p[x] = window / maxPts.", "x &lt; k → window += p[x]; else answer += p[x].", "Drop p[x − maxPts] if it was in the window."],
   "note": "States ≥ k never feed later states: the game has stopped there.",
   "code": """func new21Game(_ n: Int, _ k: Int, _ maxPts: Int) -> Double {
    if k == 0 || n >= k - 1 + maxPts { return 1 }
    var p = [Double](repeating: 0, count: n + 1)
    p[0] = 1
    var window = 1.0                    // drawing states in reach
    var answer = 0.0
    for x in stride(from: 1, through: n, by: 1) {
        p[x] = window / Double(maxPts)
        if x < k { window += p[x] } else { answer += p[x] }
        if x - maxPts >= 0 && x - maxPts < k {
            window -= p[x - maxPts]     // leaves the window
        }
    }
    return answer
}"""},
 ],
 "dry": {"intro": "n = 6, k = 1, maxPts = 10 · approach 2", "headers": ["x", "p[x]", "x &lt; k?", "answer"],
         "rows": [["1", "1 / 10", "no", "0.1"], ["2", "1 / 10", "no", "0.2"], ["…", "…", "…", "…"], ["6", "1 / 10", "no", "0.6 ✓"]], "hit": 3,
         "note": "With k = 1 only p[0] is ever in the window."},
 "side": [["Sum predecessors", "O(n·maxPts)", "O(n)", "Small maxPts"], ["Sliding window", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Probability of a total where each state is reached from a <b>fixed-width range</b> of earlier states → sliding window sum.",
 "edges": "k = 0 → 1 · n ≥ k − 1 + maxPts → 1 (can't exceed n) · only states below k feed the window.",
 "related": "#808 Soup Servings · #688 Knight Probability in Chessboard · #1871 Jump Game VII",
 "recall": "p[x] = window / maxPts; x &lt; k → window += p[x], else answer += p[x]; drop p[x − maxPts] if &lt; k.",
}

TOPIC = {
 "num": "32", "name": "Advanced DP", "slug": "advanceddp",
 "lead": "Four DP families beyond tables over indices. <b>Tree DP</b> returns a few states from each subtree. <b>Bitmask DP</b> uses a set of chosen items as the state when there are at most about 16. <b>Digit DP</b> counts numbers up to n by walking its digits with a \"still tight\" flag. <b>Probability DP</b> carries probabilities instead of counts.",
 "subtopics": [
  {"name": "Tree DP", "spot": "choose nodes, cover nodes, count trees, or compute something for every node as root.",
   "move": "post-order: each node returns a small tuple of states built from its children; reroot with a second pass when every node needs an answer.",
   "template": "func dfs(_ node: TreeNode?) -> (take: Int, skip: Int) {\n    guard let n = node else { return (0, 0) }\n    let l = dfs(n.left), r = dfs(n.right)\n    return (n.val + l.skip + r.skip,\n            max(l.take, l.skip) + max(r.take, r.skip))\n}",
   "ids": ["house-robber-iii", "unique-binary-search-trees-ii", "number-of-ways-to-arrive-at-destination", "binary-tree-cameras", "sum-of-distances-in-tree"]},
  {"name": "Bitmask DP", "spot": "n ≤ ~16 items to split, assign, pack or visit, where only the set used so far matters.",
   "move": "dp[mask] (or dp[node][mask]); add one item, or one submask, at a time.",
   "template": "var dp = [Int](repeating: Int.max, count: 1 << n)\ndp[0] = 0\nfor mask in 0..<(1 << n) where dp[mask] != Int.max {\n    for i in 0..<n where mask & (1 << i) == 0 {\n        let m = mask | (1 << i)\n        dp[m] = min(dp[m], dp[mask] + cost(mask, i))\n    }\n}",
   "ids": ["partition-to-k-equal-sum-subsets", "minimum-number-of-work-sessions", "fair-distribution-of-cookies", "campus-bikes-ii",
           "optimal-account-balancing", "painting-a-grid-with-three-different-colors", "shortest-path-visiting-all-nodes"]},
  {"name": "Digit DP", "spot": "count numbers up to n (or below 10ⁿ) with a property of their digits.",
   "move": "walk n's digits from the left with a tight flag; once below n, the rest is free and can be counted or memoised.",
   "template": "func f(_ pos: Int, _ state: Int, _ tight: Bool) -> Int {\n    if pos == d.count { return accept(state) }\n    var total = 0\n    for x in 0...(tight ? d[pos] : 9) {\n        total += f(pos + 1, step(state, x),\n                   tight && x == d[pos])\n    }\n    return total\n}",
   "ids": ["count-numbers-with-unique-digits", "number-of-digit-one", "numbers-at-most-n-given-digit-set"]},
  {"name": "Probability DP", "spot": "random moves or draws, and the chance of ending in some condition.",
   "move": "DP over states with probabilities; spread mass forward, or average the next states; window sums when transitions cover a range.",
   "template": "var cur = start\nfor _ in 0..<steps {\n    var next = zero\n    for s in states where cur[s] > 0 {\n        for t in moves(s) { next[t] += cur[s] / Double(moves(s).count) }\n    }\n    cur = next\n}",
   "ids": ["knight-probability-in-chessboard", "soup-servings", "new-21-game"]},
 ],
}

_ALL = [ROBBER_III, UNIQUE_BST_II, WAYS_TO_ARRIVE, CAMERAS, SUM_DISTANCES, K_EQUAL_SUBSETS, WORK_SESSIONS, FAIR_COOKIES,
        CAMPUS_BIKES_II, ACCOUNT_BALANCING, PAINT_GRID, VISIT_ALL_NODES, UNIQUE_DIGITS, DIGIT_ONE, DIGIT_SET,
        KNIGHT_PROBABILITY, SOUP_SERVINGS, NEW_21_GAME]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
