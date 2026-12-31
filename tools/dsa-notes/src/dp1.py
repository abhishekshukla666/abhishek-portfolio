# Topic 26 · DP Foundations and 1-D DP (AlgoMaster AM-600, sub-topic layout). 13 problems.
# Tested in /home/claude/tests/dp1_ports.py. Heap<T> is the struct from topic 19.

FIB = {
 "id": "fibonacci-number", "lc": 509, "title": "Fibonacci Number", "diff": "Easy",
 "tags": ["Recursion", "Memoisation", "Tabulation"], "tech": "Overlapping subproblems: compute each F(i) once",
 "problem": ["F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2). Return F(n).",
             "The plain recursion recomputes the same values exponentially often: F(5) asks for F(3) twice, F(2) three times. Remembering answers (memoisation), or building them bottom-up, does each value once. Since F(n) only needs the last two values, two variables are enough."],
 "bullets": ["0 ≤ n ≤ 30."],
 "example": "n = 2 → 1\nn = 4 → 3\nn = 10 → 55",
 "example_note": "0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55.",
 "approaches": [
  {"title": "Plain recursion", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "write the definition directly.",
   "steps": ["n &lt; 2 → n.", "Else fib(n − 1) + fib(n − 2)."],
   "note": "The call tree has about φⁿ nodes.",
   "code": """func fib(_ n: Int) -> Int {
    n < 2 ? n : fib(n - 1) + fib(n - 2)
}"""},
  {"title": "Top-down with a memo", "time": "O(n)", "space": "O(n)",
   "intuition": "the same recursion, but store each answer the first time it's computed and return it on later calls.",
   "steps": ["memo[i] = −1 means unknown.", "f(i): base case, cached value, or compute and store."],
   "note": "Every state is solved once, so the work is linear.",
   "code": """func fib(_ n: Int) -> Int {
    var memo = [Int](repeating: -1, count: n + 1)  // -1 = unknown
    func f(_ i: Int) -> Int {
        if i < 2 { return i }
        if memo[i] >= 0 { return memo[i] }
        memo[i] = f(i - 1) + f(i - 2)
        return memo[i]
    }
    return f(n)
}"""},
  {"title": "Bottom-up with two variables", "time": "O(n)", "space": "O(1)",
   "intuition": "build from F(0), F(1) upward, keeping only the last two values.",
   "steps": ["a = F(0), b = F(1).", "Repeat: (a, b) = (b, a + b).", "Return b."],
   "note": "The usual final form of a linear recurrence.",
   "code": """func fib(_ n: Int) -> Int {
    guard n >= 2 else { return n }
    var a = 0, b = 1  // F(i − 2), F(i − 1)
    for _ in 2...n { (a, b) = (b, a + b) }
    return b
}"""},
 ],
 "dry": {"intro": "n = 5 · approach 3",
  "headers": ["i", "a", "b"],
  "rows": [["start","0","1"],["2","1","1"],["3","1","2"],["4","2","3"],["5","3","5 ✓"]],
  "hit": 4},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Shows the recurrence"],
          ["Memo", "O(n)", "O(n)", "Top-down DP"],
          ["Two variables", "O(n)", "O(1)", "Default answer"]],
 "trigger": "A recurrence whose subcalls <b>repeat</b> → memoise, then tabulate, then keep only the window you need.",
 "edges": "n = 0 → 0 · n = 1 → 1.",
 "related": "#70 Climbing Stairs · #1137 N-th Tribonacci Number · #746 Min Cost Climbing Stairs",
 "recall": "a, b = 0, 1; repeat (a, b) = (b, a + b).",
}

