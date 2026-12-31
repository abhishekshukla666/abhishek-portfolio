# Topic 33 · Advanced Data Structures (AlgoMaster AM-600). 7 problems.
# Logic tested in /home/claude/tests/ads_sweep_ports.py (Python ports vs brute force).

RANGE_SUM_MUTABLE = {
 "id": "range-sum-query-mutable", "lc": 307, "title": "Range Sum Query - Mutable", "diff": "Medium",
 "tags": ["Fenwick tree", "Segment tree"], "tech": "Point update, prefix query in O(log n)",
 "problem": ["Build <code>NumArray(nums)</code> with <code>update(index, val)</code> and <code>sumRange(left, right)</code>, many times each.",
             "A prefix-sum array answers sums in O(1) but an update must rewrite O(n) prefixes. A Fenwick tree (binary indexed tree) or a segment tree stores partial sums over power-of-two blocks, so both operations touch only O(log n) blocks."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁴; at most 3 · 10⁴ calls; −100 ≤ values ≤ 100."],
 "example": "NumArray([1, 3, 5])\nsumRange(0, 2) → 9\nupdate(1, 2)\nsumRange(0, 2) → 8",
 "example_note": "After the update the array is [1, 2, 5].",
 "approaches": [
  {"title": "Plain array", "time": "update O(1), sum O(n)", "space": "O(n)",
   "intuition": "store the values and add up the range on every query.",
   "steps": ["update: overwrite.", "sumRange: loop from left to right."],
   "note": "9 · 10⁸ additions in the worst case.",
   "code": """class NumArray {
    private var a: [Int]

    init(_ nums: [Int]) { a = nums }

    func update(_ index: Int, _ val: Int) { a[index] = val }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        a[left...right].reduce(0, +)
    }
}"""},
  {"title": "Iterative segment tree", "time": "O(log n) both", "space": "O(2n)", "tier": "Segment tree",
   "intuition": "leaves at t[n…2n − 1], each parent holds the sum of its two children. An update walks up from the leaf; a query walks two boundaries up and adds the nodes that fall inside.",
   "steps": ["Build: leaves, then t[i] = t[2i] + t[2i + 1] for i = n − 1 down to 1.", "update: set the leaf, recompute parents.",
             "sumRange over [l, r + 1): odd l → take t[l], l += 1; odd r → r −= 1, take t[r]; halve both."],
   "note": "The same shape handles min, max or gcd by changing the combine.",
   "code": """class NumArray {
    private var t: [Int]
    private let n: Int

    init(_ nums: [Int]) {
        n = nums.count
        t = [Int](repeating: 0, count: 2 * n)
        for i in 0..<n { t[n + i] = nums[i] }          // leaves
        for i in stride(from: n - 1, to: 0, by: -1) {
            t[i] = t[2 * i] + t[2 * i + 1]
        }
    }

    func update(_ index: Int, _ val: Int) {
        var i = index + n
        t[i] = val
        while i > 1 { i /= 2; t[i] = t[2 * i] + t[2 * i + 1] }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        var l = left + n, r = right + n + 1, s = 0     // [l, r)
        while l < r {
            if l & 1 == 1 { s += t[l]; l += 1 }
            if r & 1 == 1 { r -= 1; s += t[r] }
            l /= 2; r /= 2
        }
        return s
    }
}"""},
  {"title": "Fenwick tree", "time": "O(log n) both", "space": "O(n)", "tier": "Optimal",
   "intuition": "tree[i] holds the sum of the block that ends at i and has length <code>i &amp; −i</code> (the lowest set bit). Adding walks up by adding that bit; a prefix sum walks down by removing it.",
   "steps": ["1-based; build by adding each value.", "update: add (val − old) at index + 1.", "sumRange = prefix(right + 1) − prefix(left)."],
   "note": "The shortest correct structure for point update + prefix sum.",
   "why": "<b>Why i &amp; −i?</b> In two's complement, −i flips every bit above the lowest 1, so the AND keeps only that bit: the length of the block tree[i] covers.",
   "code": """class NumArray {
    private var tree: [Int]
    private var nums: [Int]

    init(_ nums: [Int]) {
        self.nums = nums
        tree = [Int](repeating: 0, count: nums.count + 1)
        for (i, x) in nums.enumerated() { add(i + 1, x) }
    }

    private func add(_ i: Int, _ delta: Int) {
        var i = i
        while i < tree.count { tree[i] += delta; i += i & -i }
    }

    private func prefix(_ i: Int) -> Int {     // first i values
        var i = i, s = 0
        while i > 0 { s += tree[i]; i -= i & -i }
        return s
    }

    func update(_ index: Int, _ val: Int) {
        add(index + 1, val - nums[index])
        nums[index] = val
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        prefix(right + 1) - prefix(left)
    }
}"""},
 ],
 "dry": {"intro": "Fenwick over [1, 3, 5] · approach 3", "headers": ["Step", "Touches", "Result"],
         "rows": [["build", "tree = [_, 1, 4, 5]", "—"], ["prefix(3)", "tree[3] + tree[2] = 5 + 4", "9"], ["update(1, 2)", "add −1 at 2, then 4 (stop)", "tree = [_, 1, 3, 5]"], ["prefix(3)", "5 + 3", "8 ✓"]], "hit": 3, "mono": True},
 "side": [["Plain array", "O(n) query", "O(n)", "Few queries"], ["Segment tree", "O(log n)", "O(2n)", "Other combine ops"], ["Fenwick", "O(log n)", "O(n)", "Default answer"]],
 "trigger": "Sums over ranges with <b>updates in between</b> → Fenwick tree (sums) or segment tree (any associative combine).",
 "edges": "left == right → one element · update to the same value adds 0 · use 1-based indices inside the Fenwick.",
 "related": "#303 Range Sum Query - Immutable · #308 Range Sum Query 2D - Mutable · #315 Count of Smaller Numbers After Self",
 "recall": "add: i += i &amp; −i; prefix: i −= i &amp; −i; sum(l, r) = prefix(r + 1) − prefix(l).",
}

RANGE_SUM_2D = {
 "id": "range-sum-query-2d-mutable", "lc": 308, "title": "Range Sum Query 2D - Mutable", "diff": "Medium",
 "tags": ["2-D Fenwick tree", "Prefix sums"], "tech": "A Fenwick tree of Fenwick trees",
 "problem": ["Support <code>update(row, col, val)</code> and <code>sumRegion(row1, col1, row2, col2)</code> on a matrix.",
             "A 2-D Fenwick tree nests the 1-D walk: the outer loop walks rows by lowest bit, the inner loop walks columns. A rectangle sum then comes from four prefix sums by inclusion–exclusion."],
 "bullets": ["1 ≤ m, n ≤ 200; at most 5000 calls; −1000 ≤ values ≤ 1000."],
 "example": "matrix = [[3,0,1,4,2], [5,6,3,2,1], [1,2,0,1,5], [4,1,0,1,7], [1,0,3,0,5]]\nsumRegion(2, 1, 4, 3) → 8\nupdate(3, 2, 2)\nsumRegion(2, 1, 4, 3) → 10",
 "example_note": "The region is rows 2–4, columns 1–3.",
 "approaches": [
  {"title": "Prefix sums per row", "time": "update O(n), query O(m)", "space": "O(m · n)",
   "intuition": "each row keeps its own prefix sums. An update fixes one row's prefixes; a query adds one difference per row.",
   "steps": ["pre[r][c + 1] = sum of row r up to c.", "update: add the change to pre[row][col + 1…].", "query: Σ over rows of pre[r][c2 + 1] − pre[r][c1]."],
   "note": "200 steps per call: perfectly fine at these limits.",
   "code": """class NumMatrix {
    private var a: [[Int]]
    private var pre: [[Int]]        // pre[r][c + 1] = row r up to c

    init(_ matrix: [[Int]]) {
        a = matrix
        pre = matrix.map { row in
            row.reduce(into: [0]) { $0.append($0.last! + $1) }
        }
    }

    func update(_ row: Int, _ col: Int, _ val: Int) {
        let d = val - a[row][col]
        a[row][col] = val
        for c in (col + 1)..<pre[row].count { pre[row][c] += d }
    }

    func sumRegion(_ r1: Int, _ c1: Int, _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + pre[$1][c2 + 1] - pre[$1][c1] }
    }
}"""},
  {"title": "2-D Fenwick tree", "time": "O(log m · log n) both", "space": "O(m · n)",
   "intuition": "tree[i][j] covers a block of rows ending at i and columns ending at j. Update and prefix both run the 1-D walk twice, nested.",
   "steps": ["update: d = val − old; for i up the rows, for j up the columns: tree[i][j] += d.", "prefix(r, c) = sum of [0, r) × [0, c).",
             "region = P(r2 + 1, c2 + 1) − P(r1, c2 + 1) − P(r2 + 1, c1) + P(r1, c1)."],
   "note": "Scales to large grids with many updates.",
   "code": """class NumMatrix {
    private var tree: [[Int]], a: [[Int]]
    private let m: Int, n: Int

    init(_ matrix: [[Int]]) {
        m = matrix.count; n = matrix[0].count
        a = [[Int]](repeating: [Int](repeating: 0, count: n), count: m)
        tree = [[Int]](repeating: [Int](repeating: 0, count: n + 1),
                       count: m + 1)
        for r in 0..<m {
            for c in 0..<n { update(r, c, matrix[r][c]) }
        }
    }

    func update(_ row: Int, _ col: Int, _ val: Int) {
        let d = val - a[row][col]
        a[row][col] = val
        var i = row + 1
        while i <= m {
            var j = col + 1
            while j <= n { tree[i][j] += d; j += j & -j }
            i += i & -i
        }
    }

    private func prefix(_ row: Int, _ col: Int) -> Int {
        var s = 0, i = row              // [0, row) x [0, col)
        while i > 0 {
            var j = col
            while j > 0 { s += tree[i][j]; j -= j & -j }
            i -= i & -i
        }
        return s
    }

    func sumRegion(_ r1: Int, _ c1: Int, _ r2: Int, _ c2: Int) -> Int {
        prefix(r2 + 1, c2 + 1) - prefix(r1, c2 + 1)
            - prefix(r2 + 1, c1) + prefix(r1, c1)
    }
}"""},
 ],
 "dry": {"intro": "sumRegion(2, 1, 4, 3) on the example · approach 1", "headers": ["Row", "Columns 1–3", "Sum"],
         "rows": [["2", "2 + 0 + 1", "3"], ["3", "1 + 0 + 1", "2"], ["4", "0 + 3 + 0", "3"], ["total", "—", "8 ✓"]], "hit": 3},
 "side": [["Row prefix sums", "O(n) / O(m)", "O(m·n)", "Small grids"], ["2-D Fenwick", "O(log m·log n)", "O(m·n)", "Default answer"]],
 "trigger": "Rectangle sums on a grid <b>with updates</b> → 2-D Fenwick tree and four-prefix inclusion–exclusion.",
 "edges": "Single cell region · update to the same value · build by calling update for each cell.",
 "related": "#304 Range Sum Query 2D - Immutable · #307 Range Sum Query - Mutable · #2536 Increment Submatrices by One",
 "recall": "Nested lowbit walks; region = P(r2+1, c2+1) − P(r1, c2+1) − P(r2+1, c1) + P(r1, c1).",
}

COUNT_SMALLER = {
 "id": "count-of-smaller-numbers-after-self", "lc": 315, "title": "Count of Smaller Numbers After Self", "diff": "Hard",
 "tags": ["Fenwick tree", "Merge sort", "Coordinate compression"], "tech": "Scan right to left, count smaller values seen",
 "problem": ["Return counts where counts[i] is the number of elements to the right of nums[i] that are smaller than it.",
             "Scan from the right and keep a frequency table of values already seen. counts[i] is the number of seen values below nums[i]: a prefix sum over the value axis. With values compressed to ranks, a Fenwick tree gives that in O(log n)."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."],
 "example": "[5, 2, 6, 1] → [2, 1, 1, 0]\n[−1, −1] → [0, 0]",
 "example_note": "Right of 5: 2 and 1 are smaller.",
 "approaches": [
  {"title": "Check every later element", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each i, count j &gt; i with nums[j] &lt; nums[i].",
   "steps": ["Two loops."],
   "note": "5 · 10⁹ comparisons at the limit.",
   "code": """func countSmaller(_ nums: [Int]) -> [Int] {
    nums.indices.map { i in
        nums[(i + 1)...].filter { $0 < nums[i] }.count
    }
}"""},
  {"title": "Merge sort on indices", "time": "O(n log n)", "space": "O(n)", "tier": "Merge sort",
   "intuition": "while merging two sorted halves, when a left element is placed, the right elements already placed before it are exactly the smaller ones to its right.",
   "steps": ["Sort an index array by value.", "Merge: take left if ≤ right (ties: equal isn't smaller).", "When taking left idx[i], counts += (j − mid)."],
   "note": "Counting inversions per element.",
   "code": """func countSmaller(_ nums: [Int]) -> [Int] {
    var idx = Array(nums.indices), tmp = idx
    var counts = [Int](repeating: 0, count: nums.count)
    func sort(_ lo: Int, _ hi: Int) {   // idx[lo..<hi] by value
        if hi - lo < 2 { return }
        let mid = (lo + hi) / 2
        sort(lo, mid); sort(mid, hi)
        var i = lo, j = mid, k = lo
        while i < mid || j < hi {
            if j == hi || (i < mid && nums[idx[i]] <= nums[idx[j]]) {
                counts[idx[i]] += j - mid   // smaller ones from the right
                tmp[k] = idx[i]; i += 1
            } else {
                tmp[k] = idx[j]; j += 1
            }
            k += 1
        }
        for t in lo..<hi { idx[t] = tmp[t] }
    }
    sort(0, nums.count)
    return counts
}"""},
  {"title": "Fenwick tree over value ranks", "time": "O(n log n)", "space": "O(n)", "tier": "Optimal",
   "intuition": "compress values to ranks 1…u. From the right: query how many seen ranks are below this one, then add this rank.",
   "steps": ["rank[v] = position in sorted unique values (1-based).", "i from right: out[i] = prefix(rank − 1); add(rank, 1)."],
   "note": "The same scan answers \"how many greater\", or counts in any value window.",
   "code": """func countSmaller(_ nums: [Int]) -> [Int] {
    let sorted = Array(Set(nums)).sorted()
    var rank: [Int: Int] = [:]
    for (i, v) in sorted.enumerated() { rank[v] = i + 1 }
    var tree = [Int](repeating: 0, count: sorted.count + 1)
    var out = [Int](repeating: 0, count: nums.count)
    for i in stride(from: nums.count - 1, through: 0, by: -1) {
        var j = rank[nums[i]]! - 1, s = 0   // seen ranks below
        while j > 0 { s += tree[j]; j -= j & -j }
        out[i] = s
        j = rank[nums[i]]!
        while j < tree.count { tree[j] += 1; j += j & -j }
    }
    return out
}"""},
 ],
 "dry": {"intro": "[5, 2, 6, 1] · ranks 1 → 1, 2 → 2, 5 → 3, 6 → 4 · approach 3", "headers": ["i", "Value (rank)", "Seen ranks below", "out[i]"],
         "rows": [["3", "1 (1)", "none", "0"], ["2", "6 (4)", "{1}", "1"], ["1", "2 (2)", "{1}", "1"], ["0", "5 (3)", "{1, 2}", "2 ✓"]], "hit": 3},
 "side": [["All pairs", "O(n²)", "O(1)", "Tiny input"], ["Merge sort", "O(n log n)", "O(n)", "No tree"], ["Fenwick on ranks", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "For each element, <b>how many later (or earlier) elements are smaller</b> → scan and query a Fenwick tree over value ranks (or merge sort).",
 "edges": "Equal values don't count · negative values need compression or an offset · last element → 0.",
 "related": "#493 Reverse Pairs · #327 Count of Range Sum · #2426 Number of Pairs Satisfying Inequality",
 "recall": "Ranks; from the right: out[i] = prefix(rank − 1), then add(rank).",
}

FALLING_SQUARES = {
 "id": "falling-squares", "lc": 699, "title": "Falling Squares", "diff": "Hard",
 "tags": ["Segment tree", "Lazy propagation", "Coordinates"], "tech": "Range max, then range assign",
 "problem": ["Squares <code>[left, side]</code> fall one by one onto a line and land on whatever they hit. After each drop, report the tallest stack so far.",
             "A square covering [left, left + side) lands at the highest point under it, then raises that whole range to that height + side. That is a range-max query followed by a range assignment. Compress the endpoints, and a lazy segment tree does both in O(log n)."],
 "bullets": ["1 ≤ positions.length ≤ 1000; 1 ≤ left ≤ 10⁸; 1 ≤ side ≤ 10⁶."],
 "example": "[[1,2], [2,3], [6,1]] → [2, 5, 5]\n[[100,100], [200,100]] → [100, 100]",
 "example_note": "The second square overlaps the first at [2, 3) and lands on height 2.",
 "approaches": [
  {"title": "Compare with every earlier square", "time": "O(n²)", "space": "O(n)",
   "intuition": "the new square's base is the tallest earlier square whose range overlaps it. Squares that only touch at an edge don't overlap.",
   "steps": ["For each new [l, r): base = max height among earlier squares with a.l &lt; r and l &lt; a.r.", "Store (l, r, base + side); track the running maximum."],
   "note": "10⁶ comparisons: fast enough at n = 1000.",
   "code": """func fallingSquares(_ positions: [[Int]]) -> [Int] {
    var tops: [(l: Int, r: Int, h: Int)] = []
    var best = 0, out: [Int] = []
    for p in positions {
        let l = p[0], r = p[0] + p[1]       // [l, r)
        var base = 0
        for t in tops where t.l < r && l < t.r { base = max(base, t.h) }
        tops.append((l, r, base + p[1]))
        best = max(best, base + p[1])
        out.append(best)
    }
    return out
}"""},
  {"title": "Lazy segment tree on compressed coordinates", "time": "O(n log n)", "space": "O(n)",
   "intuition": "unit i stands for [xs[i], xs[i + 1]). Query the max over the square's units, then assign the new height to all of them; lazy tags hold pending assignments.",
   "steps": ["Compress all left and right ends.", "query(l…r) returns the max height.", "assign(l…r, base + side); report the running maximum."],
   "note": "Assignment is safe: the new height is at least everything under it.",
   "code": """func fallingSquares(_ positions: [[Int]]) -> [Int] {
    let xs = Array(Set(positions.flatMap { [$0[0], $0[0] + $0[1]] }))
        .sorted()
    var at: [Int: Int] = [:]
    for (i, x) in xs.enumerated() { at[x] = i }
    let n = xs.count
    var mx = [Int](repeating: 0, count: 4 * n)
    var lazy = [Int](repeating: 0, count: 4 * n)  // 0 = no pending
    func push(_ node: Int) {
        guard lazy[node] > 0 else { return }
        for c in [2 * node, 2 * node + 1] {
            mx[c] = lazy[node]; lazy[c] = lazy[node]
        }
        lazy[node] = 0
    }
    func query(_ node: Int, _ lo: Int, _ hi: Int,
               _ l: Int, _ r: Int) -> Int {
        if r < lo || hi < l { return 0 }
        if l <= lo && hi <= r { return mx[node] }
        push(node)
        let mid = (lo + hi) / 2
        return max(query(2 * node, lo, mid, l, r),
                   query(2 * node + 1, mid + 1, hi, l, r))
    }
    func assign(_ node: Int, _ lo: Int, _ hi: Int,
                _ l: Int, _ r: Int, _ h: Int) {
        if r < lo || hi < l { return }
        if l <= lo && hi <= r { mx[node] = h; lazy[node] = h; return }
        push(node)
        let mid = (lo + hi) / 2
        assign(2 * node, lo, mid, l, r, h)
        assign(2 * node + 1, mid + 1, hi, l, r, h)
        mx[node] = max(mx[2 * node], mx[2 * node + 1])
    }
    var best = 0, out: [Int] = []
    for p in positions {
        let l = at[p[0]]!, r = at[p[0] + p[1]]! - 1   // units l...r
        let h = query(1, 0, n - 1, l, r) + p[1]
        assign(1, 0, n - 1, l, r, h)
        best = max(best, h)
        out.append(best)
    }
    return out
}"""},
 ],
 "dry": {"intro": "[[1,2], [2,3], [6,1]] · approach 1", "headers": ["Square", "Range", "Overlaps", "Lands at → top", "Answer"],
         "rows": [["1", "[1, 3)", "—", "0 → 2", "2"], ["2", "[2, 5)", "[1, 3) h 2", "2 → 5", "5"], ["3", "[6, 7)", "—", "0 → 1", "5 ✓"]], "hit": 2, "mono": True},
 "side": [["Compare all", "O(n²)", "O(n)", "n ≤ a few thousand"], ["Lazy segment tree", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Intervals that <b>raise a whole range</b> to (max under it) + something → range-max query + range-assign, lazy segment tree on compressed ends.",
 "edges": "Touching edges don't stack (half-open ranges) · huge coordinates → compress · report the overall max, not the last square's height.",
 "related": "#218 The Skyline Problem · #715 Range Module · #2407 Longest Increasing Subsequence II",
 "recall": "Compress ends; h = query(l…r) + side; assign(l…r, h); best = max(best, h).",
}

BLOCK_PLACEMENT = {
 "id": "block-placement-queries", "lc": 3161, "title": "Block Placement Queries", "diff": "Hard",
 "tags": ["Segment tree", "Offline", "Linked list"], "tech": "Answer in reverse: removing obstacles only merges gaps",
 "problem": ["On a number line from 0, query <code>[1, x]</code> builds an obstacle at x; query <code>[2, x, sz]</code> asks whether a block of length sz fits somewhere inside [0, x] without crossing an obstacle (touching is fine).",
             "The best spot inside [0, x] is either a full gap between two obstacles that both lie at or before x, or the last stretch from the last obstacle ≤ x up to x. Adding obstacles splits gaps, which needs an ordered set. Reversed, obstacles are only removed, which merges two gaps: a doubly linked list plus a max segment tree is enough."],
 "bullets": ["1 ≤ queries ≤ 1.5 · 10⁵; 1 ≤ x, sz ≤ min(5 · 10⁴, 3 · queries).", "No obstacle is built twice at the same place."],
 "example": "[[1,2], [2,3,3], [2,3,1], [2,2,2]] → [false, true, true]\n[[1,7], [2,7,6], [1,2], [2,7,5], [2,7,6]] → [true, true, false]",
 "example_note": "First: after an obstacle at 2, [0, 3] has gaps of 2 and 1, so a block of 3 doesn't fit.",
 "approaches": [
  {"title": "Sorted obstacle list, scan gaps", "time": "O(q²)", "space": "O(q)",
   "intuition": "keep obstacles sorted (with 0 as a start). For a query, look at every gap up to x and the stretch after the last obstacle ≤ x.",
   "steps": ["Type 1: binary search the slot, insert.", "Type 2: walk obstacles ≤ x, best = max gap; also x − last.", "Fits if best ≥ sz."],
   "note": "Insertion and scanning are linear.",
   "code": """func getResults(_ queries: [[Int]]) -> [Bool] {
    var obs = [0], out: [Bool] = []
    for q in queries {
        if q[0] == 1 {
            var lo = 0, hi = obs.count      // keep obs sorted
            while lo < hi {
                let m = (lo + hi) / 2
                if obs[m] < q[1] { lo = m + 1 } else { hi = m }
            }
            obs.insert(q[1], at: lo)
        } else {
            let x = q[1]
            var best = 0, last = 0
            for p in obs.dropFirst() where p <= x {
                best = max(best, p - last); last = p
            }
            out.append(max(best, x - last) >= q[2])
        }
    }
    return out
}"""},
  {"title": "Offline in reverse with two max segment trees", "time": "O((q + X) log X)", "space": "O(X)",
   "intuition": "place every obstacle first. gap[p] = distance from the previous obstacle to p; pos[p] = p for live obstacles. A query is max(gap over [0, x], x − max pos over [0, x]). Undo placements backwards: drop p's gap and give its successor the merged gap.",
   "steps": ["Mark every obstacle; link them in order; fill both trees.", "Walk queries backwards.", "Type 1 (undo): clear p in both trees; next gets gap next − prev; relink.", "Type 2: compare the formula with sz; reverse the answers at the end."],
   "note": "Offline reversal turns \"insert into a sorted set\" into \"delete from a linked list\".",
   "code": """func getResults(_ queries: [[Int]]) -> [Bool] {
    let size = queries.map { $0[1] }.max()! + 1
    var isObs = [Bool](repeating: false, count: size)
    isObs[0] = true
    for q in queries where q[0] == 1 { isObs[q[1]] = true }
    var gap = [Int](repeating: 0, count: 2 * size)  // gap ending at p
    var pos = gap                                   // p if live
    func set(_ t: inout [Int], _ i: Int, _ v: Int) {
        var i = i + size
        t[i] = v
        while i > 1 { i /= 2; t[i] = max(t[2 * i], t[2 * i + 1]) }
    }
    func maxUpTo(_ t: [Int], _ x: Int) -> Int {     // over [0, x]
        var l = size, r = x + 1 + size, s = 0
        while l < r {
            if l & 1 == 1 { s = max(s, t[l]); l += 1 }
            if r & 1 == 1 { r -= 1; s = max(s, t[r]) }
            l /= 2; r /= 2
        }
        return s
    }
    var prev = [Int](repeating: -1, count: size), next = prev
    var last = 0
    for p in 1..<size where isObs[p] {
        prev[p] = last; next[last] = p
        set(&gap, p, p - last); set(&pos, p, p)
        last = p
    }
    var out: [Bool] = []
    for q in queries.reversed() {
        if q[0] == 1 {                      // undo obstacle q[1]
            let p = q[1], a = prev[p], b = next[p]
            set(&gap, p, 0); set(&pos, p, 0)
            if b != -1 { prev[b] = a; set(&gap, b, b - a) }
            next[a] = b
        } else {
            let x = q[1]
            let best = max(maxUpTo(gap, x), x - maxUpTo(pos, x))
            out.append(best >= q[2])
        }
    }
    return out.reversed()
}"""},
 ],
 "dry": {"intro": "second example, read backwards · approach 2", "headers": ["Query", "Live obstacles", "Gaps (max ≤ 7)", "Last ≤ 7", "Answer"],
         "rows": [["[2,7,6]", "0, 2, 7", "2, 5 → 5", "7 → 0", "5 ≥ 6? false"], ["[2,7,5]", "0, 2, 7", "5", "0", "true"],
                  ["undo [1,2]", "0, 7", "7", "—", "—"], ["[2,7,6]", "0, 7", "7", "0", "true"], ["reversed", "—", "—", "—", "[true, true, false] ✓"]], "hit": 4, "mono": True},
 "side": [["Sorted list", "O(q²)", "O(q)", "Small q"], ["Offline reverse", "O((q+X) log X)", "O(X)", "Default answer"]],
 "trigger": "Insertions that <b>split</b> ranges plus max-gap queries, all known upfront → process backwards so splits become merges.",
 "edges": "0 acts as an obstacle at the start · the gap after the last obstacle stops at x, not at the next obstacle · touching an obstacle is allowed.",
 "related": "#352 Data Stream as Disjoint Intervals · #2276 Count Integers in Intervals · #2382 Maximum Segment Sum After Removals",
 "recall": "Reverse; gap tree + pos tree; answer max(gap[0…x], x − pos[0…x]) ≥ sz; undo = merge with neighbours.",
}

BALANCED_SUBARRAY = {
 "id": "longest-balanced-subarray-ii", "lc": 3721, "title": "Longest Balanced Subarray II", "diff": "Hard",
 "tags": ["Segment tree", "Lazy propagation", "Sweep"], "tech": "Range add on first occurrences, find the leftmost zero",
 "problem": ["A subarray is balanced if its number of distinct even values equals its number of distinct odd values. Return the length of the longest balanced subarray.",
             "Sweep the right end r. For each left end l keep D(l) = distinct odds − distinct evens in [l, r]. When nums[r] = v last appeared at p, v is new exactly for lefts p + 1…r, so add +1 (odd) or −1 (even) to that range. The answer for r is the leftmost l with D(l) = 0."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵."],
 "example": "[2, 5, 4, 3] → 4\n[3, 2, 2, 5, 4] → 5\n[1, 2, 3, 2] → 3",
 "example_note": "Third: [2, 3, 2] has one even (2) and one odd (3).",
 "approaches": [
  {"title": "Every subarray with running sets", "time": "O(n²)", "space": "O(n)",
   "intuition": "fix l, extend r, and keep counts of new distinct odd and even values.",
   "steps": ["For each l: an empty set, odd = even = 0.", "Each new value bumps its parity's count.", "odd == even → candidate length."],
   "note": "10¹⁰ steps at the limit; fine for the n ≤ 1500 version.",
   "code": """func longestBalanced(_ nums: [Int]) -> Int {
    var best = 0
    for l in nums.indices {
        var seen = Set<Int>(), odd = 0, even = 0
        for r in l..<nums.count {
            if seen.insert(nums[r]).inserted {
                if nums[r] % 2 == 0 { even += 1 } else { odd += 1 }
            }
            if odd == even { best = max(best, r - l + 1) }
        }
    }
    return best
}"""},
  {"title": "Lazy segment tree over left ends", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the tree holds D(l) for every l with range add, min and max. Neighbouring D values differ by at most 1, so a segment whose min ≤ 0 ≤ max must contain a zero; descend to the leftmost one at or before r.",
   "steps": ["last[v] = previous index of v (−1 if none).", "Add ±1 on [last[v] + 1, r]; update last[v].", "firstZero(r): skip segments with min &gt; 0 or max &lt; 0; take the left child first.", "Candidate r − l + 1."],
   "note": "The \"steps of at most 1\" property is what lets min and max find a zero.",
   "why": "<b>Why do neighbours differ by at most 1?</b> Moving l one step right removes one element; at most one distinct value disappears, changing D by 1 or not at all.",
   "code": """func longestBalanced(_ nums: [Int]) -> Int {
    let n = nums.count
    var mn = [Int](repeating: 0, count: 4 * n), mx = mn, add = mn
    func apply(_ node: Int, _ v: Int) {
        mn[node] += v; mx[node] += v; add[node] += v
    }
    func push(_ node: Int) {
        guard add[node] != 0 else { return }
        apply(2 * node, add[node]); apply(2 * node + 1, add[node])
        add[node] = 0
    }
    func update(_ node: Int, _ lo: Int, _ hi: Int,
                _ l: Int, _ r: Int, _ v: Int) {
        if r < lo || hi < l { return }
        if l <= lo && hi <= r { apply(node, v); return }
        push(node)
        let mid = (lo + hi) / 2
        update(2 * node, lo, mid, l, r, v)
        update(2 * node + 1, mid + 1, hi, l, r, v)
        mn[node] = min(mn[2 * node], mn[2 * node + 1])
        mx[node] = max(mx[2 * node], mx[2 * node + 1])
    }
    func firstZero(_ node: Int, _ lo: Int, _ hi: Int, _ r: Int) -> Int {
        if lo > r || mn[node] > 0 || mx[node] < 0 { return -1 }
        if lo == hi { return lo }
        push(node)
        let mid = (lo + hi) / 2
        let left = firstZero(2 * node, lo, mid, r)
        return left != -1 ? left : firstZero(2 * node + 1, mid + 1, hi, r)
    }
    var last: [Int: Int] = [:], best = 0
    for (r, v) in nums.enumerated() {
        let p = last[v] ?? -1               // v is new for p+1...r
        update(1, 0, n - 1, p + 1, r, v % 2 == 1 ? 1 : -1)
        last[v] = r
        let l = firstZero(1, 0, n - 1, r)
        if l != -1 { best = max(best, r - l + 1) }
    }
    return best
}"""},
 ],
 "dry": {"intro": "[1, 2, 3, 2] · D(l) for l = 0…r · approach 2", "headers": ["r", "v", "Range add", "D(0…r)", "Leftmost 0 → length"],
         "rows": [["0", "1 (odd)", "+1 on [0, 0]", "1", "—"], ["1", "2 (even)", "−1 on [0, 1]", "0, −1", "0 → 2"], ["2", "3 (odd)", "+1 on [0, 2]", "1, 0, 1", "1 → 2"], ["3", "2 (even, last 1)", "−1 on [2, 3]", "1, 0, 0, −1", "1 → 3 ✓"]], "hit": 3, "mono": True},
 "side": [["All subarrays", "O(n²)", "O(n)", "n ≤ a few thousand"], ["Segment tree sweep", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Longest subarray where a <b>count of distinct values</b> balances → sweep r, range-update the lefts where the value is new, find the leftmost zero.",
 "edges": "Repeats of a value only matter at their first occurrence after l · one element → never balanced · the answer can be the whole array.",
 "related": "#525 Contiguous Array · #2262 Total Appeal of A String · #907 Sum of Subarray Minimums",
 "recall": "Add ±1 on [last[v] + 1, r]; leftmost l ≤ r with D(l) = 0 via min/max descent; length r − l + 1.",
}

PAIRS_INEQUALITY = {
 "id": "number-of-pairs-satisfying-inequality", "lc": 2426, "title": "Number of Pairs Satisfying Inequality", "diff": "Hard",
 "tags": ["Fenwick tree", "Algebra"], "tech": "Rewrite to d[i] ≤ d[j] + diff",
 "problem": ["Count pairs i &lt; j with <code>nums1[i] − nums1[j] ≤ nums2[i] − nums2[j] + diff</code>.",
             "Move the i terms to one side: with d = nums1 − nums2, the condition is d[i] ≤ d[j] + diff. So for each j, count earlier d values at most d[j] + diff: a prefix count over the value axis, kept in a Fenwick tree."],
 "bullets": ["2 ≤ n ≤ 10⁵; −10⁴ ≤ nums1[i], nums2[i], diff ≤ 10⁴."],
 "example": "nums1 = [3, 2, 5], nums2 = [2, 2, 1], diff = 1 → 3\nnums1 = [3, −1], nums2 = [−2, 2], diff = −1 → 0",
 "example_note": "d = [1, 0, 4]; every pair has d[i] ≤ d[j] + 1.",
 "approaches": [
  {"title": "Check every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "test the inequality for all i &lt; j.",
   "steps": ["Two loops; count the pairs that hold."],
   "note": "5 · 10⁹ pairs at the limit.",
   "code": """func numberOfPairs(_ nums1: [Int], _ nums2: [Int],
                   _ diff: Int) -> Int {
    var pairs = 0
    for i in nums1.indices {
        for j in (i + 1)..<nums1.count
        where nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff {
            pairs += 1
        }
    }
    return pairs
}"""},
  {"title": "Fenwick tree over shifted values", "time": "O(n log V)", "space": "O(V)",
   "intuition": "d is in [−2 · 10⁴, 2 · 10⁴] and d + diff in [−3 · 10⁴, 3 · 10⁴]. Shift by a constant so every index is positive, then for each j: count ≤ d[j] + diff, then add d[j].",
   "steps": ["offset = 40 001 keeps indices ≥ 1.", "For j: pairs += prefix(d + diff + offset).", "add(d + offset, 1)."],
   "note": "Small fixed value range: no compression needed.",
   "code": """func numberOfPairs(_ nums1: [Int], _ nums2: [Int],
                   _ diff: Int) -> Int {
    let offset = 40_001, size = 80_003
    var tree = [Int](repeating: 0, count: size + 1)
    var pairs = 0
    for j in nums1.indices {
        let d = nums1[j] - nums2[j]
        var k = d + diff + offset, s = 0    // earlier d[i] <= d + diff
        while k > 0 { s += tree[k]; k -= k & -k }
        pairs += s
        k = d + offset
        while k <= size { tree[k] += 1; k += k & -k }
    }
    return pairs
}"""},
 ],
 "dry": {"intro": "d = [1, 0, 4], diff = 1 · approach 2", "headers": ["j", "d[j]", "Earlier d ≤ d[j] + 1", "pairs"],
         "rows": [["0", "1", "none", "0"], ["1", "0", "{1} ≤ 1 → 1", "1"], ["2", "4", "{1, 0} ≤ 5 → 2", "3 ✓"]], "hit": 2},
 "side": [["All pairs", "O(n²)", "O(1)", "Tiny input"], ["Fenwick", "O(n log V)", "O(V)", "Default answer"]],
 "trigger": "An inequality on pairs that <b>separates into f(i) ≤ g(j)</b> → rewrite, then count earlier values with a Fenwick tree.",
 "edges": "Negative values → shift by an offset · diff can be negative · count i &lt; j only (query before adding).",
 "related": "#315 Count of Smaller Numbers After Self · #493 Reverse Pairs · #327 Count of Range Sum",
 "recall": "d = nums1 − nums2; for j: pairs += count(d[i] ≤ d[j] + diff); add d[j].",
}

TOPIC = {
 "num": "33", "name": "Advanced Data Structures", "slug": "advancedds",
 "lead": "Fenwick trees and segment trees answer range queries while the data changes. A <b>Fenwick tree</b> does point updates and prefix sums in a few lines. A <b>segment tree</b> handles any associative combine (sum, max, min), and with lazy tags it also takes range updates. Both often run over compressed coordinates or are filled offline in a clever order.",
 "subtopics": [
  {"name": "Fenwick and Segment Trees", "spot": "range sums, maxima or counts with updates in between; counting earlier elements smaller than this one; range assignments over coordinates.",
   "move": "pick the tree by the operations needed: Fenwick for point update + prefix sum, segment tree (lazy if updates cover ranges) for everything else.",
   "template": "func add(_ i: Int, _ d: Int) {   // 1-based\n    var i = i\n    while i < tree.count { tree[i] += d; i += i & -i }\n}\nfunc prefix(_ i: Int) -> Int {\n    var i = i, s = 0\n    while i > 0 { s += tree[i]; i -= i & -i }\n    return s\n}",
   "ids": ["range-sum-query-mutable", "range-sum-query-2d-mutable", "count-of-smaller-numbers-after-self", "falling-squares",
           "block-placement-queries", "longest-balanced-subarray-ii", "number-of-pairs-satisfying-inequality"]},
 ],
}

_ALL = [RANGE_SUM_MUTABLE, RANGE_SUM_2D, COUNT_SMALLER, FALLING_SQUARES, BLOCK_PLACEMENT, BALANCED_SUBARRAY, PAIRS_INEQUALITY]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
