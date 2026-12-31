# Topic 15 · Backtracking (AlgoMaster AM-600). Tested in /home/claude/tests/bt_ports.py.

POW = {
 "id": "pow-x-n", "lc": 50, "title": "Pow(x, n)", "diff": "Medium",
 "tags": ["Recursion", "Fast power"], "tech": "xⁿ = (xⁿᐟ²)², halve n each step",
 "problem": ["Compute xⁿ for a Double x and an integer n (possibly negative).",
             "Multiplying x by itself n times is too slow for n ≈ 2³¹. Squaring halves the exponent: x⁸ = ((x²)²)², just 3 multiplications."],
 "bullets": ["−100 &lt; x &lt; 100; −2³¹ ≤ n ≤ 2³¹ − 1.", "Negative n → 1 / x⁻ⁿ."],
 "example": "x = 2.0, n = 10  → 1024.0\nx = 2.1, n = 3   → 9.261\nx = 2.0, n = -2  → 0.25",
 "example_note": "2⁻² = 1 / 2² = 0.25.",
 "approaches": [
  {"title": "Multiply |n| times", "time": "O(|n|)", "space": "O(1)",
   "intuition": "the definition: x · x · … · x.",
   "steps": ["Multiply |n| times; invert if n &lt; 0."],
   "note": "2 · 10⁹ multiplications: times out.",
   "code": """func myPow(_ x: Double, _ n: Int) -> Double {
    var result = 1.0
    for _ in 0..<abs(n) { result *= x }
    return n < 0 ? 1 / result : result
}"""},
  {"title": "Recursive halving", "time": "O(log n)", "space": "O(log n) stack",
   "intuition": "xⁿ = (xⁿᐟ²)² when n is even, and (xⁿᐟ²)² · x when odd. Compute the half once and square it.",
   "steps": ["n &lt; 0 → 1 / myPow(x, −n).", "n == 0 → 1.", "half = myPow(x, n / 2); combine."],
   "note": "Calling myPow(x, n / 2) twice instead of once would make it O(n) again.",
   "code": """func myPow(_ x: Double, _ n: Int) -> Double {
    if n < 0 { return 1 / myPow(x, -n) }
    if n == 0 { return 1 }
    let half = myPow(x, n / 2)  // computed once
    return n % 2 == 0 ? half * half : half * half * x
}"""},
  {"title": "Iterative binary exponentiation", "time": "O(log n)", "space": "O(1)",
   "intuition": "write n in binary. Square the base each step; multiply it into the result whenever the current bit of n is 1.",
   "steps": ["base = n &lt; 0 ? 1 / x : x; e = |n|.", "e odd → result *= base.", "base *= base; e &gt;&gt;= 1."],
   "note": "Swift's Int is 64-bit, so −Int32.min doesn't overflow.",
   "code": """func myPow(_ x: Double, _ n: Int) -> Double {
    var base = n < 0 ? 1 / x : x, e = abs(n), result = 1.0
    while e > 0 {
        if e & 1 == 1 { result *= base }  // this bit is set
        base *= base
        e >>= 1
    }
    return result
}"""},
 ],
 "dry": {"intro": "x = 2, n = 10 (binary 1010) · approach 3",
  "headers": ["e (binary)", "Bit", "result", "base after"],
  "rows": [["1010","0","1","4"],["101","1","4","16"],["10","0","4","256"],["1","1","1024","… → 1024 ✓"]],
  "hit": 3},
 "side": [["Loop", "O(|n|)", "O(1)", "Too slow"],
          ["Recursion", "O(log n)", "O(log n)", "Clear"],
          ["Binary exponentiation", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Huge exponent (or repeated application) → <b>square and halve</b>: O(log n).",
 "edges": "n = 0 · negative n · n = Int32.min · x = 0 with n ≥ 0.",
 "related": "#372 Super Pow · #1922 Count Good Numbers · #509 Fibonacci Number",
 "recall": "while e &gt; 0 { if e odd, result *= base; base *= base; e /= 2 }.",
}

SUBSETS = {
 "id": "subsets", "lc": 78, "title": "Subsets", "diff": "Medium",
 "tags": ["Backtracking", "Bitmask"], "tech": "Every node of the choice tree is an answer",
 "problem": ["Return every subset of a set of distinct integers (the power set), in any order.",
             "Each element is either in or out, so there are 2ⁿ subsets. Backtracking walks that choice tree; collecting at every node yields each subset exactly once."],
 "bullets": ["1 ≤ n ≤ 10; values distinct."],
 "example": "[1, 2, 3]\n→ [] [1] [1,2] [1,2,3] [1,3]\n  [2] [2,3] [3]\n[0] → [] [0]",
 "example_note": "Order doesn't matter, but no duplicates.",
 "approaches": [
  {"title": "Grow the list: copy every subset with x added", "time": "O(n · 2ⁿ)", "space": "O(n · 2ⁿ)",
   "intuition": "start with [[]]. For each value, every existing subset spawns a copy that includes it.",
   "steps": ["result = [[]].", "For x: result += result.map { $0 + [x] }."],
   "note": "No recursion; the output size is the cost anyway.",
   "code": """func subsets(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [[]]
    for x in nums {
        result += result.map { $0 + [x] }  // with x added
    }
    return result
}"""},
  {"title": "Bitmask: bit i says \"take nums[i]\"", "time": "O(n · 2ⁿ)", "space": "O(n · 2ⁿ)",
   "intuition": "the numbers 0…2ⁿ − 1 enumerate every in / out pattern.",
   "steps": ["For each mask, keep nums[i] where bit i is 1."],
   "note": "Handy when n ≤ ~20 and you need to index subsets.",
   "code": """func subsets(_ nums: [Int]) -> [[Int]] {
    (0..<(1 << nums.count)).map { mask in
        nums.indices.filter { mask >> $0 & 1 == 1 }
                    .map { nums[$0] }
    }
}"""},
  {"title": "Backtracking with a start index", "time": "O(n · 2ⁿ)", "space": "O(n) + output",
   "intuition": "the path is the current subset. Record it, then try adding each later element, recurse, and undo.",
   "steps": ["result.append(path).", "For i in start..&lt;n: append, recurse(i + 1), removeLast."],
   "note": "The template for every subset / combination problem.",
   "code": """func subsets(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        result.append(path)  // every node is a subset
        for i in start..<nums.count {
            path.append(nums[i])
            backtrack(i + 1)
            path.removeLast()  // undo the choice
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 3]</code> · approach 3",
  "headers": ["Call", "path recorded", "Tries next"],
  "rows": [["bt(0)","[]","1, 2, 3"],["bt(1)","[1]","2, 3"],["bt(2)","[1, 2]","3"],["bt(3)","[1, 2, 3]","—"],["bt(3)","[1, 3]","—"],["bt(2), bt(3), bt(3)","[2], [2, 3], [3]","→ 8 subsets ✓"]],
  "hit": 5},
 "side": [["Iterative copy", "O(n · 2ⁿ)", "O(n · 2ⁿ)", "Shortest"],
          ["Bitmask", "O(n · 2ⁿ)", "O(n · 2ⁿ)", "Indexable"],
          ["Backtracking", "O(n · 2ⁿ)", "O(n)", "Default template"]],
 "trigger": "\"All subsets\" → backtracking with a <b>start index</b>, recording at every node.",
 "edges": "n = 1 · the empty subset is included.",
 "related": "#90 Subsets II · #77 Combinations · #46 Permutations",
 "recall": "record path; for i in start..&lt;n { append; bt(i + 1); removeLast }.",
}

SUBSETS_II = {
 "id": "subsets-ii", "lc": 90, "title": "Subsets II", "diff": "Medium",
 "tags": ["Backtracking", "Duplicates"], "tech": "Sort, skip equal values at the same depth",
 "problem": ["Like Subsets, but nums may contain duplicates. Return all distinct subsets.",
             "After sorting, equal values sit together. At one level of the tree, choosing the second 2 instead of the first 2 leads to the same subsets, so skip it."],
 "bullets": ["1 ≤ n ≤ 10."],
 "example": "[1, 2, 2]\n→ [] [1] [1,2] [1,2,2] [2] [2,2]\n[0] → [] [0]",
 "example_note": "[1, 2] appears once, although there are two 2s.",
 "approaches": [
  {"title": "All subsets of the sorted array, deduplicated", "time": "O(n · 2ⁿ)", "space": "O(n · 2ⁿ)",
   "intuition": "sorting makes equal subsets identical arrays, so a Set removes repeats.",
   "steps": ["Sort.", "Generate every bitmask subset into a Set&lt;[Int]&gt;."],
   "note": "Still generates all 2ⁿ, duplicates included.",
   "code": """func subsetsWithDup(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()  // equal subsets look equal
    var seen = Set<[Int]>()
    for mask in 0..<(1 << nums.count) {
        seen.insert(nums.indices.filter { mask >> $0 & 1 == 1 }
                                .map { nums[$0] })
    }
    return Array(seen)
}"""},
  {"title": "Backtracking that skips repeated choices", "time": "O(n · 2ⁿ)", "space": "O(n) + output",
   "intuition": "in one loop (one depth), use each distinct value once: skip i when nums[i] == nums[i − 1] and i &gt; start.",
   "steps": ["Sort.", "In the loop: i &gt; start and equal to the previous → continue.", "Otherwise as in Subsets."],
   "note": "i &gt; start (not i &gt; 0) still lets a duplicate be taken deeper in the same path.",
   "code": """func subsetsWithDup(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        result.append(path)
        for i in start..<nums.count {
            if i > start && nums[i] == nums[i - 1] { continue }
            path.append(nums[i])
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 2]</code> · approach 2",
  "headers": ["Call", "Recorded", "Loop"],
  "rows": [["bt(0)","[]","1, 2, skip second 2"],["bt(1)","[1]","2, skip"],["bt(2)","[1, 2]","2 (i == start: allowed)"],["bt(3)","[1, 2, 2]",""],["bt(2) from root","[2], then [2, 2]","→ 6 subsets ✓"]],
  "hit": 4},
 "side": [["Set of sorted subsets", "O(n · 2ⁿ)", "O(n · 2ⁿ)", "Simple"],
          ["Skip at same depth", "O(n · 2ⁿ)", "O(n)", "Default answer"]],
 "trigger": "Duplicates in a subset / combination problem → <b>sort</b> and skip <code>i &gt; start &amp;&amp; a[i] == a[i − 1]</code>.",
 "edges": "All equal · no duplicates (same as #78).",
 "related": "#78 Subsets · #40 Combination Sum II · #47 Permutations II",
 "recall": "Sort; in the loop, continue if i &gt; start and nums[i] == nums[i − 1].",
}

COMBINATIONS = {
 "id": "combinations", "lc": 77, "title": "Combinations", "diff": "Medium",
 "tags": ["Backtracking", "Pruning"], "tech": "Stop when too few numbers are left",
 "problem": ["Return every combination of k numbers chosen from 1…n.",
             "Subsets, but only the ones of size k. Pruning helps: if fewer numbers remain than you still need, that branch can't finish."],
 "bullets": ["1 ≤ k ≤ n ≤ 20."],
 "example": "n = 4, k = 2\n→ [1,2] [1,3] [1,4]\n  [2,3] [2,4] [3,4]\nn = 1, k = 1 → [1]",
 "example_note": "C(4, 2) = 6.",
 "approaches": [
  {"title": "Bitmasks with k set bits", "time": "O(n · 2ⁿ)", "space": "O(output)",
   "intuition": "enumerate all subsets and keep those of size k.",
   "steps": ["mask.nonzeroBitCount == k → convert to numbers."],
   "note": "Visits all 2ⁿ masks even when C(n, k) is small.",
   "code": """func combine(_ n: Int, _ k: Int) -> [[Int]] {
    (0..<(1 << n)).filter { $0.nonzeroBitCount == k }.map { mask in
        (1...n).filter { mask >> ($0 - 1) & 1 == 1 }
    }
}"""},
  {"title": "Backtracking with pruning", "time": "O(k · C(n, k))", "space": "O(k)",
   "intuition": "choose numbers in increasing order. With need numbers still to pick, the next one can be at most n − need + 1.",
   "steps": ["path.count == k → record.", "For i in start…n − need + 1: append, recurse(i + 1), undo."],
   "note": "The bound cuts every dead branch.",
   "code": """func combine(_ n: Int, _ k: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int) {
        if path.count == k { result.append(path); return }
        let need = k - path.count
        guard start <= n - need + 1 else { return }  // too few
        for i in start...(n - need + 1) {
            path.append(i)
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(1)
    return result
}"""},
 ],
 "dry": {"intro": "n = 4, k = 2 · approach 2",
  "headers": ["path", "need", "Next choices"],
  "rows": [["[]","2","1…3 (4 can't be first)"],["[1]","1","2…4 → [1,2] [1,3] [1,4]"],["[2]","1","3…4 → [2,3] [2,4]"],["[3]","1","4 → [3,4] ✓"]],
  "hit": 3},
 "side": [["Bitmask filter", "O(n · 2ⁿ)", "O(output)", "Small n"],
          ["Pruned backtracking", "O(k · C(n, k))", "O(k)", "Default answer"]],
 "trigger": "\"Choose k of n\" → backtracking in increasing order, bounded by <b>n − need + 1</b>.",
 "edges": "k = n (one answer) · k = 1 · n = 1.",
 "related": "#78 Subsets · #216 Combination Sum III · #39 Combination Sum",
 "recall": "if path.count == k record; for i in start…n − need + 1 { append; bt(i + 1); undo }.",
}

COMB_SUM = {
 "id": "combination-sum", "lc": 39, "title": "Combination Sum", "diff": "Medium",
 "tags": ["Backtracking", "Reuse allowed"], "tech": "Recurse with i (not i + 1) to allow reuse",
 "problem": ["Distinct candidates; return every combination that sums to target. A number may be used any number of times; combinations are unordered.",
             "To avoid [2, 3] and [3, 2] both appearing, choose in index order. To allow reuse, the next choice may start at the same index."],
 "bullets": ["1 ≤ candidates ≤ 30; 2 ≤ value ≤ 40; 1 ≤ target ≤ 40."],
 "example": "[2, 3, 6, 7], target 7\n→ [2, 2, 3] [7]\n[2, 3, 5], target 8\n→ [2,2,2,2] [2,3,3] [3,5]",
 "example_note": "Every value is positive, so a sum over target can stop.",
 "approaches": [
  {"title": "Take it (again) or move on", "time": "O(2^(t / min))", "space": "O(t / min)",
   "intuition": "at index i: either use candidates[i] once more and stay at i, or never use it again and go to i + 1.",
   "steps": ["remain == 0 → record.", "Out of candidates or remain &lt; 0 → stop.", "Take: stay at i. Skip: i + 1."],
   "note": "A binary choice tree; no sorting needed.",
   "code": """func combinationSum(_ candidates: [Int],
                    _ target: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func dfs(_ i: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        if i == candidates.count || remain < 0 { return }
        path.append(candidates[i])
        dfs(i, remain - candidates[i])  // take it (again)
        path.removeLast()
        dfs(i + 1, remain)  // never use it again
    }
    dfs(0, target)
    return result
}"""},
  {"title": "Sorted loop from start, break when too big", "time": "O(2^(t / min))", "space": "O(t / min)",
   "intuition": "sort; loop over candidates from start. Once a candidate exceeds what's left, all later ones do too, so break.",
   "steps": ["Sort.", "For i in start..&lt;n: c[i] &gt; remain → break.", "Append; recurse(i, remain − c[i]); undo."],
   "note": "The early break prunes far more than the remain &lt; 0 check.",
   "code": """func combinationSum(_ candidates: [Int],
                    _ target: Int) -> [[Int]] {
    let c = candidates.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        for i in start..<c.count {
            if c[i] > remain { break }  // sorted: rest bigger
            path.append(c[i])
            backtrack(i, remain - c[i])  // i: reuse allowed
            path.removeLast()
        }
    }
    backtrack(0, target)
    return result
}"""},
 ],
 "dry": {"intro": "<code>[2, 3, 6, 7]</code>, target 7 · approach 2",
  "headers": ["path", "remain", "Action"],
  "rows": [["[2, 2]","3","try 2: remain 1 → nothing fits"],["[2, 2, 3]","0","record"],["[2, 3]","2","3 &gt; 2 → break"],["[3]","4","3 → [3, 3] remain 1; 6 &gt; 4 break"],["[7]","0","record → 2 results ✓"]],
  "hit": 4},
 "side": [["Take / skip", "Exponential", "O(t / min)", "No sort"],
          ["Sorted + break", "Exponential", "O(t / min)", "Default answer"]],
 "trigger": "Combinations with <b>unlimited reuse</b> → recurse with the same index; sort and break on overshoot.",
 "edges": "No combination (empty) · target smaller than every candidate · one candidate.",
 "related": "#40 Combination Sum II · #216 Combination Sum III · #322 Coin Change · #518 Coin Change II",
 "recall": "Sorted; for i in start..&lt;n { if c[i] &gt; remain break; append; bt(i, remain − c[i]); undo }.",
}

COMB_SUM_II = {
 "id": "combination-sum-ii", "lc": 40, "title": "Combination Sum II", "diff": "Medium",
 "tags": ["Backtracking", "Duplicates"], "tech": "i + 1 (use once) + skip equal at same depth",
 "problem": ["Candidates may repeat; each one may be used at most once. Return all distinct combinations summing to target.",
             "Two changes from #39: recurse with i + 1 (no reuse), and skip a value equal to the previous one at the same depth, as in Subsets II."],
 "bullets": ["1 ≤ candidates ≤ 100; 1 ≤ value ≤ 50; 1 ≤ target ≤ 30."],
 "example": "[10,1,2,7,6,1,5], target 8\n→ [1,1,6] [1,2,5] [1,7] [2,6]\n[2,5,2,1,2], target 5\n→ [1,2,2] [5]",
 "example_note": "[1, 7] appears once although there are two 1s.",
 "approaches": [
  {"title": "Include / exclude, dedupe with a Set", "time": "O(2ⁿ · n)", "space": "O(2ⁿ · n)",
   "intuition": "try every subset whose sum reaches target; sorting each hit lets a Set remove duplicates.",
   "steps": ["Take or skip each index.", "remain == 0 → insert the sorted path."],
   "note": "Explores the duplicate branches it later throws away.",
   "code": """func combinationSum2(_ candidates: [Int],
                     _ target: Int) -> [[Int]] {
    var found = Set<[Int]>(), path: [Int] = []
    func dfs(_ i: Int, _ remain: Int) {
        if remain == 0 { found.insert(path.sorted()); return }
        if i == candidates.count || remain < 0 { return }
        path.append(candidates[i])
        dfs(i + 1, remain - candidates[i])
        path.removeLast()
        dfs(i + 1, remain)
    }
    dfs(0, target)
    return Array(found)
}"""},
  {"title": "Sorted, skip equal values at the same depth", "time": "O(2ⁿ)", "space": "O(n)",
   "intuition": "sorted candidates; in each loop use each distinct value once (i &gt; start and equal → continue); break once too big.",
   "steps": ["Sort.", "c[i] &gt; remain → break.", "i &gt; start and c[i] == c[i − 1] → continue.", "Recurse with i + 1."],
   "note": "No duplicate is ever generated, so no Set is needed.",
   "code": """func combinationSum2(_ candidates: [Int],
                     _ target: Int) -> [[Int]] {
    let c = candidates.sorted()
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if remain == 0 { result.append(path); return }
        for i in start..<c.count {
            if c[i] > remain { break }
            if i > start && c[i] == c[i - 1] { continue }
            path.append(c[i])
            backtrack(i + 1, remain - c[i])  // each used once
            path.removeLast()
        }
    }
    backtrack(0, target)
    return result
}"""},
 ],
 "dry": {"intro": "sorted <code>[1,1,2,5,6,7,10]</code>, target 8 · approach 2",
  "headers": ["path", "remain", "Found / skipped"],
  "rows": [["[1, 1]","6","6 → [1,1,6]"],["[1, 2]","5","5 → [1,2,5]"],["[1]","7","7 → [1,7]"],["root","8","second 1 skipped; [2, 6] found → 4 ✓"]],
  "hit": 3},
 "side": [["Set dedupe", "O(2ⁿ · n)", "O(2ⁿ · n)", "Brute force"],
          ["Skip duplicates", "O(2ⁿ)", "O(n)", "Default answer"]],
 "trigger": "Use-once combinations with repeated values → <b>sort</b>, <b>i + 1</b>, and skip equal values at the same depth.",
 "edges": "All candidates equal · no answer · target hit exactly by one value.",
 "related": "#39 Combination Sum · #90 Subsets II · #216 Combination Sum III",
 "recall": "Sorted; break if too big; continue if i &gt; start and c[i] == c[i − 1]; recurse i + 1.",
}

COMB_SUM_III = {
 "id": "combination-sum-iii", "lc": 216, "title": "Combination Sum III", "diff": "Medium",
 "tags": ["Backtracking", "Bitmask"], "tech": "k digits from 1…9, each once",
 "problem": ["Find all combinations of k distinct digits from 1…9 that sum to n.",
             "Only 2⁹ = 512 digit sets exist, so even trying them all is cheap. Backtracking with pruning is the general method."],
 "bullets": ["2 ≤ k ≤ 9; 1 ≤ n ≤ 60."],
 "example": "k = 3, n = 7 → [1, 2, 4]\nk = 3, n = 9\n→ [1,2,6] [1,3,5] [2,3,4]\nk = 4, n = 1 → []",
 "example_note": "The smallest sum of 4 distinct digits is 10.",
 "approaches": [
  {"title": "All 512 digit sets", "time": "O(2⁹ · 9)", "space": "O(output)",
   "intuition": "each 9-bit mask is a set of digits; keep those with k bits and sum n.",
   "steps": ["mask.nonzeroBitCount == k.", "Digits of the mask sum to n."],
   "note": "Constant work: 512 masks.",
   "code": """func combinationSum3(_ k: Int, _ n: Int) -> [[Int]] {
    (0..<512).filter { $0.nonzeroBitCount == k }
        .map { mask in (1...9).filter { mask >> ($0 - 1) & 1 == 1 } }
        .filter { $0.reduce(0, +) == n }
}"""},
  {"title": "Backtracking with two cut-offs", "time": "O(C(9, k) · k)", "space": "O(k)",
   "intuition": "pick digits in increasing order; stop when k are picked, and break when a digit exceeds the remaining sum.",
   "steps": ["path.count == k → record if remain == 0.", "For d from start to 9: d &gt; remain → break.", "Recurse(d + 1, remain − d)."],
   "note": "Same skeleton as Combinations plus a sum check.",
   "code": """func combinationSum3(_ k: Int, _ n: Int) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    func backtrack(_ start: Int, _ remain: Int) {
        if path.count == k {
            if remain == 0 { result.append(path) }
            return
        }
        for d in stride(from: start, through: 9, by: 1) {
            if d > remain { break }  // bigger digits won't fit
            path.append(d)
            backtrack(d + 1, remain - d)
            path.removeLast()
        }
    }
    backtrack(1, n)
    return result
}"""},
 ],
 "dry": {"intro": "k = 3, n = 7 · approach 2",
  "headers": ["path", "remain", "Next"],
  "rows": [["[1]","6","2…"],["[1, 2]","4","3 → [1,2,3] remain 1 ✗; 4 → [1,2,4] ✓"],["[1, 3]","3","4 &gt; 3 → break"],["[2]","5","[2, 3] remain 2 → break → [[1, 2, 4]] ✓"]],
  "hit": 1},
 "side": [["All masks", "O(512 · 9)", "O(output)", "Tiny search space"],
          ["Pruned backtracking", "O(C(9, k) · k)", "O(k)", "Default answer"]],
 "trigger": "k distinct items from a small fixed set with a sum → backtracking (or <b>enumerate all masks</b> when the set is tiny).",
 "edges": "n too small or too large (empty) · k = 9 (n must be 45).",
 "related": "#77 Combinations · #39 Combination Sum · #40 Combination Sum II",
 "recall": "Digits in increasing order; break when d &gt; remain; record at k digits with remain 0.",
}

PERMUTATIONS = {
 "id": "permutations", "lc": 46, "title": "Permutations", "diff": "Medium",
 "tags": ["Backtracking", "Used array", "Swap"], "tech": "Any unused element can go next",
 "problem": ["Return every ordering of a list of distinct integers.",
             "Unlike subsets, order matters: at each position any element not yet used can be placed. n! leaves."],
 "bullets": ["1 ≤ n ≤ 6; values distinct."],
 "example": "[1, 2, 3]\n→ [1,2,3] [1,3,2] [2,1,3]\n  [2,3,1] [3,1,2] [3,2,1]\n[0, 1] → [0,1] [1,0]",
 "example_note": "3! = 6.",
 "approaches": [
  {"title": "Insert each value into every gap", "time": "O(n · n!)", "space": "O(n · n!)",
   "intuition": "permutations of the first k values come from inserting value k into every position of each permutation of the first k − 1.",
   "steps": ["result = [[]].", "For x: each p becomes p with x at 0…p.count."],
   "note": "Iterative; builds every intermediate level.",
   "code": """func permute(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [[]]
    for x in nums {
        result = result.flatMap { p in
            (0...p.count).map { i -> [Int] in
                var q = p; q.insert(x, at: i); return q
            }
        }
    }
    return result
}"""},
  {"title": "Backtracking with a used array", "time": "O(n · n!)", "space": "O(n)",
   "intuition": "fill positions one at a time; any element not yet used may go next. Mark it, recurse, unmark.",
   "steps": ["path full → record.", "For each unused i: mark, append, recurse, undo both."],
   "note": "The general template; extends to duplicates (#47).",
   "code": """func permute(_ nums: [Int]) -> [[Int]] {
    var result: [[Int]] = [], path: [Int] = []
    var used = [Bool](repeating: false, count: nums.count)
    func backtrack() {
        if path.count == nums.count { result.append(path); return }
        for i in nums.indices where !used[i] {
            used[i] = true; path.append(nums[i])
            backtrack()
            path.removeLast(); used[i] = false
        }
    }
    backtrack()
    return result
}"""},
  {"title": "Swap into place", "time": "O(n · n!)", "space": "O(n) stack",
   "intuition": "positions before first are fixed. Swap each candidate a[i] (i ≥ first) into position first, recurse on first + 1, swap back.",
   "steps": ["first == n → record a copy.", "For i in first..&lt;n: swap(first, i), recurse, swap back."],
   "note": "No used array and no separate path.",
   "code": """func permute(_ nums: [Int]) -> [[Int]] {
    var a = nums, result: [[Int]] = []
    func backtrack(_ first: Int) {
        if first == a.count { result.append(a); return }
        for i in first..<a.count {
            a.swapAt(first, i)  // a[i] takes position first
            backtrack(first + 1)
            a.swapAt(first, i)  // undo
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 3]</code> · approach 3",
  "headers": ["first", "Swap", "a", "Records"],
  "rows": [["0","0↔0","1 2 3","[1,2,3], [1,3,2]"],["0","0↔1","2 1 3","[2,1,3], [2,3,1]"],["0","0↔2","3 2 1","[3,2,1], [3,1,2] → 6 ✓"]],
  "hit": 2},
 "side": [["Insert into gaps", "O(n · n!)", "O(n · n!)", "Iterative"],
          ["Used array", "O(n · n!)", "O(n)", "Default template"],
          ["Swap in place", "O(n · n!)", "O(n)", "No extra arrays"]],
 "trigger": "\"All orderings\" → backtracking over <b>unused</b> elements (or swap into place).",
 "edges": "n = 1 · n = 6 (720 results).",
 "related": "#47 Permutations II · #31 Next Permutation · #60 Permutation Sequence",
 "recall": "for i where !used[i] { mark; append; bt(); undo }.",
}

PERMUTATIONS_II = {
 "id": "permutations-ii", "lc": 47, "title": "Permutations II", "diff": "Medium",
 "tags": ["Backtracking", "Duplicates"], "tech": "Equal values are used in order",
 "problem": ["nums may contain duplicates; return all distinct permutations.",
             "Treat equal values as if they must be used left to right: the second 1 may only be placed after the first 1 is already in the path. That removes every duplicate ordering."],
 "bullets": ["1 ≤ n ≤ 8."],
 "example": "[1, 1, 2]\n→ [1,1,2] [1,2,1] [2,1,1]\n[1, 2, 3] → all 6",
 "example_note": "3! / 2! = 3.",
 "approaches": [
  {"title": "All permutations into a Set", "time": "O(n · n!)", "space": "O(n · n!)",
   "intuition": "generate every ordering as in #46 and let a Set drop repeats.",
   "steps": ["Swap-based permutations.", "Insert each into Set&lt;[Int]&gt;."],
   "note": "With many duplicates, almost everything generated is thrown away.",
   "code": """func permuteUnique(_ nums: [Int]) -> [[Int]] {
    var a = nums, found = Set<[Int]>()
    func backtrack(_ first: Int) {
        if first == a.count { found.insert(a); return }
        for i in first..<a.count {
            a.swapAt(first, i)
            backtrack(first + 1)
            a.swapAt(first, i)
        }
    }
    backtrack(0)
    return Array(found)
}"""},
  {"title": "Sorted + used array + \"previous copy first\" rule", "time": "O(n · n!)", "space": "O(n)",
   "intuition": "after sorting, skip nums[i] if it equals nums[i − 1] and that earlier copy isn't used yet. So copies always enter the path in index order.",
   "steps": ["Sort.", "Skip used[i].", "Skip if i &gt; 0, equal to the previous, and !used[i − 1].", "Otherwise as in #46."],
   "note": "Generates each distinct permutation exactly once.",
   "code": """func permuteUnique(_ nums: [Int]) -> [[Int]] {
    let nums = nums.sorted()
    var result: [[Int]] = [], path: [Int] = []
    var used = [Bool](repeating: false, count: nums.count)
    func backtrack() {
        if path.count == nums.count { result.append(path); return }
        for i in nums.indices where !used[i] {
            if i > 0 && nums[i] == nums[i - 1] && !used[i - 1] {
                continue  // the earlier copy must go first
            }
            used[i] = true; path.append(nums[i])
            backtrack()
            path.removeLast(); used[i] = false
        }
    }
    backtrack()
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1a, 1b, 2]</code> · approach 2",
  "headers": ["path", "Allowed next", "Skipped"],
  "rows": [["[]","1a, 2","1b (1a unused)"],["[1a]","1b, 2",""],["[1a, 1b] / [1a, 2]","2 / 1b","→ [1,1,2], [1,2,1]"],["[2]","1a then 1b","1b first → [2,1,1] ✓"]],
  "hit": 3},
 "side": [["Set dedupe", "O(n · n!)", "O(n · n!)", "Wasteful"],
          ["Ordered copies", "O(n · n!)", "O(n)", "Default answer"]],
 "trigger": "Permutations with duplicates → sort; skip a copy while <b>its earlier twin is unused</b>.",
 "edges": "All equal (one result) · no duplicates.",
 "related": "#46 Permutations · #90 Subsets II · #40 Combination Sum II",
 "recall": "Sort; skip if used[i], or nums[i] == nums[i − 1] and !used[i − 1].",
}

PHONE = {
 "id": "letter-combinations-phone", "lc": 17, "title": "Letter Combinations of a Phone Number", "diff": "Medium",
 "tags": ["Backtracking", "Cartesian product"], "tech": "One letter per digit, every mix",
 "problem": ["Given digits 2–9, return every string the digits could spell on a phone keypad (2 = abc, …, 9 = wxyz).",
             "One choice per digit: the answer is the Cartesian product of the digits' letter groups."],
 "bullets": ["0 ≤ digits ≤ 4.", "Empty input → []."],
 "example": "\"23\" → ad ae af bd be bf\n       cd ce cf\n\"\"   → []\n\"2\"  → a b c",
 "example_note": "Up to 4⁴ = 256 strings.",
 "approaches": [
  {"title": "Build level by level", "time": "O(n · 4ⁿ)", "space": "O(n · 4ⁿ)",
   "intuition": "start with [\"\"]; for each digit, extend every string with each of its letters.",
   "steps": ["result = [\"\"].", "result = result × letters(digit)."],
   "note": "A breadth-first expansion.",
   "code": """func letterCombinations(_ digits: String) -> [String] {
    guard !digits.isEmpty else { return [] }
    let keys: [Character: String] = [
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"]
    var result = [""]
    for d in digits {
        result = result.flatMap { p in keys[d]!.map { p + String($0) } }
    }
    return result
}"""},
  {"title": "Backtracking over positions", "time": "O(n · 4ⁿ)", "space": "O(n)",
   "intuition": "position i takes each letter of digits[i] in turn, then recurse on i + 1.",
   "steps": ["i == n → record.", "For ch in letters: append, recurse, removeLast."],
   "note": "Only one partial string in memory.",
   "code": """func letterCombinations(_ digits: String) -> [String] {
    guard !digits.isEmpty else { return [] }
    let keys: [Character: String] = [
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"]
    let d = Array(digits)
    var result: [String] = [], path: [Character] = []
    func backtrack(_ i: Int) {
        if i == d.count { result.append(String(path)); return }
        for ch in keys[d[i]]! {
            path.append(ch)
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>\"23\"</code> · approach 2",
  "headers": ["i", "path", "Branches"],
  "rows": [["0","","a, b, c"],["1","a","d, e, f → ad ae af"],["1","b","→ bd be bf"],["1","c","→ cd ce cf ✓"]],
  "hit": 3},
 "side": [["Level by level", "O(n · 4ⁿ)", "O(n · 4ⁿ)", "Iterative"],
          ["Backtracking", "O(n · 4ⁿ)", "O(n)", "Default answer"]],
 "trigger": "One choice from each of several groups → <b>Cartesian product</b> by backtracking.",
 "edges": "Empty string · 7 and 9 have four letters.",
 "related": "#22 Generate Parentheses · #78 Subsets · #401 Binary Watch",
 "recall": "bt(i): if i == n record; for ch in keys[d[i]] { append; bt(i + 1); remove }.",
}

GEN_PARENS = {
 "id": "generate-parentheses", "lc": 22, "title": "Generate Parentheses", "diff": "Medium",
 "tags": ["Backtracking", "Constraint"], "tech": "Open if open &lt; n; close if close &lt; open",
 "problem": ["Return every well-formed string of n pairs of parentheses.",
             "Build left to right with two rules: you may open while fewer than n are open in total, and close only when there's an unmatched open bracket. Those rules never produce an invalid string."],
 "bullets": ["1 ≤ n ≤ 8."],
 "example": "n = 3\n→ ((())) (()()) (())()\n  ()(()) ()()()\nn = 1 → ()",
 "example_note": "The count is the Catalan number C₃ = 5.",
 "approaches": [
  {"title": "Every string of length 2n, keep the valid ones", "time": "O(n · 4ⁿ)", "space": "O(n)",
   "intuition": "there are 2²ⁿ strings of brackets; check each with a balance counter.",
   "steps": ["mask bit i → \"(\" or \")\".", "Keep balanced strings."],
   "note": "Most of the 4ⁿ strings are invalid.",
   "code": """func generateParenthesis(_ n: Int) -> [String] {
    var result: [String] = []
    for mask in 0..<(1 << (2 * n)) {
        var s = "", bal = 0
        for i in 0..<(2 * n) {
            let open = mask >> i & 1 == 1
            s.append(open ? "(" : ")"); bal += open ? 1 : -1
            if bal < 0 { break }  // closed too early
        }
        if bal == 0 && s.count == 2 * n { result.append(s) }
    }
    return result
}"""},
  {"title": "Backtracking with open / close counts", "time": "O(4ⁿ / √n)", "space": "O(n)",
   "intuition": "add \"(\" while open &lt; n; add \")\" while close &lt; open. Every leaf is valid.",
   "steps": ["Length 2n → record.", "open &lt; n → add \"(\".", "close &lt; open → add \")\"."],
   "note": "Generates exactly the Catalan-many answers.",
   "code": """func generateParenthesis(_ n: Int) -> [String] {
    var result: [String] = [], path: [Character] = []
    func backtrack(_ open: Int, _ close: Int) {
        if path.count == 2 * n { result.append(String(path)); return }
        if open < n {
            path.append("("); backtrack(open + 1, close)
            path.removeLast()
        }
        if close < open {  // something to close
            path.append(")"); backtrack(open, close + 1)
            path.removeLast()
        }
    }
    backtrack(0, 0)
    return result
}"""},
 ],
 "dry": {"intro": "n = 2 · approach 2",
  "headers": ["path", "open, close", "Next"],
  "rows": [["(","1, 0","( or )"],["((","2, 0",") only → (())"],["()","1, 1","( only → ()()"],["","","→ 2 strings ✓"]],
  "hit": 3},
 "side": [["All strings", "O(n · 4ⁿ)", "O(n)", "Brute force"],
          ["Counted backtracking", "O(Catalan)", "O(n)", "Default answer"]],
 "trigger": "Generate only valid strings → backtracking with <b>constraints that prune invalid prefixes</b>.",
 "edges": "n = 1 · n = 8 (1430 results).",
 "related": "#20 Valid Parentheses · #301 Remove Invalid Parentheses · #17 Letter Combinations of a Phone Number",
 "recall": "if open &lt; n add \"(\"; if close &lt; open add \")\"; record at length 2n.",
}

PAL_PARTITION = {
 "id": "palindrome-partitioning", "lc": 131, "title": "Palindrome Partitioning", "diff": "Medium",
 "tags": ["Backtracking", "DP table"], "tech": "Cut only after palindromic prefixes",
 "problem": ["Split s into pieces that are all palindromes; return every such split.",
             "At each start, try every end where s[start…end] is a palindrome, then split the rest. A precomputed table answers \"is this a palindrome?\" in O(1)."],
 "bullets": ["1 ≤ n ≤ 16; lowercase letters."],
 "example": "\"aab\" → [a, a, b] [aa, b]\n\"a\"   → [a]",
 "example_note": "\"ab\" isn't a palindrome, so [a, ab] is not a split.",
 "approaches": [
  {"title": "Backtracking, check palindromes on the fly", "time": "O(n · 2ⁿ)", "space": "O(n)",
   "intuition": "for each end, test s[start…end] with two pointers before recursing.",
   "steps": ["For end in start..&lt;n: isPal(start, end) → append, recurse(end + 1), undo."],
   "note": "Re-checks the same substrings in different branches.",
   "code": """func partition(_ s: String) -> [[String]] {
    let c = Array(s)
    func isPal(_ i: Int, _ j: Int) -> Bool {
        var i = i, j = j
        while i < j {
            if c[i] != c[j] { return false }
            i += 1; j -= 1
        }
        return true
    }
    var result: [[String]] = [], path: [String] = []
    func backtrack(_ start: Int) {
        if start == c.count { result.append(path); return }
        for end in start..<c.count where isPal(start, end) {
            path.append(String(c[start...end]))
            backtrack(end + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}"""},
  {"title": "Palindrome table first, then backtrack", "time": "O(n · 2ⁿ)", "space": "O(n²)",
   "intuition": "isPal[i][j] = c[i] == c[j] and (j − i &lt; 2 or isPal[i + 1][j − 1]), filled from the bottom row up. Backtracking then only looks up.",
   "steps": ["Fill isPal for i from n − 1 down.", "Backtrack over ends where isPal[start][end]."],
   "note": "Same worst case (the output is exponential), but no repeated checks.",
   "code": """func partition(_ s: String) -> [[String]] {
    let c = Array(s), n = c.count
    var isPal = [[Bool]](repeating: [Bool](repeating: false,
                         count: n), count: n)
    for i in stride(from: n - 1, through: 0, by: -1) {
        for j in i..<n where c[i] == c[j]
            && (j - i < 2 || isPal[i + 1][j - 1]) {
            isPal[i][j] = true
        }
    }
    var result: [[String]] = [], path: [String] = []
    func backtrack(_ start: Int) {
        if start == n { result.append(path); return }
        for end in start..<n where isPal[start][end] {
            path.append(String(c[start...end]))
            backtrack(end + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>\"aab\"</code> · approach 2",
  "headers": ["start", "Palindromic ends", "path"],
  "rows": [["0","0 (a), 1 (aa)",""],["1 (after a)","1 (a)","[a]"],["2","2 (b)","[a, a] → [a, a, b]"],["2 (after aa)","2 (b)","[aa] → [aa, b] ✓"]],
  "hit": 3},
 "side": [["Check on the fly", "O(n · 2ⁿ)", "O(n)", "Simple"],
          ["Table + backtrack", "O(n · 2ⁿ)", "O(n²)", "Default answer"]],
 "trigger": "\"All ways to cut a string so every piece is X\" → backtracking over <b>end positions</b>, with X precomputed.",
 "edges": "Single character · all equal letters (2ⁿ⁻¹ splits) · no palindromes longer than 1.",
 "related": "#132 Palindrome Partitioning II · #5 Longest Palindromic Substring · #93 Restore IP Addresses",
 "recall": "isPal table bottom-up; bt(start): for end where isPal[start][end] { append; bt(end + 1); undo }.",
}

RESTORE_IP = {
 "id": "restore-ip-addresses", "lc": 93, "title": "Restore IP Addresses", "diff": "Medium",
 "tags": ["Backtracking", "Pruning"], "tech": "4 parts of 1–3 digits, ≤ 255, no leading 0",
 "problem": ["Insert three dots into a digit string to form every valid IPv4 address: four parts, each 0–255, no leading zeros (except \"0\" itself).",
             "Each part is 1 to 3 digits, so there are at most 3⁴ = 81 ways to cut. Pruning by remaining length cuts most of them."],
 "bullets": ["1 ≤ n ≤ 20; digits only."],
 "example": "\"25525511135\"\n→ 255.255.11.135\n  255.255.111.35\n\"0000\" → 0.0.0.0\n\"101023\" → 5 addresses",
 "example_note": "\"01\" is never a valid part.",
 "approaches": [
  {"title": "Three nested loops for the part lengths", "time": "O(3⁴ · n)", "space": "O(1)",
   "intuition": "choose lengths a, b, c for the first three parts; the fourth is what's left. Check all four parts.",
   "steps": ["a, b, c in 1…3; d = n − a − b − c in 1…3.", "All parts valid → add."],
   "note": "Fixed 27 combinations; very direct.",
   "code": """func restoreIpAddresses(_ s: String) -> [String] {
    let c = Array(s), n = c.count
    func ok(_ p: ArraySlice<Character>) -> Bool {
        !(p.count > 1 && p.first == "0") && Int(String(p))! <= 255
    }
    var result: [String] = []
    for a in 1...3 { for b in 1...3 { for l in 1...3 {
        let d = n - a - b - l
        guard (1...3).contains(d) else { continue }
        let cuts = [0, a, a + b, a + b + l, n]
        let parts = (0..<4).map { c[cuts[$0]..<cuts[$0 + 1]] }
        if parts.allSatisfy(ok) {
            result.append(parts.map { String($0) }
                               .joined(separator: "."))
        }
    } } }
    return result
}"""},
  {"title": "Backtracking with length pruning", "time": "O(3⁴)", "space": "O(1)",
   "intuition": "build the parts one by one. With left parts to go, the remaining digits must number between left and 3 · left.",
   "steps": ["4 parts → record if every digit is used.", "Prune if rest &lt; left or rest &gt; 3 · left.", "Try lengths 1…3; an invalid part ends the loop (longer is also invalid)."],
   "note": "Breaking on the first invalid length is safe: leading zeros and &gt; 255 only get worse.",
   "code": """func restoreIpAddresses(_ s: String) -> [String] {
    let c = Array(s)
    var result: [String] = [], parts: [String] = []
    func ok(_ p: ArraySlice<Character>) -> Bool {
        !(p.count > 1 && p.first == "0") && Int(String(p))! <= 255
    }
    func backtrack(_ start: Int) {
        if parts.count == 4 {
            if start == c.count {
                result.append(parts.joined(separator: "."))
            }
            return
        }
        let left = 4 - parts.count, rest = c.count - start
        guard rest >= left && rest <= 3 * left else { return }
        for len in 1...min(3, rest) {
            let p = c[start..<(start + len)]
            guard ok(p) else { break }  // longer won't help
            parts.append(String(p))
            backtrack(start + len)
            parts.removeLast()
        }
    }
    backtrack(0)
    return result
}"""},
 ],
 "dry": {"intro": "<code>\"0000\"</code> · approach 2",
  "headers": ["parts", "rest", "Lengths tried"],
  "rows": [["[]","4","1 (\"0\"); \"00\" invalid → break"],["[0]","3","1"],["[0, 0]","2","1"],["[0, 0, 0]","1","1 → 0.0.0.0 ✓"]],
  "hit": 3},
 "side": [["Three loops", "O(27 · n)", "O(1)", "Fixed shape"],
          ["Pruned backtracking", "O(81)", "O(1)", "Default answer"]],
 "trigger": "Split into a fixed number of bounded pieces → backtracking with <b>remaining-length pruning</b>.",
 "edges": "Length &lt; 4 or &gt; 12 (none) · leading zeros · \"0000\".",
 "related": "#131 Palindrome Partitioning · #468 Validate IP Address · #282 Expression Add Operators",
 "recall": "4 parts; prune rest ∉ [left, 3·left]; lengths 1…3, break on an invalid part.",
}

WORD_SEARCH = {
 "id": "word-search", "lc": 79, "title": "Word Search", "diff": "Medium",
 "tags": ["Backtracking", "Grid DFS"], "tech": "Mark the cell, try 4 directions, unmark",
 "problem": ["Return whether word can be traced in the grid through horizontally or vertically adjacent cells, using each cell at most once.",
             "From every starting cell, DFS letter by letter. A cell is \"in use\" only while it's on the current path, so mark it before going deeper and unmark it when you return."],
 "bullets": ["1 ≤ m, n ≤ 6; 1 ≤ word ≤ 15.", "Follow-up: prune for larger boards."],
 "example": "[[A,B,C,E],\n [S,F,C,S],\n [A,D,E,E]]\n\"ABCCED\" → true\n\"SEE\"    → true\n\"ABCB\"   → false",
 "example_note": "\"ABCB\" would need to reuse the B.",
 "approaches": [
  {"title": "DFS with a visited set", "time": "O(m·n · 3ᴸ)", "space": "O(L)",
   "intuition": "keep the path's cells in a Set; skip cells already in it.",
   "steps": ["dfs(r, c, i): out of bounds, used or wrong letter → false.", "Insert; try 4 neighbours; remove."],
   "note": "Hashing every step costs time compared with marking in place.",
   "code": """func exist(_ board: [[Character]], _ word: String) -> Bool {
    let w = Array(word), m = board.count, n = board[0].count
    var used = Set<Int>()  // r * n + c of the current path
    func dfs(_ r: Int, _ c: Int, _ i: Int) -> Bool {
        if i == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n,
              board[r][c] == w[i], !used.contains(r * n + c)
        else { return false }
        used.insert(r * n + c)
        defer { used.remove(r * n + c) }  // undo on return
        return dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1)
            || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1)
    }
    for r in 0..<m { for c in 0..<n where dfs(r, c, 0) {
        return true
    } }
    return false
}"""},
  {"title": "Mark in place + letter-count pruning", "time": "O(m·n · 3ᴸ)", "space": "O(L)",
   "intuition": "overwrite the cell with \"#\" while it's on the path, then restore it. Before searching, fail fast if the board lacks enough of some letter, and search from the rarer end of the word.",
   "steps": ["Count letters; impossible → false.", "Reverse word if its first letter is more common than its last.", "DFS marking in place."],
   "note": "The pruning is what makes the follow-up practical.",
   "code": """func exist(_ board: [[Character]], _ word: String) -> Bool {
    var b = board, w = Array(word)
    let m = b.count, n = b[0].count
    var have: [Character: Int] = [:]
    for row in b { for ch in row { have[ch, default: 0] += 1 } }
    var need: [Character: Int] = [:]
    for ch in w { need[ch, default: 0] += 1 }
    if need.contains(where: { have[$0.key, default: 0] < $0.value }) {
        return false
    }
    if have[w[0]]! > have[w[w.count - 1]]! { w.reverse() }
    func dfs(_ r: Int, _ c: Int, _ i: Int) -> Bool {
        if i == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n, b[r][c] == w[i]
        else { return false }
        b[r][c] = "#"  // on the path
        let found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1)
                 || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1)
        b[r][c] = w[i]  // restore
        return found
    }
    for r in 0..<m { for c in 0..<n where dfs(r, c, 0) {
        return true
    } }
    return false
}"""},
 ],
 "dry": {"intro": "\"SEE\" on the example grid · approach 2",
  "headers": ["Cell", "Letter", "Action"],
  "rows": [["(1, 3)","S ✓","mark #, try neighbours"],["(2, 3)","E ✓","mark #"],["(2, 2)","E ✓","i == 3 → true ✓"]],
  "hit": 2},
 "side": [["Visited set", "O(mn · 3ᴸ)", "O(L)", "Clear"],
          ["In place + pruning", "O(mn · 3ᴸ)", "O(L)", "Default answer"]],
 "trigger": "Trace a path through a grid without reusing cells → <b>DFS, mark, recurse, unmark</b>.",
 "edges": "1 × 1 board · word longer than m · n · repeated letters.",
 "related": "#212 Word Search II · #980 Unique Paths III · #200 Number of Islands",
 "recall": "dfs: bounds and letter check; mark #; OR of 4 neighbours; restore.",
}

N_QUEENS = {
 "id": "n-queens", "lc": 51, "title": "N-Queens", "diff": "Hard",
 "tags": ["Backtracking", "Constraint sets"], "tech": "One queen per row; columns and diagonals in sets",
 "problem": ["Place n queens on an n × n board so that no two attack each other; return every distinct board.",
             "One queen per row, so recurse over rows and choose a column. Squares on one diagonal share r − c; on one anti-diagonal they share r + c."],
 "bullets": ["1 ≤ n ≤ 9."],
 "example": "n = 4 →\n[\".Q..\", \"...Q\",\n \"Q...\", \"..Q.\"]\n[\"..Q.\", \"Q...\",\n \"...Q\", \".Q..\"]",
 "example_note": "n = 2 and n = 3 have no solutions; n = 8 has 92.",
 "approaches": [
  {"title": "Check earlier rows for each square", "time": "O(n! · n)", "space": "O(n)",
   "intuition": "before placing in (r, c), compare with every queen already placed: same column, or |Δcol| == Δrow.",
   "steps": ["queens[r'] = column for earlier rows.", "safe(r, c) scans them.", "Recurse on r + 1."],
   "note": "An O(n) check at every square.",
   "code": """func solveNQueens(_ n: Int) -> [[String]] {
    var queens: [Int] = [], result: [[String]] = []
    func row(_ c: Int) -> String {
        String(repeating: ".", count: c) + "Q"
            + String(repeating: ".", count: n - c - 1)
    }
    func safe(_ r: Int, _ c: Int) -> Bool {
        queens.enumerated().allSatisfy { pr, pc in
            pc != c && abs(pc - c) != r - pr
        }
    }
    func place(_ r: Int) {
        if r == n { result.append(queens.map(row)); return }
        for c in 0..<n where safe(r, c) {
            queens.append(c); place(r + 1); queens.removeLast()
        }
    }
    place(0)
    return result
}"""},
  {"title": "Sets for columns, diagonals and anti-diagonals", "time": "O(n!)", "space": "O(n)",
   "intuition": "record taken columns, r − c values and r + c values. A square is free when none of its three keys is taken.",
   "steps": ["Free if c, r − c and r + c are all unused.", "Insert the three keys, recurse, remove them."],
   "note": "O(1) safety check; bitmasks make it faster still.",
   "code": """func solveNQueens(_ n: Int) -> [[String]] {
    var cols = Set<Int>(), diag = Set<Int>(), anti = Set<Int>()
    var queens = [Int](repeating: 0, count: n)
    var result: [[String]] = []
    func row(_ c: Int) -> String {
        String(repeating: ".", count: c) + "Q"
            + String(repeating: ".", count: n - c - 1)
    }
    func place(_ r: Int) {
        if r == n { result.append(queens.map(row)); return }
        for c in 0..<n where !cols.contains(c)
            && !diag.contains(r - c) && !anti.contains(r + c) {
            cols.insert(c); diag.insert(r - c); anti.insert(r + c)
            queens[r] = c
            place(r + 1)
            cols.remove(c); diag.remove(r - c); anti.remove(r + c)
        }
    }
    place(0)
    return result
}"""},
 ],
 "dry": {"intro": "n = 4 · approach 2",
  "headers": ["Row", "Column tried", "Result"],
  "rows": [["0","0","→ row 1: 2; row 2: none → back"],["1","3","row 2: 1; row 3: none → back"],["0","1","row 1: 3; row 2: 0; row 3: 2 ✓"],["0","2","mirror solution ✓"]],
  "hit": 2},
 "side": [["Scan earlier rows", "O(n! · n)", "O(n)", "Simplest"],
          ["Three sets", "O(n!)", "O(n)", "Default answer"]],
 "trigger": "Place pieces with row / column / diagonal conflicts → one per row; track <b>c, r − c, r + c</b>.",
 "edges": "n = 1 (one board) · n = 2, 3 (none).",
 "related": "#52 N-Queens II · #37 Sudoku Solver · #1001 Grid Illumination",
 "recall": "Recurse on rows; free if c, r − c, r + c unused; insert, recurse, remove.",
}

SUDOKU = {
 "id": "sudoku-solver", "lc": 37, "title": "Sudoku Solver", "diff": "Hard",
 "tags": ["Backtracking", "Bitmask"], "tech": "Try each legal digit, undo on a dead end",
 "problem": ["Fill the empty cells (\".\") so every row, column and 3 × 3 box contains 1–9 exactly once. The puzzle has exactly one solution.",
             "Pick an empty cell, try each digit that doesn't clash, recurse; if nothing works further on, undo and try the next digit."],
 "bullets": ["9 × 9 board; exactly one solution.", "Modify the board in place."],
 "example": "53..7....\n6..195...\n.98....6.\n…\n→ 534678912\n  672195348 …",
 "example_note": "Box index = (r / 3) · 3 + c / 3.",
 "approaches": [
  {"title": "Backtracking, scan row / column / box each time", "time": "O(9ᵉ) worst", "space": "O(e)",
   "intuition": "find the next empty cell; for each digit that's absent from its row, column and box, place it and recurse.",
   "steps": ["canPlace checks 27 cells.", "First empty cell → try 1…9.", "None works → reset to \".\" and return false."],
   "note": "Every placement re-scans the board.",
   "code": """func solveSudoku(_ board: inout [[Character]]) {
    func canPlace(_ r: Int, _ c: Int, _ d: Character) -> Bool {
        for i in 0..<9 {
            if board[r][i] == d || board[i][c] == d { return false }
            if board[3 * (r / 3) + i / 3][3 * (c / 3) + i % 3] == d {
                return false
            }
        }
        return true
    }
    func solve() -> Bool {
        for r in 0..<9 { for c in 0..<9 where board[r][c] == "." {
            for d in "123456789" where canPlace(r, c, d) {
                board[r][c] = d
                if solve() { return true }
                board[r][c] = "."
            }
            return false  // no digit fits here
        } }
        return true  // no empty cell left
    }
    _ = solve()
}"""},
  {"title": "Bitmasks per row, column and box", "time": "O(9ᵉ) worst, much faster", "space": "O(e)",
   "intuition": "keep a 9-bit mask of used digits for each row, column and box, and a list of empty cells. A digit is legal when its bit is free in all three masks.",
   "steps": ["Build the masks and the empty list.", "solve(k): used = rows | cols | box.", "Try free bits; set them, recurse, clear them with ^."],
   "note": "Choosing the empty cell with the fewest options next (MRV) speeds it up further.",
   "code": """func solveSudoku(_ board: inout [[Character]]) {
    var rows = [Int](repeating: 0, count: 9)
    var cols = rows, boxes = rows
    var empty: [(Int, Int)] = []
    for r in 0..<9 { for c in 0..<9 {
        if let d = board[r][c].wholeNumberValue {
            let bit = 1 << d
            rows[r] |= bit; cols[c] |= bit
            boxes[r / 3 * 3 + c / 3] |= bit
        } else { empty.append((r, c)) }
    } }
    func solve(_ k: Int) -> Bool {
        if k == empty.count { return true }
        let (r, c) = empty[k], b = r / 3 * 3 + c / 3
        let used = rows[r] | cols[c] | boxes[b]
        for d in 1...9 where used & (1 << d) == 0 {
            let bit = 1 << d
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
            board[r][c] = Character(String(d))
            if solve(k + 1) { return true }
            rows[r] ^= bit; cols[c] ^= bit; boxes[b] ^= bit
        }
        board[r][c] = "."
        return false
    }
    _ = solve(0)
}""",
   "why": "<b>Swift note:</b> nested functions may capture an <code>inout</code> parameter as long as they don't escape, which is why <code>solve</code> can write to <code>board</code>."},
 ],
 "dry": {"intro": "cell (0, 2) of the example · approach 2",
  "headers": ["Mask", "Digits used"],
  "rows": [["Row 0","5 3 7"],["Column 2","8"],["Box 0","5 3 6 9 8"],["Free","1, 2, 4 → try 1 first, backtrack if needed ✓"]],
  "hit": 3},
 "side": [["Scan checks", "Exponential", "O(e)", "Simplest"],
          ["Bitmasks", "Exponential, fast", "O(e)", "Default answer"]],
 "trigger": "Fill a grid under row / column / box rules → backtracking with <b>bitmask constraints</b>.",
 "edges": "Already solved · many empties · the box index formula.",
 "related": "#36 Valid Sudoku · #51 N-Queens · #1307 Verbal Arithmetic Puzzle",
 "recall": "used = rows[r] | cols[c] | boxes[b]; try free bits; set, recurse, clear.",
}

REMOVE_INVALID = {
 "id": "remove-invalid-parentheses", "lc": 301, "title": "Remove Invalid Parentheses", "diff": "Hard",
 "tags": ["BFS", "Backtracking", "Pruning"], "tech": "Count the extra \"(\" and \")\" first",
 "problem": ["Remove the minimum number of brackets to make s valid; return every distinct result. Letters stay.",
             "Two views: BFS removes one character per level, so the first level with a valid string is the minimum. Or count exactly how many \"(\" and \")\" must go and only explore removals of those."],
 "bullets": ["1 ≤ n ≤ 25; at most 20 brackets.", "Answers in any order."],
 "example": "\"()())()\" → (())() ()()()\n\"(a)())()\" → (a())() (a)()()\n\")(\"      → \"\"",
 "example_note": "One \")\" too many in the first two.",
 "approaches": [
  {"title": "BFS by number of removals", "time": "O(n · 2ⁿ)", "space": "O(2ⁿ)",
   "intuition": "level k holds every string with k characters removed. Check a level for valid strings; if any, that's the answer.",
   "steps": ["level = {s}.", "Valid strings in level → return them.", "Next level: remove one bracket from each string (Set removes repeats)."],
   "note": "Easy to trust; levels can get large.",
   "code": """func removeInvalidParentheses(_ s: String) -> [String] {
    func isValid(_ t: String) -> Bool {
        var bal = 0
        for ch in t {
            if ch == "(" { bal += 1 }
            else if ch == ")" { bal -= 1; if bal < 0 { return false } }
        }
        return bal == 0
    }
    var level: Set<String> = [s]
    while true {
        let valid = level.filter(isValid)
        if !valid.isEmpty { return Array(valid) }  // fewest removals
        var next = Set<String>()
        for t in level {
            let c = Array(t)
            for i in c.indices where c[i] == "(" || c[i] == ")" {
                var d = c; d.remove(at: i); next.insert(String(d))
            }
        }
        level = next
    }
}"""},
  {"title": "DFS with exact removal counts", "time": "O(2ⁿ)", "space": "O(n)",
   "intuition": "a first pass counts the unmatched \")\" (right) and leftover \"(\" (left): exactly those must be removed. DFS chooses which ones, keeping an open count so the kept string never goes negative.",
   "steps": ["Count left and right.", "At \"(\": remove if left &gt; 0; or keep (open + 1).", "At \")\": remove if right &gt; 0; or keep if open &gt; 0.", "End with all counts 0 → record."],
   "note": "Only minimal removals are ever explored.",
   "code": """func removeInvalidParentheses(_ s: String) -> [String] {
    let c = Array(s)
    var left = 0, right = 0  // extra "(" and ")" to remove
    for ch in c {
        if ch == "(" { left += 1 }
        else if ch == ")" { if left > 0 { left -= 1 } else { right += 1 } }
    }
    var result = Set<String>(), path: [Character] = []
    func dfs(_ i: Int, _ l: Int, _ r: Int, _ open: Int) {
        if i == c.count {
            if l == 0 && r == 0 && open == 0 {
                result.insert(String(path))
            }
            return
        }
        let ch = c[i]
        if ch == "(" && l > 0 { dfs(i + 1, l - 1, r, open) }  // drop
        if ch == ")" && r > 0 { dfs(i + 1, l, r - 1, open) }
        path.append(ch)  // keep it
        if ch == "(" { dfs(i + 1, l, r, open + 1) }
        else if ch == ")" { if open > 0 { dfs(i + 1, l, r, open - 1) } }
        else { dfs(i + 1, l, r, open) }
        path.removeLast()
    }
    dfs(0, left, right, 0)
    return Array(result)
}"""},
 ],
 "dry": {"intro": "<code>\"()())()\"</code> · approach 2",
  "headers": ["Step", "Detail"],
  "rows": [["Count","left = 0, right = 1"],["Drop the \")\" at 1","\"(())()\" … ✓"],["Drop the \")\" at 3 or 4","\"()()()\" (same string twice, Set keeps one) ✓"],["Others","open would go negative → cut"]],
  "hit": 2, "mono": [1]},
 "side": [["BFS levels", "O(n · 2ⁿ)", "O(2ⁿ)", "Easy to trust"],
          ["Counted DFS", "O(2ⁿ)", "O(n)", "Default answer"]],
 "trigger": "\"Remove the fewest to make valid, return all\" → <b>BFS levels</b>, or count exact removals and DFS.",
 "edges": "Already valid · only letters · all brackets removed (\"\").",
 "related": "#1249 Minimum Remove to Make Valid Parentheses · #921 Minimum Add to Make Parentheses Valid · #22 Generate Parentheses",
 "recall": "Count extra ( and ); DFS: drop if quota, keep if open stays ≥ 0; record when all counts are 0.",
}

UNIQUE_PATHS_III = {
 "id": "unique-paths-iii", "lc": 980, "title": "Unique Paths III", "diff": "Hard",
 "tags": ["Backtracking", "Grid DFS", "Bitmask DP"], "tech": "Count cells left; finish only at 0",
 "problem": ["A grid has a start (1), an end (2), empty squares (0) and obstacles (−1). Count the 4-directional walks from start to end that visit every non-obstacle square exactly once.",
             "Backtracking with a counter of squares still to visit: reaching the end only counts when that counter is 0."],
 "bullets": ["1 ≤ m · n ≤ 20."],
 "example": "[[1,0,0,0],\n [0,0,0,0],\n [0,0,2,-1]] → 2\n[[0,1],[2,0]] → 0",
 "example_note": "The second grid can't cover all 4 squares and end at 2.",
 "approaches": [
  {"title": "DFS, mark in place, count what's left", "time": "O(3^(m·n))", "space": "O(m·n)",
   "intuition": "left = squares (start + empty) not yet visited. Step on a square → left − 1, mark it −1, recurse in 4 directions, restore.",
   "steps": ["Count empties + start; find start.", "Out of bounds or −1 → 0.", "End → left == 0 ? 1 : 0.", "Mark, sum 4 directions, unmark."],
   "note": "Fast in practice because the grid is tiny.",
   "code": """func uniquePathsIII(_ grid: [[Int]]) -> Int {
    var g = grid
    let m = g.count, n = g[0].count
    var left = 1, sr = 0, sc = 0  // the start square counts
    for r in 0..<m { for c in 0..<n {
        if g[r][c] == 0 { left += 1 }
        else if g[r][c] == 1 { sr = r; sc = c }
    } }
    func dfs(_ r: Int, _ c: Int, _ left: Int) -> Int {
        guard r >= 0, r < m, c >= 0, c < n, g[r][c] >= 0
        else { return 0 }
        if g[r][c] == 2 { return left == 0 ? 1 : 0 }
        g[r][c] = -1  // visited
        let paths = dfs(r + 1, c, left - 1) + dfs(r - 1, c, left - 1)
                  + dfs(r, c + 1, left - 1) + dfs(r, c - 1, left - 1)
        g[r][c] = 0
        return paths
    }
    return dfs(sr, sc, left)
}"""},
  {"title": "Memoised (cell, visited mask)", "time": "O(2^(m·n) · m·n)", "space": "O(2^(m·n))",
   "intuition": "the number of ways to finish depends only on where you are and which squares are visited, so memoise on (cell, mask).",
   "steps": ["target = mask of all non-obstacle squares.", "count(cell, mask): at end → mask == target.", "Sum over unvisited neighbours; memoise."],
   "note": "Bounded by 2²⁰ · 20 states; the plain DFS is usually faster here.",
   "code": """func uniquePathsIII(_ grid: [[Int]]) -> Int {
    let m = grid.count, n = grid[0].count
    var target = 0, start = 0, end = 0
    for r in 0..<m { for c in 0..<n {
        let i = r * n + c
        if grid[r][c] != -1 { target |= 1 << i }
        if grid[r][c] == 1 { start = i }
        if grid[r][c] == 2 { end = i }
    } }
    var memo: [Int: Int] = [:]  // key: mask << 5 | cell
    func count(_ cell: Int, _ mask: Int) -> Int {
        if cell == end { return mask == target ? 1 : 0 }
        let key = mask << 5 | cell
        if let v = memo[key] { return v }
        var total = 0
        let r = cell / n, c = cell % n
        for (dr, dc) in [(1, 0), (-1, 0), (0, 1), (0, -1)] {
            let nr = r + dr, nc = c + dc, next = nr * n + nc
            guard nr >= 0, nr < m, nc >= 0, nc < n,
                  grid[nr][nc] != -1, mask & (1 << next) == 0
            else { continue }
            total += count(next, mask | 1 << next)
        }
        memo[key] = total
        return total
    }
    return count(start, 1 << start)
}"""},
 ],
 "dry": {"intro": "<code>[[1, 0], [0, 2]]</code> · approach 1",
  "headers": ["Path", "left", "Result"],
  "rows": [["start (0,0)","3",""],["→ (0,1) → (1,1)","end with left 1","0 (skipped (1,0))"],["→ (0,1) → … (1,0)?","not adjacent from (1,1) side",""],["Every route misses a square","","→ 0 ✓"]],
  "hit": 3},
 "side": [["DFS + counter", "O(3^(mn))", "O(mn)", "Default answer"],
          ["Mask memo", "O(2^(mn) · mn)", "O(2^(mn))", "Bounded worst case"]],
 "trigger": "Count paths that <b>cover every cell exactly once</b> → backtracking with a remaining counter (or mask DP).",
 "edges": "Start next to end · obstacles cutting the grid · 1 × n line.",
 "related": "#79 Word Search · #62 Unique Paths · #847 Shortest Path Visiting All Nodes",
 "recall": "left = empties + start; dfs marks −1, passes left − 1; at end count iff left == 0.",
}

SPECIAL_BINARY = {
 "id": "special-binary-string", "lc": 761, "title": "Special Binary String", "diff": "Hard",
 "tags": ["Recursion", "Sorting", "Decomposition"], "tech": "Split into top-level pieces, sort descending",
 "problem": ["A special string has equal 1s and 0s and every prefix has at least as many 1s as 0s (like brackets, 1 = \"(\"). You may swap two adjacent non-empty special substrings, any number of times. Return the lexicographically largest result.",
             "A special string splits uniquely into top-level pieces \"1 inner 0\". Swaps let you reorder those pieces freely, and each inner part can be optimised the same way. So: optimise each inner part recursively, then sort the pieces in descending order."],
 "bullets": ["1 ≤ n ≤ 50; s is special."],
 "example": "\"11011000\" → \"11100100\"\n\"10\"       → \"10\"",
 "example_note": "Pieces of the inner \"101100\" are \"10\" and \"1100\"; sorted → \"1100\" \"10\".",
 "approaches": [
  {"title": "Search every reachable string", "time": "Exponential", "space": "Exponential",
   "intuition": "DFS over strings: from each, try every swap of two adjacent special substrings; keep the largest seen.",
   "steps": ["For each i &lt; j &lt; k with s[i..&lt;j] and s[j..&lt;k] special: swap.", "Track visited strings and the maximum."],
   "note": "Only for checking small cases.",
   "code": """func makeLargestSpecial(_ s: String) -> String {
    func isSpecial(_ t: ArraySlice<Character>) -> Bool {
        var bal = 0
        for ch in t {
            bal += ch == "1" ? 1 : -1
            if bal < 0 { return false }
        }
        return bal == 0
    }
    var seen: Set<String> = [s], stack = [s], best = s
    while let t = stack.popLast() {
        best = max(best, t)
        let c = Array(t), n = c.count
        for i in 0..<n {
            for j in (i + 1)...n where isSpecial(c[i..<j]) {
                for k in stride(from: j + 1, through: n, by: 1)
                where isSpecial(c[j..<k]) {
                    let u = String(c[..<i] + c[j..<k]
                                   + c[i..<j] + c[k...])
                    if seen.insert(u).inserted { stack.append(u) }
                }
            }
        }
    }
    return best
}"""},
  {"title": "Recursive decomposition + sort", "time": "O(n²) (n ≤ 50)", "space": "O(n)",
   "intuition": "walk with a balance counter; each time it returns to 0, s[start…i] is a top-level piece \"1 inner 0\". Replace inner with its own best form, then sort all pieces descending and join.",
   "steps": ["bal += ±1; bal == 0 → piece found.", "piece = \"1\" + solve(inner) + \"0\".", "Join pieces sorted by &gt;."],
   "note": "Same idea as sorting the children of every node in a tree.",
   "code": """func makeLargestSpecial(_ s: String) -> String {
    let c = Array(s)
    var pieces: [String] = [], bal = 0, start = 0
    for (i, ch) in c.enumerated() {
        bal += ch == "1" ? 1 : -1
        if bal == 0 {  // c[start...i] = "1" + inner + "0"
            let inner = String(c[(start + 1)..<i])
            pieces.append("1" + makeLargestSpecial(inner) + "0")
            start = i + 1
        }
    }
    return pieces.sorted(by: >).joined()
}"""},
 ],
 "dry": {"intro": "<code>\"11011000\"</code> · approach 2",
  "headers": ["Level", "Pieces", "Sorted, joined"],
  "rows": [["Top","\"11011000\" (one piece)","1 + best(\"101100\") + 0"],["Inner \"101100\"","\"10\", \"1100\"","\"1100\" + \"10\""],["Result","","\"1\" + \"110010\" + \"0\" = \"11100100\" ✓"]],
  "hit": 2},
 "side": [["Search all swaps", "Exponential", "Exponential", "Checking only"],
          ["Decompose + sort", "O(n²)", "O(n)", "Default answer"]],
 "trigger": "Bracket-like string where adjacent balanced blocks can be swapped → <b>decompose into top-level blocks</b>, recurse, sort.",
 "edges": "\"10\" · already largest · deeply nested.",
 "related": "#678 Valid Parenthesis String · #856 Score of Parentheses · #1190 Reverse Substrings Between Each Pair of Parentheses",
 "recall": "Split at balance 0 into \"1 inner 0\"; recurse on inner; sort pieces descending; join.",
}

BASICS = [POW]
SUBSET_COMB = [SUBSETS, SUBSETS_II, COMBINATIONS, COMB_SUM, COMB_SUM_II, COMB_SUM_III]
PERMS = [PERMUTATIONS, PERMUTATIONS_II, PHONE]
PARTITION = [GEN_PARENS, PAL_PARTITION, RESTORE_IP, WORD_SEARCH]
HARD = [N_QUEENS, SUDOKU, REMOVE_INVALID, UNIQUE_PATHS_III, SPECIAL_BINARY]

TOPIC = {
    "num": "15",
    "name": "Backtracking",
    "slug": "backtracking",
    "lead": "Backtracking explores a tree of choices: <b>choose</b>, <b>recurse</b>, <b>undo</b>. Subsets record at every node; combinations stop at a size or sum; permutations pick any unused element; grid searches mark a cell while it's on the path. The speed comes from <b>pruning</b>: break when sorted values overshoot, skip duplicate choices at the same depth, and stop branches that can't finish. In Swift, nested <code>func</code>s capture <code>result</code> and <code>path</code> without passing them around.",
    "subtopics": [
        {"name": "Recursion Basics",
         "spot": "a problem that shrinks to a smaller copy of itself.",
         "move": "solve the smaller copy once, combine, and stop at a base case. Halving the input gives O(log n).",
         "template": """func f(_ n: Int) -> T {
    if n == 0 { return base }
    let half = f(n / 2)  // once!
    return combine(half, n)
}""",
         "ids": [p["id"] for p in BASICS]},
        {"name": "Subsets and Combinations",
         "spot": "choose some elements, order doesn't matter: all subsets, k of n, or a target sum.",
         "move": "loop from a start index so each set is built in one order; recurse with i + 1 (or i to allow reuse); sort to break early and skip duplicates.",
         "template": """func bt(_ start: Int) {
    result.append(path)  // or check goal
    for i in start..<n {
        if i > start && a[i] == a[i - 1] {
            continue  // duplicate choice
        }
        path.append(a[i])
        bt(i + 1)
        path.removeLast()
    }
}""",
         "ids": [p["id"] for p in SUBSET_COMB]},
        {"name": "Permutations",
         "spot": "every ordering, or one choice from each of several groups.",
         "move": "at each position try every unused element (a used array, or swap into place); for groups, loop over the current group's options.",
         "template": """func bt() {
    if path.count == n {
        result.append(path); return
    }
    for i in 0..<n where !used[i] {
        used[i] = true; path.append(a[i])
        bt()
        path.removeLast(); used[i] = false
    }
}""",
         "ids": [p["id"] for p in PERMS]},
        {"name": "Partitioning and Grid Search",
         "spot": "cut a string into valid pieces, build a valid string, or trace a path in a grid.",
         "move": "try every next cut (or next cell) that keeps the partial answer valid; in a grid, mark the cell before recursing and unmark after.",
         "template": """func dfs(_ r: Int, _ c: Int, _ i: Int)
    -> Bool {
    if i == word.count { return true }
    guard inBounds, b[r][c] == word[i]
    else { return false }
    b[r][c] = "#"  // mark
    defer { b[r][c] = word[i] }
    return dfs(r + 1, c, i + 1) || …
}""",
         "ids": [p["id"] for p in PARTITION]},
        {"name": "Hard Backtracking",
         "spot": "large search spaces with strong rules: queens, sudoku, minimal edits, covering every cell.",
         "move": "keep the constraints in O(1)-checkable form (sets, bitmasks, counters) so each step is cheap, and prune as early as possible.",
         "template": """func place(_ r: Int) {
    if r == n { record(); return }
    for c in 0..<n where free(r, c) {
        take(r, c)      // sets / bits
        place(r + 1)
        release(r, c)
    }
}""",
         "ids": [p["id"] for p in HARD]},
    ],
}

PROBLEMS = BASICS + SUBSET_COMB + PERMS + PARTITION + HARD