CLIMB = {
 "id": "climbing-stairs", "lc": 70, "title": "Climbing Stairs", "diff": "Easy",
 "tags": ["1-D DP", "Counting"], "tech": "Ways to reach i = ways to i − 1 + ways to i − 2",
 "problem": ["You climb 1 or 2 steps at a time. Return how many distinct ways there are to reach the top of an n-step staircase.",
             "Every way to reach step i ends with a 1-step from i − 1 or a 2-step from i − 2, and those two groups don't overlap. So ways(i) = ways(i − 1) + ways(i − 2): Fibonacci shifted by one."],
 "bullets": ["1 ≤ n ≤ 45."],
 "example": "n = 2 → 2\nn = 3 → 3\nn = 5 → 8",
 "example_note": "n = 3: 1+1+1, 1+2, 2+1.",
 "approaches": [
  {"title": "Plain recursion", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "split on the last step taken.",
   "steps": ["n ≤ 2 → n.", "Else ways(n − 1) + ways(n − 2)."],
   "note": "Times out around n = 40.",
   "code": """func climbStairs(_ n: Int) -> Int {
    n <= 2 ? n : climbStairs(n - 1) + climbStairs(n - 2)
}"""},
  {"title": "Table of ways", "time": "O(n)", "space": "O(n)",
   "intuition": "dp[i] = number of ways to stand on step i; dp[0] = dp[1] = 1.",
   "steps": ["dp[0] = dp[1] = 1.", "dp[i] = dp[i − 1] + dp[i − 2].", "Return dp[n]."],
   "note": "Bottom-up order guarantees both inputs are ready.",
   "code": """func climbStairs(_ n: Int) -> Int {
    var dp = [Int](repeating: 1, count: n + 1)  // dp[0] = dp[1] = 1
    for i in stride(from: 2, through: n, by: 1) {
        dp[i] = dp[i - 1] + dp[i - 2]
    }
    return dp[n]
}"""},
  {"title": "Two variables", "time": "O(n)", "space": "O(1)",
   "intuition": "only the previous two counts are needed.",
   "steps": ["a = ways(0), b = ways(1) = 1.", "n − 1 times: (a, b) = (b, a + b)."],
   "note": "Same loop as Fibonacci.",
   "code": """func climbStairs(_ n: Int) -> Int {
    var a = 1, b = 1  // ways to reach i − 2, i − 1
    for _ in 1..<n { (a, b) = (b, a + b) }
    return b
}"""},
 ],
 "dry": {"intro": "n = 5 · approach 2",
  "headers": ["i", "dp[i − 2]", "dp[i − 1]", "dp[i]"],
  "rows": [["2","1","1","2"],["3","1","2","3"],["4","2","3","5"],["5","3","5","8 ✓"]],
  "hit": 3},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Brute force"],
          ["Table", "O(n)", "O(n)", "Easy to extend"],
          ["Two variables", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Number of ways\" built from a few <b>smaller step sizes</b> → sum the ways of the earlier states.",
 "edges": "n = 1 → 1 · n = 2 → 2 · step sizes other than 1 and 2.",
 "related": "#509 Fibonacci Number · #746 Min Cost Climbing Stairs · #1137 N-th Tribonacci Number",
 "recall": "ways(i) = ways(i − 1) + ways(i − 2); two variables.",
}

MIN_COST_STAIRS = {
 "id": "min-cost-climbing-stairs", "lc": 746, "title": "Min Cost Climbing Stairs", "diff": "Easy",
 "tags": ["1-D DP", "Minimum cost"], "tech": "Cheapest way onto step i comes from i − 1 or i − 2",
 "problem": ["Paying cost[i] lets you climb 1 or 2 steps from step i. You may start on step 0 or 1. Return the minimum cost to reach the top (just past the last step).",
             "To stand on step i you came from i − 1 (paying its cost) or i − 2 (paying its cost). Take the cheaper. Starting on 0 or 1 is free, so both start at 0."],
 "bullets": ["2 ≤ cost.length ≤ 1000; 0 ≤ cost[i] ≤ 999."],
 "example": "[10, 15, 20] → 15\n[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]\n→ 6",
 "example_note": "First: start at 1, pay 15, jump two to the top.",
 "approaches": [
  {"title": "Recursion from each step", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "f(i) = cost of leaving from step i = cost[i] + the cheaper of f(i + 1), f(i + 2); past the end costs 0.",
   "steps": ["f(i ≥ n) = 0.", "f(i) = cost[i] + min(f(i + 1), f(i + 2)).", "Answer min(f(0), f(1))."],
   "note": "Recomputes suffixes exponentially often.",
   "code": """func minCostClimbingStairs(_ cost: [Int]) -> Int {
    func f(_ i: Int) -> Int {  // cheapest from step i to the top
        i >= cost.count ? 0 : cost[i] + min(f(i + 1), f(i + 2))
    }
    return min(f(0), f(1))
}"""},
  {"title": "Table: cost to stand on step i", "time": "O(n)", "space": "O(n)",
   "intuition": "dp[i] = cheapest way to stand on step i. dp[0] = dp[1] = 0; the top is step n.",
   "steps": ["dp[i] = min(dp[i − 1] + cost[i − 1], dp[i − 2] + cost[i − 2]).", "Return dp[n]."],
   "note": "Forward direction; the recursion went backwards.",
   "code": """func minCostClimbingStairs(_ cost: [Int]) -> Int {
    let n = cost.count
    var dp = [Int](repeating: 0, count: n + 1)  // free start on 0 or 1
    for i in 2...n {
        dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
    }
    return dp[n]
}"""},
  {"title": "Two variables", "time": "O(n)", "space": "O(1)",
   "intuition": "only the costs to stand on the last two steps are needed.",
   "steps": ["a = b = 0.", "For i in 2…n: (a, b) = (b, min(b + cost[i − 1], a + cost[i − 2])).", "Return b."],
   "note": "Rolling the table down to two cells.",
   "code": """func minCostClimbingStairs(_ cost: [Int]) -> Int {
    var a = 0, b = 0  // cost to stand on i − 2, i − 1
    for i in 2...cost.count {
        (a, b) = (b, min(b + cost[i - 1], a + cost[i - 2]))
    }
    return b
}"""},
 ],
 "dry": {"intro": "[10, 15, 20] · approach 2",
  "headers": ["i", "From i − 1", "From i − 2", "dp[i]"],
  "rows": [["0, 1","","","0, 0"],["2","0 + 15","0 + 10","10"],["3 (top)","10 + 20","0 + 15","15 ✓"]],
  "hit": 2},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Brute force"],
          ["Table", "O(n)", "O(n)", "Clear states"],
          ["Two variables", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Cheapest way along a line with <b>small jumps</b> → dp[i] = min over the previous few states + their cost.",
 "edges": "Two steps → min of the two · zero costs · the top is past the last index.",
 "related": "#70 Climbing Stairs · #198 House Robber · #1137 N-th Tribonacci Number",
 "recall": "dp[i] = min(dp[i − 1] + cost[i − 1], dp[i − 2] + cost[i − 2]).",
}

ROBBER = {
 "id": "house-robber", "lc": 198, "title": "House Robber", "diff": "Medium",
 "tags": ["1-D DP", "Take or skip"], "tech": "Best up to i = max(skip i, take i + best up to i − 2)",
 "problem": ["nums[i] is the money in house i. You can't rob two adjacent houses. Return the most money you can rob.",
             "At each house there are two choices: skip it (keep the best so far) or rob it (its money plus the best up to two houses back). The answer only ever depends on the last two best values."],
 "bullets": ["1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 400."],
 "example": "[1, 2, 3, 1] → 4\n[2, 7, 9, 3, 1] → 12",
 "example_note": "Second: houses 0, 2, 4 → 2 + 9 + 1.",
 "approaches": [
  {"title": "Recursion: take or skip", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "rob(i) = best from house i onward = max(rob(i + 1), nums[i] + rob(i + 2)).",
   "steps": ["Past the end → 0.", "max(skip, take)."],
   "note": "The same suffixes are solved many times.",
   "code": """func rob(_ nums: [Int]) -> Int {
    func best(_ i: Int) -> Int {  // best from house i onward
        i >= nums.count ? 0 : max(best(i + 1), nums[i] + best(i + 2))
    }
    return best(0)
}"""},
  {"title": "Table over prefixes", "time": "O(n)", "space": "O(n)",
   "intuition": "dp[i] = best using the first i houses. dp[i] = max(dp[i − 1], dp[i − 2] + nums[i − 1]).",
   "steps": ["dp[0] = 0, dp[1] = nums[0].", "Fill left to right.", "Return dp[n]."],
   "note": "One extra cell at the front avoids index checks.",
   "code": """func rob(_ nums: [Int]) -> Int {
    let n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)  // first i houses
    dp[1] = nums[0]
    for i in stride(from: 2, through: n, by: 1) {
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])
    }
    return dp[n]
}"""},
  {"title": "Two variables", "time": "O(n)", "space": "O(1)",
   "intuition": "prev = best two houses back, cur = best up to the last house.",
   "steps": ["prev = cur = 0.", "For each x: (prev, cur) = (cur, max(cur, prev + x)).", "Return cur."],
   "note": "The building block for House Robber II and Delete and Earn.",
   "code": """func rob(_ nums: [Int]) -> Int {
    var prev = 0, cur = 0  // best up to i − 2, i − 1
    for x in nums { (prev, cur) = (cur, max(cur, prev + x)) }
    return cur
}"""},
 ],
 "dry": {"intro": "[2, 7, 9, 3, 1] · approach 3",
  "headers": ["x", "prev", "cur"],
  "rows": [["2","0","2"],["7","2","7"],["9","7","11"],["3","11","11"],["1","11","12 ✓"]],
  "hit": 4},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Brute force"],
          ["Table", "O(n)", "O(n)", "Reconstruct choices"],
          ["Two variables", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Pick items for max value with <b>no two adjacent</b> → take/skip DP over the last two states.",
 "edges": "One house · all zeros · two large houses separated by one.",
 "related": "#213 House Robber II · #740 Delete and Earn · #337 House Robber III",
 "recall": "(prev, cur) = (cur, max(cur, prev + x)).",
}

ROBBER2 = {
 "id": "house-robber-ii", "lc": 213, "title": "House Robber II", "diff": "Medium",
 "tags": ["1-D DP", "Circular array"], "tech": "Break the circle: skip the first or skip the last",
 "problem": ["The houses are in a circle, so the first and last houses are adjacent. Return the most money you can rob without robbing two adjacent houses.",
             "The circle only adds one constraint: house 0 and house n − 1 can't both be robbed. So at least one of them is skipped. Run the straight-line House Robber twice (without the last house, without the first) and take the better."],
 "bullets": ["1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 1000."],
 "example": "[2, 3, 2] → 3\n[1, 2, 3, 1] → 4\n[1, 2, 3] → 3",
 "example_note": "First: 2 + 2 isn't allowed because they're neighbours.",
 "approaches": [
  {"title": "Memoised take/skip remembering house 0", "time": "O(n)", "space": "O(n)",
   "intuition": "the usual recursion, plus a flag for whether house 0 was robbed. If it was, the last house is off-limits.",
   "steps": ["f(i, tookFirst): past the end, or last house with tookFirst → 0.", "max(skip, nums[i] + f(i + 2, tookFirst || i == 0)).", "Memoise on (i, flag)."],
   "note": "Adding state to handle the wrap-around.",
   "code": """func rob(_ nums: [Int]) -> Int {
    let n = nums.count
    if n == 1 { return nums[0] }
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ tookFirst: Bool) -> Int {
        if i >= n || (i == n - 1 && tookFirst) { return 0 }
        let key = i * 2 + (tookFirst ? 1 : 0)
        if let v = memo[key] { return v }
        let v = max(f(i + 1, tookFirst),
                    nums[i] + f(i + 2, tookFirst || i == 0))
        memo[key] = v
        return v
    }
    return f(0, false)
}"""},
  {"title": "Two straight-line passes", "time": "O(n)", "space": "O(1)",
   "intuition": "either the last house is unused (rob 0 … n − 2) or the first is unused (rob 1 … n − 1). Each is plain House Robber.",
   "steps": ["n == 1 → nums[0].", "line(slice) = two-variable House Robber.", "max(line(dropLast), line(dropFirst))."],
   "note": "ArraySlice avoids copying.",
   "code": """func rob(_ nums: [Int]) -> Int {
    if nums.count == 1 { return nums[0] }
    func line(_ a: ArraySlice<Int>) -> Int {
        var prev = 0, cur = 0
        for x in a { (prev, cur) = (cur, max(cur, prev + x)) }
        return cur
    }
    return max(line(nums.dropLast()), line(nums.dropFirst()))
}"""},
 ],
 "dry": {"intro": "[1, 2, 3, 1] · approach 2",
  "headers": ["Pass", "Houses", "Best"],
  "rows": [["without last","1 2 3","1 + 3 = 4"],["without first","2 3 1","3"],["answer","","max = 4 ✓"]],
  "hit": 2},
 "side": [["Memo + flag", "O(n)", "O(n)", "General technique"],
          ["Two passes", "O(n)", "O(1)", "Default answer"]],
 "trigger": "A <b>circular</b> version of a line DP → solve two lines that each drop one end (or add a flag).",
 "edges": "One house → itself · two houses → the bigger · all equal.",
 "related": "#198 House Robber · #337 House Robber III · #2560 House Robber IV",
 "recall": "max(rob(0 … n − 2), rob(1 … n − 1)); n == 1 → nums[0].",
}

DELETE_EARN = {
 "id": "delete-and-earn", "lc": 740, "title": "Delete and Earn", "diff": "Medium",
 "tags": ["1-D DP", "Reduction to House Robber"], "tech": "Taking value v forbids v − 1 and v + 1: House Robber over values",
 "problem": ["Pick nums[i] to earn its value; every element equal to nums[i] − 1 or nums[i] + 1 is then deleted. Repeat as long as you like. Return the maximum points.",
             "If you take one copy of v you might as well take all of them (v · count). Taking v rules out v − 1 and v + 1, exactly like neighbouring houses. So group by value and run House Robber over the values in order."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁴; 1 ≤ nums[i] ≤ 10⁴."],
 "example": "[3, 4, 2] → 6\n[2, 2, 3, 3, 3, 4] → 9",
 "example_note": "Second: take all three 3s; the 2s and the 4 are deleted.",
 "approaches": [
  {"title": "Points per value + House Robber", "time": "O(n + max)", "space": "O(max)",
   "intuition": "points[v] = v · (copies of v). Values v and v + 1 are adjacent houses.",
   "steps": ["points[x] += x for each x.", "Two-variable House Robber over points."],
   "note": "The array size depends on the largest value (≤ 10⁴ here).",
   "code": """func deleteAndEarn(_ nums: [Int]) -> Int {
    var points = [Int](repeating: 0, count: nums.max()! + 1)
    for x in nums { points[x] += x }  // take every copy of x
    var prev = 0, cur = 0  // House Robber over values
    for p in points { (prev, cur) = (cur, max(cur, prev + p)) }
    return cur
}"""},
  {"title": "Sorted distinct values, take or skip", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk the distinct values in order. If v follows v − 1 directly, taking v requires skipping v − 1; after a gap, v can be taken on top of the best so far.",
   "steps": ["Count values.", "take = (v == prev + 1 ? skip : best) + v · count; skip = best.", "Answer max(take, skip)."],
   "note": "Works even when values are huge or sparse.",
   "code": """func deleteAndEarn(_ nums: [Int]) -> Int {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var take = 0, skip = 0, prev = Int.min
    for v in count.keys.sorted() {
        let gain = v * count[v]!, best = max(take, skip)
        take = (v == prev + 1 ? skip : best) + gain  // v − 1 blocks v
        skip = best
        prev = v
    }
    return max(take, skip)
}"""},
 ],
 "dry": {"intro": "[2, 2, 3, 3, 3, 4] · approach 1 (points 0 0 4 9 4)",
  "headers": ["Value", "points", "prev", "cur"],
  "rows": [["0, 1","0","0","0"],["2","4","0","4"],["3","9","4","9"],["4","4","9","max(9, 4 + 4) = 9 ✓"]],
  "hit": 3},
 "side": [["Value array", "O(n + max)", "O(max)", "Default for small values"],
          ["Sorted distinct", "O(n log n)", "O(n)", "Large or sparse values"]],
 "trigger": "Choosing x <b>removes x ± 1</b> → aggregate by value, then House Robber over the value line.",
 "edges": "All equal values · consecutive run · single element.",
 "related": "#198 House Robber · #213 House Robber II · #2320 Count Number of Ways to Place Houses",
 "recall": "points[v] = v · count; House Robber over points.",
}

DECODE = {
 "id": "decode-ways", "lc": 91, "title": "Decode Ways", "diff": "Medium",
 "tags": ["1-D DP", "Strings"], "tech": "Read one digit (1–9) or two digits (10–26)",
 "problem": ["A message of letters A–Z was encoded as 1–26. Given a digit string, return the number of ways to decode it. Leading zeros like \"06\" are not valid codes.",
             "From position i you can take one digit if it isn't 0, or two digits if they form 10 … 26. The ways from i are the ways from i + 1 plus (if the pair is valid) the ways from i + 2, another Fibonacci-style recurrence."],
 "bullets": ["1 ≤ s.length ≤ 100; the answer fits a 32-bit integer."],
 "example": "\"12\" → 2\n\"226\" → 3\n\"06\" → 0",
 "example_note": "\"226\": 2 2 6, 22 6, 2 26.",
 "approaches": [
  {"title": "Plain recursion", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "ways(i) = 0 if s[i] is 0; else ways(i + 1) plus ways(i + 2) when the two digits are ≤ 26.",
   "steps": ["i == n → 1.", "s[i] == 0 → 0.", "Add the one-digit and two-digit branches."],
   "note": "Since s[i] ≥ 1 here, the pair is automatically ≥ 10.",
   "code": """func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }  // digits
    func ways(_ i: Int) -> Int {
        if i == c.count { return 1 }
        if c[i] == 0 { return 0 }  // no code starts with 0
        var r = ways(i + 1)
        if i + 1 < c.count && c[i] * 10 + c[i + 1] <= 26 {
            r += ways(i + 2)
        }
        return r
    }
    return ways(0)
}"""},
  {"title": "Table from the right", "time": "O(n)", "space": "O(n)",
   "intuition": "dp[i] = ways to decode s[i…]. dp[n] = 1; fill right to left.",
   "steps": ["dp[n] = 1.", "c[i] ≠ 0: dp[i] = dp[i + 1] (+ dp[i + 2] if pair ≤ 26).", "Return dp[0]."],
   "note": "Same recurrence, solved once per position.",
   "code": """func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }, n = c.count
    var dp = [Int](repeating: 0, count: n + 2)
    dp[n] = 1  // the empty suffix decodes one way
    for i in stride(from: n - 1, through: 0, by: -1) where c[i] != 0 {
        dp[i] = dp[i + 1]
        if i + 1 < n && c[i] * 10 + c[i + 1] <= 26 { dp[i] += dp[i + 2] }
    }
    return dp[0]
}"""},
  {"title": "Two variables", "time": "O(n)", "space": "O(1)",
   "intuition": "keep ways from i + 1 and i + 2 only.",
   "steps": ["next = 1, next2 = 0.", "cur = 0 if c[i] == 0, else next (+ next2 if pair valid).", "(next, next2) = (cur, next)."],
   "note": "A zero resets cur to 0, which correctly kills bad splits.",
   "code": """func numDecodings(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 48 }
    var next = 1, next2 = 0  // ways from i + 1, i + 2
    for i in stride(from: c.count - 1, through: 0, by: -1) {
        var cur = 0
        if c[i] != 0 {
            cur = next
            if i + 1 < c.count && c[i] * 10 + c[i + 1] <= 26 { cur += next2 }
        }
        (next, next2) = (cur, next)
    }
    return next
}"""},
 ],
 "dry": {"intro": "\"226\" · approach 3",
  "headers": ["i", "Digit(s)", "cur", "next, next2 after"],
  "rows": [["2","6","1","1, 1"],["1","2 (26 ok)","1 + 1 = 2","2, 1"],["0","2 (22 ok)","2 + 1 = 3","3 ✓"]],
  "hit": 2},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Brute force"],
          ["Table", "O(n)", "O(n)", "Clear states"],
          ["Two variables", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Count ways to <b>split a string into valid pieces</b> of length 1 or 2 → suffix DP.",
 "edges": "Leading 0 → 0 · \"10\", \"20\" → 1 · \"30\" → 0 · long runs of 1s and 2s.",
 "related": "#639 Decode Ways II · #70 Climbing Stairs · #139 Word Break",
 "recall": "ways(i) = c[i] ≠ 0 ? ways(i + 1) + (pair ≤ 26 ? ways(i + 2) : 0) : 0.",
}

INT_BREAK = {
 "id": "integer-break", "lc": 343, "title": "Integer Break", "diff": "Medium",
 "tags": ["1-D DP", "Math"], "tech": "Split into as many 3s as possible",
 "problem": ["Break n into the sum of at least two positive integers and return the maximum possible product of those integers.",
             "DP: the best product for i comes from splitting off a first piece j and then either keeping i − j whole or breaking it further. The math shortcut: pieces of 3 are best (3 · 3 &gt; 2 · 2 · 2), with a 4 (= 2 · 2) when 1 is left over."],
 "bullets": ["2 ≤ n ≤ 58."],
 "example": "n = 2 → 1\nn = 10 → 36",
 "example_note": "10 = 3 + 3 + 4 → 36.",
 "approaches": [
  {"title": "Recursion over the first piece", "time": "exponential", "space": "O(n) stack",
   "intuition": "best(m) = max over j of max(j, best(j)) · max(m − j, best(m − j)): each part is either kept or broken further.",
   "steps": ["best(1) = 1.", "Try every split j in 1 ..&lt; m.", "Take the maximum."],
   "note": "Repeats the same sub-numbers many times.",
   "code": """func integerBreak(_ n: Int) -> Int {
    func best(_ m: Int) -> Int {  // ≥ 2 parts
        (1..<m).map { j in
            max(j, best(j)) * max(m - j, best(m - j))
        }.max() ?? 1
    }
    return best(n)
}"""},
  {"title": "Table over 1 … n", "time": "O(n²)", "space": "O(n)",
   "intuition": "dp[i] = best product for i with at least two parts. Build upward, trying split points up to i / 2.",
   "steps": ["dp[1] = 1.", "dp[i] = max over j ≤ i / 2 of max(j, dp[j]) · max(i − j, dp[i − j]).", "Return dp[n]."],
   "note": "Splits beyond i / 2 mirror earlier ones.",
   "code": """func integerBreak(_ n: Int) -> Int {
    var dp = [Int](repeating: 0, count: n + 1)
    dp[1] = 1
    for i in 2...n {
        for j in 1...i / 2 {
            dp[i] = max(dp[i], max(j, dp[j]) * max(i - j, dp[i - j]))
        }
    }
    return dp[n]
}"""},
  {"title": "As many 3s as possible", "time": "O(log n)", "space": "O(1)",
   "intuition": "any piece ≥ 5 is better split (2(k − 2) &gt; k), and 3 + 3 beats 2 + 2 + 2, so use 3s. Remainder 1 → swap a 3 + 1 for 2 + 2; remainder 2 → keep a 2.",
   "steps": ["n ≤ 3 → n − 1 (must split).", "r = 0 → 3^q; r = 1 → 3^(q − 1) · 4; r = 2 → 3^q · 2."],
   "note": "q is at most 19 here, so a simple loop power is fine.",
   "code": """func integerBreak(_ n: Int) -> Int {
    if n <= 3 { return n - 1 }  // forced to split
    let q = n / 3, r = n % 3
    func pow3(_ k: Int) -> Int { (0..<k).reduce(1) { a, _ in a * 3 } }
    if r == 0 { return pow3(q) }
    if r == 1 { return pow3(q - 1) * 4 }  // 3 + 1 → 2 + 2
    return pow3(q) * 2
}"""},
 ],
 "dry": {"intro": "n = 10 · approach 2 (dp values)",
  "headers": ["i", "Best split", "dp[i]"],
  "rows": [["2, 3, 4","1·1, 1·2, 2·2","1, 2, 4"],["5, 6","2·3, 3·3","6, 9"],["7, 8","3·4, 3·6","12, 18"],["9, 10","3·9, 4·9","27, 36 ✓"]],
  "hit": 3},
 "side": [["Recursion", "exponential", "O(n)", "Shows the choice"],
          ["Table", "O(n²)", "O(n)", "General method"],
          ["3s rule", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Maximise a product of parts summing to n → DP over split points; the math says <b>use 3s</b>.",
 "edges": "n = 2 → 1 · n = 3 → 2 · n = 4 → 4.",
 "related": "#279 Perfect Squares · #1808 Maximize Number of Nice Divisors · #2178 Maximum Split of Positive Even Integers",
 "recall": "n ≤ 3 → n − 1; else 3s, with remainder 1 → a 4, remainder 2 → a 2.",
}

DIV_THREE = {
 "id": "greatest-sum-divisible-three", "lc": 1262, "title": "Greatest Sum Divisible by Three", "diff": "Medium",
 "tags": ["DP on remainders", "Greedy"], "tech": "Track the best sum for each remainder 0, 1, 2",
 "problem": ["Return the maximum possible sum of a subset of nums that is divisible by 3.",
             "Only the remainder mod 3 matters for divisibility. Keep the best sum achievable with remainder 0, 1 and 2; each number either joins a sum (shifting its remainder) or not. Alternatively, take everything and remove the smallest amount that fixes the remainder."],
 "bullets": ["1 ≤ n ≤ 4 · 10⁴; 1 ≤ nums[i] ≤ 10⁴."],
 "example": "[3, 6, 5, 1, 8] → 18\n[4] → 0\n[1, 2, 3, 4, 4] → 12",
 "example_note": "First: total 23 has remainder 2; drop the 5.",
 "approaches": [
  {"title": "Try every subset", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "include or exclude each number; keep the best total divisible by 3.",
   "steps": ["go(i, sum): at the end, check sum % 3.", "Branch: with and without nums[i]."],
   "note": "Only for checking small cases.",
   "code": """func maxSumDivThree(_ nums: [Int]) -> Int {
    var best = 0
    func go(_ i: Int, _ sum: Int) {
        if i == nums.count {
            if sum % 3 == 0 { best = max(best, sum) }
            return
        }
        go(i + 1, sum + nums[i]); go(i + 1, sum)
    }
    go(0, 0)
    return best
}"""},
  {"title": "DP over the three remainders", "time": "O(n)", "space": "O(1)",
   "intuition": "dp[r] = best sum so far with remainder r (Int.min if impossible). Adding x moves each state r to (r + x) % 3.",
   "steps": ["dp = [0, −∞, −∞].", "next = dp; next[(r + x) % 3] = max(…, dp[r] + x).", "Return dp[0]."],
   "note": "Copying dp first stops x from being used twice.",
   "code": """func maxSumDivThree(_ nums: [Int]) -> Int {
    var dp = [0, Int.min, Int.min]  // best sum per remainder
    for x in nums {
        var next = dp
        for r in 0..<3 where dp[r] != .min {
            next[(r + x) % 3] = max(next[(r + x) % 3], dp[r] + x)
        }
        dp = next
    }
    return dp[0]
}"""},
  {"title": "Take all, remove the cheapest fix", "time": "O(n log n)", "space": "O(n)",
   "intuition": "remainder 1 is fixed by removing one number ≡ 1 or two numbers ≡ 2 (and vice versa for remainder 2). Remove the cheaper option.",
   "steps": ["total % 3 == 0 → total.", "Remainder 1: min(smallest ≡1, two smallest ≡2).", "Remainder 2: min(smallest ≡2, two smallest ≡1)."],
   "note": "Tracking the two smallest of each class would make it O(n).",
   "code": """func maxSumDivThree(_ nums: [Int]) -> Int {
    let total = nums.reduce(0, +)
    if total % 3 == 0 { return total }
    let one = nums.filter { $0 % 3 == 1 }.sorted()
    let two = nums.filter { $0 % 3 == 2 }.sorted()
    let (single, pair) = total % 3 == 1 ? (one, two) : (two, one)
    var drop = Int.max  // smallest amount to remove
    if single.count >= 1 { drop = single[0] }
    if pair.count >= 2 { drop = min(drop, pair[0] + pair[1]) }
    return drop == .max ? 0 : total - drop
}"""},
 ],
 "dry": {"intro": "[3, 6, 5, 1, 8] · approach 2 (−∞ shown as ·)",
  "headers": ["x", "dp[0]", "dp[1]", "dp[2]"],
  "rows": [["start","0","·","·"],["3, 6","9","·","·"],["5","9","·","14"],["1","15","10","14"],["8","18","22","23 → 18 ✓"]],
  "hit": 4},
 "side": [["All subsets", "O(2ⁿ)", "O(n)", "Brute force"],
          ["Remainder DP", "O(n)", "O(1)", "Default answer"],
          ["Remove cheapest", "O(n log n)", "O(n)", "Greedy view"]],
 "trigger": "Best subset sum with a <b>modulo</b> condition → DP with one state per remainder.",
 "edges": "No valid subset → 0 · all multiples of 3 · one number.",
 "related": "#416 Partition Equal Subset Sum · #974 Subarray Sums Divisible by K · #1590 Make Sum Divisible by P",
 "recall": "dp[3]; next[(r + x) % 3] = max(…, dp[r] + x); answer dp[0].",
}

FROG = {
 "id": "frog-jump", "lc": 403, "title": "Frog Jump", "diff": "Hard",
 "tags": ["DP on (stone, last jump)", "Hash map"], "tech": "State = where you are and how far you last jumped",
 "problem": ["stones lists positions in increasing order, starting at 0. The first jump must be 1; after a jump of k the next must be k − 1, k or k + 1, forward only, landing on a stone. Can the frog reach the last stone?",
             "Position alone isn't enough: the allowed next jumps depend on the last jump. So the state is (stone, last jump). Either search those states with memoisation, or record for every stone the set of jump sizes that can land on it."],
 "bullets": ["2 ≤ n ≤ 2000; positions up to 2³¹ − 1; stones[0] = 0."],
 "example": "[0, 1, 3, 5, 6, 8, 12, 17] → true\n[0, 1, 2, 3, 4, 8, 9, 11] → false",
 "example_note": "First: jumps 1, 2, 2, 3, 4, 5.",
 "approaches": [
  {"title": "Memoised DFS on (stone, jump)", "time": "O(n²)", "space": "O(n²)",
   "intuition": "from stone i with last jump k, try k − 1, k, k + 1 to stones that exist. Cache failures and successes per state.",
   "steps": ["at[position] = index.", "go(i, k): last stone → true; cached → return.", "Try each positive j landing on a stone."],
   "note": "k never exceeds n, so i · 2001 + k is a unique key.",
   "code": """func canCross(_ stones: [Int]) -> Bool {
    let at = Dictionary(uniqueKeysWithValues:
                        stones.enumerated().map { ($1, $0) })
    var memo: [Int: Bool] = [:]
    func go(_ i: Int, _ k: Int) -> Bool {  // on stone i, last jump k
        if i == stones.count - 1 { return true }
        let key = i * 2001 + k
        if let v = memo[key] { return v }
        var ok = false
        for j in [k - 1, k, k + 1] where j > 0 && !ok {
            if let next = at[stones[i] + j] { ok = go(next, j) }
        }
        memo[key] = ok
        return ok
    }
    return go(0, 0)  // from 0, only j = 1 is possible
}"""},
  {"title": "Jump sizes that reach each stone", "time": "O(n²)", "space": "O(n²)",
   "intuition": "jumps[s] = set of jump lengths that land on stone s. Process stones in order; from each, every k extends to k − 1, k, k + 1 if a stone is there.",
   "steps": ["jumps[0] = {0}.", "For s in order, k in jumps[s], j in k − 1…k + 1 (j &gt; 0): add j to jumps[s + j].", "Last stone's set non-empty → true."],
   "note": "Stones are processed left to right, so every set is complete before it's used.",
   "code": """func canCross(_ stones: [Int]) -> Bool {
    var jumps: [Int: Set<Int>] = [:]  // stone → jumps landing on it
    for s in stones { jumps[s] = [] }
    jumps[0] = [0]
    for s in stones {
        for k in jumps[s]! {
            for j in [k - 1, k, k + 1] where j > 0 && jumps[s + j] != nil {
                jumps[s + j]!.insert(j)
            }
        }
    }
    return !jumps[stones.last!]!.isEmpty
}"""},
 ],
 "dry": {"intro": "[0, 1, 3, 5, 6, 8, 12, 17] · approach 2",
  "headers": ["Stone", "Jumps landing here"],
  "rows": [["0","{0}"],["1","{1}"],["3, 5","{2}, {2}"],["6","{1, 3}"],["8","{2, 3}"],["12","{4}"],["17","{5} → true ✓"]],
  "hit": 6},
 "side": [["Memo DFS", "O(n²)", "O(n²)", "Stops early on success"],
          ["Sets per stone", "O(n²)", "O(n²)", "Default answer"]],
 "trigger": "Moves depend on the <b>previous move</b> → put it in the state: (position, last step).",
 "edges": "stones[1] ≠ 1 → false · two stones [0, 1] → true · big gaps.",
 "related": "#55 Jump Game · #1340 Jump Game V · #1871 Jump Game VII",
 "recall": "jumps[stone] = set; from k try k − 1, k, k + 1 onto existing stones.",
}

PAINT3 = {
 "id": "paint-n-by-3-grid", "lc": 1411, "title": "Number of Ways to Paint N × 3 Grid", "diff": "Hard",
 "tags": ["DP over row patterns", "Counting"], "tech": "Two row shapes: ABA and ABC",
 "problem": ["Paint an n × 3 grid with three colours so that no two adjacent cells (horizontally or vertically) share a colour. Return the number of ways modulo 10⁹ + 7.",
             "A valid row is one of 12 colourings. DP over rows: ways for each row pattern = sum over compatible patterns of the row above. Better still, the 12 patterns split into 6 of shape ABA and 6 of shape ABC, and the transition counts between shapes are fixed."],
 "bullets": ["1 ≤ n ≤ 5000."],
 "example": "n = 1 → 12\nn = 2 → 54\nn = 5000 → 30228214",
 "example_note": "Each row is ABA-type (like 1 2 1) or ABC-type (like 1 2 3).",
 "approaches": [
  {"title": "DP over the 12 row patterns", "time": "O(n · 144)", "space": "O(144)",
   "intuition": "list the 12 valid rows and which pairs can stack (no column repeats). ways[i] for the next row = sum of ways[j] over compatible j.",
   "steps": ["Build patterns and a 12 × 12 fits table.", "ways = all 1s for the first row.", "n − 1 times: ways[i] = Σ ways[j] where fits[j][i]."],
   "note": "Generalises to other widths (with more patterns).",
   "code": """func numOfWays(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var pats: [[Int]] = []  // the 12 valid rows
    for a in 0..<3 {
        for b in 0..<3 where b != a {
            for c in 0..<3 where c != b { pats.append([a, b, c]) }
        }
    }
    let fits = pats.map { p in
        pats.map { q in (0..<3).allSatisfy { p[$0] != q[$0] } }
    }
    var ways = [Int](repeating: 1, count: 12)
    for _ in 1..<n {
        ways = (0..<12).map { i in
            (0..<12).filter { fits[$0][i] }
                .reduce(0) { ($0 + ways[$1]) % mod }
        }
    }
    return ways.reduce(0) { ($0 + $1) % mod }
}"""},
  {"title": "Two counters: ABA and ABC rows", "time": "O(n)", "space": "O(1)",
   "intuition": "below an ABA row fit 3 ABA and 2 ABC rows; below an ABC row fit 2 ABA and 2 ABC rows. So aba′ = 3·aba + 2·abc and abc′ = 2·aba + 2·abc.",
   "steps": ["aba = abc = 6 for the first row.", "n − 1 times apply the recurrence mod 10⁹ + 7.", "Return aba + abc."],
   "note": "The counts can be checked by listing the 12 patterns once.",
   "code": """func numOfWays(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var aba = 6, abc = 6  // rows like 0 1 0 / like 0 1 2
    for _ in 1..<n {
        (aba, abc) = ((3 * aba + 2 * abc) % mod,
                      (2 * aba + 2 * abc) % mod)
    }
    return (aba + abc) % mod
}"""},
 ],
 "dry": {"intro": "approach 2",
  "headers": ["Row", "aba", "abc", "Total"],
  "rows": [["1","6","6","12"],["2","3·6 + 2·6 = 30","2·6 + 2·6 = 24","54"],["3","3·30 + 2·24 = 138","2·30 + 2·24 = 108","246 ✓"]],
  "hit": 2},
 "side": [["12 patterns", "O(144 · n)", "O(144)", "Any width"],
          ["ABA / ABC", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Count colourings of a narrow grid row by row → <b>DP over row patterns</b>; group equivalent patterns.",
 "edges": "n = 1 → 12 · reduce mod at every step · large n.",
 "related": "#1931 Painting a Grid With Three Different Colors · #276 Paint Fence · #256 Paint House",
 "recall": "aba′ = 3aba + 2abc, abc′ = 2aba + 2abc; start 6, 6.",
}

JUMP6 = {
 "id": "jump-game-vi", "lc": 1696, "title": "Jump Game VI", "diff": "Medium",
 "tags": ["DP", "Monotonic deque", "Sliding window max"], "tech": "dp[i] = nums[i] + max of the last k dp values",
 "problem": ["Start at index 0; from i you may jump 1 … k steps forward. Your score is the sum of the values you land on (including both ends). Return the maximum score at the last index.",
             "dp[i] = nums[i] + max(dp[i − k … i − 1]). The work is the window maximum. A heap gives it in log time; a deque of indices with decreasing dp gives it in O(1) amortised, exactly like Sliding Window Maximum."],
 "bullets": ["1 ≤ n, k ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."],
 "example": "[1, -1, -2, 4, -7, 3], k = 2 → 7\n[10, -5, -2, 4, 0, 3], k = 3 → 17",
 "example_note": "First: 1 → −1 → 4 → 3.",
 "approaches": [
  {"title": "Scan the window for each i", "time": "O(n · k)", "space": "O(n)",
   "intuition": "compute the window maximum directly every time.",
   "steps": ["dp = nums.", "dp[i] = nums[i] + max(dp[max(0, i − k) ..&lt; i]).", "Return the last dp."],
   "note": "10¹⁰ steps in the worst case.",
   "code": """func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums
    for i in 1..<nums.count {
        dp[i] = nums[i] + dp[max(0, i - k)..<i].max()!
    }
    return dp.last!
}"""},
  {"title": "Max-heap of (score, index)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the heap top is the best earlier score; discard tops whose index has slid out of the window.",
   "steps": ["Push (nums[0], 0).", "Pop tops with index &lt; i − k.", "score = nums[i] + top; push it."],
   "note": "Lazy removal: out-of-window entries are only dropped when they surface.",
   "code": """func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }  // (score, index)
    h.push((nums[0], 0))
    var score = nums[0]
    for i in 1..<nums.count {
        while h.top!.1 < i - k { h.pop() }  // too far back
        score = nums[i] + h.top!.0
        h.push((score, i))
    }
    return score
}"""},
  {"title": "Monotonic deque", "time": "O(n)", "space": "O(k)",
   "intuition": "keep indices whose dp values decrease from front to back. The front is the window maximum; a new dp value removes smaller ones from the back because they can never be the max again.",
   "steps": ["Front index &lt; i − k → drop it.", "dp[i] = nums[i] + dp[front].", "Pop back while dp[back] ≤ dp[i]; push i."],
   "note": "Array + head index works as a deque: front pops move head, back pops use removeLast.",
   "code": """func maxResult(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums, dq = [0], head = 0  // dq: dp decreasing
    for i in 1..<nums.count {
        if dq[head] < i - k { head += 1 }  // front left the window
        dp[i] = nums[i] + dp[dq[head]]
        while dq.count > head && dp[dq.last!] <= dp[i] {
            dq.removeLast()  // dominated by i
        }
        dq.append(i)
    }
    return dp.last!
}"""},
 ],
 "dry": {"intro": "[1, -1, -2, 4, -7, 3], k = 2 · approach 3",
  "headers": ["i", "dp[i]", "Deque (indices) after"],
  "rows": [["0","1","0"],["1","−1 + 1 = 0","0 1"],["2","−2 + 1 = −1","0 1 2"],["3","4 + 0 = 4","3"],["4","−7 + 4 = −3","3 4"],["5","3 + 4 = 7","5 → 7 ✓"]],
  "hit": 5},
 "side": [["Window scan", "O(n · k)", "O(n)", "Brute force"],
          ["Max-heap", "O(n log n)", "O(n)", "Simple to write"],
          ["Monotonic deque", "O(n)", "O(k)", "Default answer"]],
 "trigger": "dp[i] uses the <b>max (or min) of a sliding window</b> of earlier dp → monotonic deque.",
 "edges": "n = 1 → nums[0] · k ≥ n · all negative values (you still must land on the end).",
 "related": "#1425 Constrained Subsequence Sum · #239 Sliding Window Maximum · #1871 Jump Game VII",
 "recall": "drop expired front; dp = nums[i] + dp[front]; pop back ≤ dp[i]; push i.",
}

CONSTRAINED = {
 "id": "constrained-subsequence-sum", "lc": 1425, "title": "Constrained Subsequence Sum", "diff": "Hard",
 "tags": ["DP", "Monotonic deque"], "tech": "dp[i] = nums[i] + max(0, best dp in the last k)",
 "problem": ["Return the maximum sum of a non-empty subsequence where every two consecutive chosen indices are at most k apart.",
             "dp[i] = best sum of a valid subsequence ending at i = nums[i] plus the best dp among the previous k, or nothing if that best is negative (start fresh). The answer is the maximum dp. As in Jump Game VI, the window maximum comes from a monotonic deque."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."],
 "example": "[10, 2, -10, 5, 20], k = 2 → 37\n[-1, -2, -3], k = 1 → -1\n[10, -2, -10, -5, 20], k = 2 → 23",
 "example_note": "First: 10 + 2 + 5 + 20 (skipping −10 is a gap of 2).",
 "approaches": [
  {"title": "Scan the window for each i", "time": "O(n · k)", "space": "O(n)",
   "intuition": "look back up to k positions for the best dp; add it only if positive.",
   "steps": ["best = max(dp[i − k …&lt; i]) or 0.", "dp[i] = nums[i] + max(0, best).", "Return max(dp)."],
   "note": "Clear, but quadratic for large k.",
   "code": """func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums
    for i in nums.indices {
        let best = dp[max(0, i - k)..<i].max() ?? 0
        dp[i] = nums[i] + max(0, best)  // extend, or start fresh
    }
    return dp.max()!
}"""},
  {"title": "Max-heap of (dp, index)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the heap top (after dropping expired indices) is the best dp in the window.",
   "steps": ["Pop tops with index &lt; i − k.", "v = nums[i] + max(0, top or 0).", "best = max(best, v); push (v, i)."],
   "note": "Same lazy deletion as Jump Game VI.",
   "code": """func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }  // (dp, index)
    var best = Int.min
    for (i, x) in nums.enumerated() {
        while let t = h.top, t.1 < i - k { h.pop() }
        let v = x + max(0, h.top?.0 ?? 0)
        best = max(best, v)
        h.push((v, i))
    }
    return best
}"""},
  {"title": "Monotonic deque", "time": "O(n)", "space": "O(k)",
   "intuition": "indices with decreasing dp; the front is the window maximum. Drop the front when it expires, pop dominated values from the back.",
   "steps": ["Front expired → drop.", "dp[i] = nums[i] + max(0, dp[front]).", "Pop back ≤ dp[i]; push i; track the best."],
   "note": "An empty deque only happens at i = 0.",
   "code": """func constrainedSubsetSum(_ nums: [Int], _ k: Int) -> Int {
    var dp = nums, dq: [Int] = [], head = 0, best = Int.min
    for i in nums.indices {
        if head < dq.count && dq[head] < i - k { head += 1 }
        let window = head < dq.count ? dp[dq[head]] : 0
        dp[i] = nums[i] + max(0, window)
        best = max(best, dp[i])
        while dq.count > head && dp[dq.last!] <= dp[i] {
            dq.removeLast()
        }
        dq.append(i)
    }
    return best
}"""},
 ],
 "dry": {"intro": "[10, 2, -10, 5, 20], k = 2 · approach 3",
  "headers": ["i", "Window max", "dp[i]", "Deque after"],
  "rows": [["0","none","10","0"],["1","10","12","1"],["2","12","2","1 2"],["3","12","17","3"],["4","17","37","4 → 37 ✓"]],
  "hit": 4},
 "side": [["Window scan", "O(n · k)", "O(n)", "Brute force"],
          ["Max-heap", "O(n log n)", "O(n)", "Simple"],
          ["Monotonic deque", "O(n)", "O(k)", "Default answer"]],
 "trigger": "Best subsequence with <b>gaps at most k</b> → dp + window max via deque; add max(0, …) to allow fresh starts.",
 "edges": "All negative → the largest single value · k = 1 → Kadane-like · k ≥ n.",
 "related": "#1696 Jump Game VI · #53 Maximum Subarray · #239 Sliding Window Maximum",
 "recall": "dp[i] = nums[i] + max(0, deque front); keep the deque decreasing.",
}

LINEAR = [FIB, CLIMB, MIN_COST_STAIRS, ROBBER, ROBBER2, DELETE_EARN, DECODE]
MORE = [INT_BREAK, DIV_THREE, FROG, PAINT3]
DEQUE = [JUMP6, CONSTRAINED]

TOPIC = {
    "num": "26",
    "name": "DP Foundations and 1-D DP",
    "slug": "dp1",
    "lead": "Dynamic programming applies when a problem splits into <b>overlapping subproblems</b> whose answers combine into the full answer. Write the recurrence first (what does state i depend on?), then remove the repeated work: <b>memoise</b> the recursion (top-down), or fill a <b>table</b> in dependency order (bottom-up). When each state only looks back a fixed distance, keep just those few values. When it looks back over a <b>window</b>, a monotonic deque supplies the window's best in O(1). <code>Heap&lt;T&gt;</code> is the struct from topic 19.",
    "subtopics": [
        {"name": "Linear Recurrences",
         "spot": "state i depends on a fixed number of earlier states: ways to climb, take or skip, decode one or two characters.",
         "move": "write dp[i] from dp[i − 1], dp[i − 2]; fill left to right; keep only the last two values.",
         "template": """var prev = base0, cur = base1
for x in input {
    let next = combine(prev, cur, x)
    (prev, cur) = (cur, next)
}
return cur""",
         "ids": [p["id"] for p in LINEAR]},
        {"name": "More 1-D DP",
         "spot": "the state needs a little more than an index: a remainder, the last jump, the current row's pattern, or a split point.",
         "move": "add that extra piece to the state (dp[r], dp[stone][jump], counts per pattern) and transition from the previous layer.",
         "template": """var dp = initialStates
for x in input {
    var next = dp  // read old, write new
    for s in states {
        next[move(s, x)] = best(
            next[move(s, x)], dp[s] + x)
    }
    dp = next
}""",
         "ids": [p["id"] for p in MORE]},
        {"name": "Optimizing Transitions with a Deque",
         "spot": "dp[i] needs the max (or min) of dp over the last k indices.",
         "move": "keep a deque of indices with decreasing dp values: drop the front when it leaves the window, pop smaller values from the back before pushing i.",
         "template": """if dq[head] < i - k { head += 1 }
dp[i] = nums[i] + dp[dq[head]]
while dq.count > head,
      dp[dq.last!] <= dp[i] {
    dq.removeLast()
}
dq.append(i)""",
         "ids": [p["id"] for p in DEQUE]},
    ],
}

PROBLEMS = LINEAR + MORE + DEQUE
