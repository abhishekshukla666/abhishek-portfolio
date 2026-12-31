# Topic 27 · Knapsack (AlgoMaster AM-600, sub-topic layout). 9 problems.
# Tested in /home/claude/tests/ks_ports.py.

PARTITION = {
 "id": "partition-equal-subset-sum", "lc": 416, "title": "Partition Equal Subset Sum", "diff": "Medium",
 "tags": ["0/1 knapsack", "Subset sum"], "tech": "Can some subset reach total / 2?",
 "problem": ["Return true if nums can be split into two subsets with equal sums.",
             "Two equal halves means each half is total / 2. So the question is just: can some subset of nums sum to total / 2? That's subset sum, the simplest 0/1 knapsack: each number is used at most once, and dp[j] records whether sum j is reachable."],
 "bullets": ["1 ≤ n ≤ 200; 1 ≤ nums[i] ≤ 100."],
 "example": "[1, 5, 11, 5] → true\n[1, 2, 3, 5] → false",
 "example_note": "First: {1, 5, 5} and {11}.",
 "approaches": [
  {"title": "Memoised take or skip", "time": "O(n · target)", "space": "O(n · target)",
   "intuition": "f(i, t) = can items i… make exactly t? Either take nums[i] (t shrinks) or skip it.",
   "steps": ["Odd total → false.", "f(i, 0) = true; out of items or t &lt; 0 → false.", "Memoise on (i, t)."],
   "note": "The key i · (t + 1) + t packs both into one Int.",
   "code": """func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ t: Int) -> Bool {  // items i…, need t
        if t == 0 { return true }
        if i == nums.count || t < 0 { return false }
        let key = i * 20_001 + t
        if let v = memo[key] { return v }
        let v = f(i + 1, t - nums[i]) || f(i + 1, t)
        memo[key] = v
        return v
    }
    return f(0, total / 2)
}"""},
  {"title": "2-D table: items × sums", "time": "O(n · target)", "space": "O(n · target)",
   "intuition": "dp[i][j] = can the first i items make sum j? Row i copies row i − 1 (skip) and ORs in dp[i − 1][j − x] (take).",
   "steps": ["dp[0][0] = true.", "dp[i][j] = dp[i − 1][j] || dp[i − 1][j − x].", "Return dp[n][target]."],
   "note": "The classic picture of 0/1 knapsack.",
   "code": """func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    let t = total / 2, n = nums.count
    let row = [Bool](repeating: false, count: t + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    dp[0][0] = true
    for i in 1...n {
        let x = nums[i - 1]
        for j in 0...t {
            dp[i][j] = dp[i - 1][j] || (j >= x && dp[i - 1][j - x])
        }
    }
    return dp[n][t]
}"""},
  {"title": "1-D array, sums backwards", "time": "O(n · target)", "space": "O(target)",
   "intuition": "keep one row. Walking j from high to low means dp[j − x] still holds the previous row's value, so each number is used once.",
   "steps": ["dp[0] = true.", "For each x: for j from target down to x, dp[j] = dp[j] || dp[j − x].", "Return dp[target]."],
   "note": "Backwards = 0/1 (each item once). Forwards would be unbounded.",
   "code": """func canPartition(_ nums: [Int]) -> Bool {
    let total = nums.reduce(0, +)
    if total % 2 == 1 { return false }
    let t = total / 2
    var dp = [Bool](repeating: false, count: t + 1)
    dp[0] = true  // the empty subset
    for x in nums where x <= t {
        for j in stride(from: t, through: x, by: -1) where dp[j - x] {
            dp[j] = true  // backwards: x used once
        }
    }
    return dp[t]
}"""},
 ],
 "dry": {"intro": "[1, 5, 11, 5], target 11 · approach 3 (reachable sums)",
  "headers": ["x", "Reachable sums after x"],
  "rows": [["start","0"],["1","0 1"],["5","0 1 5 6"],["11","0 1 5 6 11 ✓"],["5","0 1 5 6 10 11"]],
  "hit": 3},
 "side": [["Memo", "O(n·t)", "O(n·t)", "From the recursion"],
          ["2-D table", "O(n·t)", "O(n·t)", "Easy to trace"],
          ["1-D backwards", "O(n·t)", "O(t)", "Default answer"]],
 "trigger": "Split into two equal parts / reach an exact sum using <b>each item once</b> → boolean 0/1 knapsack, iterate sums backwards.",
 "edges": "Odd total → false · one element → false · an element bigger than half → false.",
 "related": "#494 Target Sum · #1049 Last Stone Weight II · #698 Partition to K Equal Sum Subsets",
 "recall": "target = total / 2; dp[0] = true; for x, j from t down to x: dp[j] |= dp[j − x].",
}

TARGET_SUM = {
 "id": "target-sum", "lc": 494, "title": "Target Sum", "diff": "Medium",
 "tags": ["0/1 knapsack", "Counting"], "tech": "P − N = target and P + N = total → P = (total + target) / 2",
 "problem": ["Put + or − in front of every number in nums. Return how many sign choices make the expression equal target.",
             "Call the plus-group P and the minus-group N. Then P − N = target and P + N = total, so P = (total + target) / 2. The problem becomes: how many subsets sum to that P? A counting 0/1 knapsack."],
 "bullets": ["1 ≤ n ≤ 20; 0 ≤ nums[i] ≤ 1000; sum ≤ 1000; −1000 ≤ target ≤ 1000."],
 "example": "[1, 1, 1, 1, 1], target 3 → 5\n[1], target 1 → 1",
 "example_note": "First: one of the five 1s gets the minus sign.",
 "approaches": [
  {"title": "Try every sign", "time": "O(2ⁿ)", "space": "O(n) stack",
   "intuition": "at each index add or subtract the number; count the paths ending at target.",
   "steps": ["go(i, sum): at the end, 1 if sum == target.", "Return go(i + 1, sum + x) + go(i + 1, sum − x)."],
   "note": "n ≤ 20 makes this about a million calls.",
   "code": """func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    func go(_ i: Int, _ sum: Int) -> Int {
        if i == nums.count { return sum == target ? 1 : 0 }
        return go(i + 1, sum + nums[i]) + go(i + 1, sum - nums[i])
    }
    return go(0, 0)
}"""},
  {"title": "Memo on (index, running sum)", "time": "O(n · total)", "space": "O(n · total)",
   "intuition": "the running sum ranges over −total … total, so (i, sum) states are few; cache them.",
   "steps": ["Key = (i, sum) packed into one Int.", "Same recursion, cached."],
   "note": "Handles zeros naturally (both signs count).",
   "code": """func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    var memo: [Int: Int] = [:]
    func go(_ i: Int, _ sum: Int) -> Int {
        if i == nums.count { return sum == target ? 1 : 0 }
        let key = i * 4001 + sum + 2000  // sum in -2000...2000
        if let v = memo[key] { return v }
        let v = go(i + 1, sum + nums[i]) + go(i + 1, sum - nums[i])
        memo[key] = v
        return v
    }
    return go(0, 0)
}"""},
  {"title": "Count subsets summing to P", "time": "O(n · P)", "space": "O(P)",
   "intuition": "P = (total + target) / 2 must be a whole number and |target| ≤ total. Then count subsets with sum P using a backwards 1-D table.",
   "steps": ["Check |target| ≤ total and parity.", "dp[0] = 1.", "For x, j from P down to x: dp[j] += dp[j − x]."],
   "note": "A 0 doubles every count, matching its two signs.",
   "code": """func findTargetSumWays(_ nums: [Int], _ target: Int) -> Int {
    let total = nums.reduce(0, +)
    if abs(target) > total || (total + target) % 2 != 0 {
        return 0
    }
    let p = (total + target) / 2  // sum of the + group
    var dp = [Int](repeating: 0, count: p + 1)
    dp[0] = 1
    for x in nums {
        for j in stride(from: p, through: x, by: -1) {
            dp[j] += dp[j - x]
        }
    }
    return dp[p]
}"""},
 ],
 "dry": {"intro": "[1, 1, 1, 1, 1], target 3 → P = 4 · approach 3",
  "headers": ["After", "dp[0]", "dp[1]", "dp[2]", "dp[3]", "dp[4]"],
  "rows": [["start","1","0","0","0","0"],["1st 1","1","1","0","0","0"],["2nd 1","1","2","1","0","0"],["3rd 1","1","3","3","1","0"],["4th 1","1","4","6","4","1"],["5th 1","1","5","10","10","5 ✓"]],
  "hit": 5},
 "side": [["All signs", "O(2ⁿ)", "O(n)", "n ≤ 20 only"],
          ["Memo", "O(n·total)", "O(n·total)", "Direct model"],
          ["Subset count", "O(n·P)", "O(P)", "Default answer"]],
 "trigger": "Assign <b>+ / −</b> to reach a target → turn it into \"count subsets with sum (total + target) / 2\".",
 "edges": "Parity mismatch → 0 · |target| &gt; total → 0 · zeros in nums double the count.",
 "related": "#416 Partition Equal Subset Sum · #1049 Last Stone Weight II · #282 Expression Add Operators",
 "recall": "P = (total + target) / 2; count subsets: dp[0] = 1, dp[j] += dp[j − x] backwards.",
}

STONE2 = {
 "id": "last-stone-weight-ii", "lc": 1049, "title": "Last Stone Weight II", "diff": "Medium",
 "tags": ["0/1 knapsack", "Subset sum"], "tech": "Smash results = two groups; minimise their difference",
 "problem": ["Smashing stones x ≤ y leaves y − x (or nothing if equal). Smash in any order until at most one stone is left. Return the smallest possible weight of that last stone.",
             "Every smashing order amounts to giving each stone a + or − sign, so the result is |sum(A) − sum(B)| for some split into groups A and B. Minimise it: find the reachable subset sum closest to total / 2 from below."],
 "bullets": ["1 ≤ n ≤ 30; 1 ≤ stones[i] ≤ 100."],
 "example": "[2, 7, 4, 1, 8, 1] → 1\n[31, 26, 33, 21, 40] → 5",
 "example_note": "First: {2, 4, 1, 4…} split 11 vs 12 → 1.",
 "approaches": [
  {"title": "Set of reachable signed sums", "time": "O(n · total)", "space": "O(total)",
   "intuition": "track every value Σ ±stone after each stone. The answer is the smallest absolute value.",
   "steps": ["sums = {0}.", "For each x: sums = {s + x} ∪ {s − x}.", "Return min |s|."],
   "note": "Direct model of the sign view.",
   "code": """func lastStoneWeightII(_ stones: [Int]) -> Int {
    var sums: Set<Int> = [0]
    for x in stones {
        sums = Set(sums.flatMap { [$0 + x, $0 - x] })
    }
    return sums.map(abs).min()!
}"""},
  {"title": "Best subset sum ≤ total / 2", "time": "O(n · total)", "space": "O(total)",
   "intuition": "if one group sums to s ≤ total / 2, the result is total − 2s. Make s as large as possible: boolean 0/1 knapsack up to half.",
   "steps": ["half = total / 2; dp[0] = true.", "Backwards fill for each stone.", "Largest reachable s → total − 2s."],
   "note": "Same table as Partition Equal Subset Sum.",
   "code": """func lastStoneWeightII(_ stones: [Int]) -> Int {
    let total = stones.reduce(0, +), half = total / 2
    var dp = [Bool](repeating: false, count: half + 1)
    dp[0] = true
    for x in stones where x <= half {
        for j in stride(from: half, through: x, by: -1) {
            dp[j] = dp[j] || dp[j - x]
        }
    }
    let s = (0...half).last { dp[$0] }!  // largest sum ≤ half
    return total - 2 * s
}"""},
 ],
 "dry": {"intro": "[2, 7, 4, 1, 8, 1], total 23, half 11 · approach 2",
  "headers": ["After", "Reachable sums ≤ 11"],
  "rows": [["2","0 2"],["7","0 2 7 9"],["4","0 2 4 6 7 9 11"],["1, 8, 1","… 11 still the largest"],["answer","23 − 2 · 11 = 1 ✓"]],
  "hit": 4},
 "side": [["Signed sums set", "O(n·total)", "O(total)", "Direct model"],
          ["Subset ≤ half", "O(n·total)", "O(total)", "Default answer"]],
 "trigger": "Repeated pairwise subtraction / <b>minimum difference</b> of two groups → subset sum closest to half.",
 "edges": "One stone → itself · all equal pairs → 0 · odd total → at least 1.",
 "related": "#416 Partition Equal Subset Sum · #494 Target Sum · #1046 Last Stone Weight",
 "recall": "best s ≤ total / 2 reachable; answer total − 2s.",
}

ONES_ZEROES = {
 "id": "ones-and-zeroes", "lc": 474, "title": "Ones and Zeroes", "diff": "Medium",
 "tags": ["0/1 knapsack", "Two capacities"], "tech": "Knapsack with two budgets: zeros ≤ m, ones ≤ n",
 "problem": ["Given binary strings, return the size of the largest subset with at most m zeros and at most n ones in total.",
             "Each string is an item with two weights (its zeros and its ones) and value 1. That's a 0/1 knapsack with two capacities: dp[i][j] = most strings using at most i zeros and j ones, both loops running backwards."],
 "bullets": ["1 ≤ strs.length ≤ 600; length ≤ 100; 1 ≤ m, n ≤ 100."],
 "example": "[\"10\", \"0001\", \"111001\", \"1\", \"0\"]\nm = 5, n = 3 → 4\n[\"10\", \"0\", \"1\"], m = 1, n = 1 → 2",
 "example_note": "First: \"10\", \"0001\", \"1\", \"0\" use 5 zeros, 3 ones.",
 "approaches": [
  {"title": "Memoised take or skip", "time": "O(k · m · n)", "space": "O(k · m · n)",
   "intuition": "f(i, zeros left, ones left) = best count from strings i…: skip, or take if it fits.",
   "steps": ["Count zeros and ones per string once.", "Recurse with both budgets.", "Memoise on the triple."],
   "note": "k = number of strings.",
   "code": """func findMaxForm(_ strs: [String], _ m: Int, _ n: Int) -> Int {
    let cnt = strs.map { s in
        (s.filter { $0 == "0" }.count, s.filter { $0 == "1" }.count)
    }
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ m: Int, _ n: Int) -> Int {
        if i == cnt.count { return 0 }
        let key = (i * 101 + m) * 101 + n
        if let v = memo[key] { return v }
        var best = f(i + 1, m, n)  // skip
        let (z, o) = cnt[i]
        if z <= m && o <= n { best = max(best, 1 + f(i + 1, m - z, n - o)) }
        memo[key] = best
        return best
    }
    return f(0, m, n)
}"""},
  {"title": "2-D table over both budgets", "time": "O(k · m · n)", "space": "O(m · n)",
   "intuition": "the 1-D knapsack trick in two dimensions: for each string, sweep both budgets from high to low so it's counted once.",
   "steps": ["dp[i][j] = 0.", "For each string (z, o): for i from m down to z, j from n down to o: dp[i][j] = max(dp[i][j], dp[i − z][j − o] + 1).", "Return dp[m][n]."],
   "note": "Both loops backwards: each string at most once.",
   "code": """func findMaxForm(_ strs: [String], _ m: Int, _ n: Int) -> Int {
    let row = [Int](repeating: 0, count: n + 1)
    var dp = [[Int]](repeating: row, count: m + 1)
    for s in strs {
        let z = s.filter { $0 == "0" }.count, o = s.count - z
        if z > m || o > n { continue }
        for i in stride(from: m, through: z, by: -1) {
            for j in stride(from: n, through: o, by: -1) {
                dp[i][j] = max(dp[i][j], dp[i - z][j - o] + 1)
            }
        }
    }
    return dp[m][n]
}"""},
 ],
 "dry": {"intro": "[\"10\", \"0\", \"1\"], m = 1, n = 1 · approach 2 (dp[zeros][ones])",
  "headers": ["After", "dp[0][1]", "dp[1][0]", "dp[1][1]"],
  "rows": [["\"10\" (1, 1)","0","0","1"],["\"0\" (1, 0)","0","1","1"],["\"1\" (0, 1)","1","1","max(1, dp[1][0] + 1) = 2 ✓"]],
  "hit": 2},
 "side": [["Memo", "O(k·m·n)", "O(k·m·n)", "From the recursion"],
          ["2-D backwards", "O(k·m·n)", "O(m·n)", "Default answer"]],
 "trigger": "Pick items under <b>two</b> resource limits → knapsack with a 2-D capacity, both loops backwards.",
 "edges": "Strings that don't fit alone are skipped · m or n = 0 · duplicate strings.",
 "related": "#416 Partition Equal Subset Sum · #879 Profitable Schemes · #2585 Number of Ways to Earn Points",
 "recall": "per string (z, o): for i ↓, j ↓: dp[i][j] = max(dp[i][j], dp[i − z][j − o] + 1).",
}

SCHEMES = {
 "id": "profitable-schemes", "lc": 879, "title": "Profitable Schemes", "diff": "Hard",
 "tags": ["0/1 knapsack", "Counting", "Capped dimension"], "tech": "Count by (members used, profit capped at minProfit)",
 "problem": ["Crime i needs group[i] members and earns profit[i]; a member can join only one crime. Count the subsets of crimes using at most n members with total profit at least minProfit, modulo 10⁹ + 7.",
             "Counting 0/1 knapsack with two dimensions: members used and profit made. Profit only matters up to minProfit, so cap it there: every \"profit ≥ minProfit\" state merges into one bucket, which keeps the table small."],
 "bullets": ["1 ≤ n ≤ 100; 0 ≤ minProfit ≤ 100; 1 ≤ crimes ≤ 100; group[i] ≤ 100; profit[i] ≤ 100."],
 "example": "n = 5, minProfit = 3\ngroup [2, 2], profit [2, 3] → 2\nn = 10, minProfit = 5\ngroup [2, 3, 5], profit [6, 7, 8] → 7",
 "example_note": "First: {1} and {0, 1}.",
 "approaches": [
  {"title": "Memoised take or skip", "time": "O(k · n · P)", "space": "O(k · n · P)",
   "intuition": "f(i, members used, profit so far capped at P) = number of valid ways for crimes i…",
   "steps": ["At the end: 1 if profit ≥ P.", "Skip, or take if members still fit (cap profit).", "Memoise; mod each sum."],
   "note": "k = number of crimes, P = minProfit.",
   "code": """func profitableSchemes(_ n: Int, _ minProfit: Int,
                       _ group: [Int], _ profit: [Int]) -> Int {
    let mod = 1_000_000_007
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ used: Int, _ p: Int) -> Int {
        if i == group.count { return p >= minProfit ? 1 : 0 }
        let key = (i * 101 + used) * 101 + p
        if let v = memo[key] { return v }
        var r = f(i + 1, used, p)
        if used + group[i] <= n {
            r += f(i + 1, used + group[i], min(minProfit, p + profit[i]))
        }
        memo[key] = r % mod
        return r % mod
    }
    return f(0, 0, 0)
}"""},
  {"title": "Table: members × capped profit", "time": "O(k · n · P)", "space": "O(n · P)",
   "intuition": "dp[m][q] = ways using exactly m members with profit q (capped). For each crime, sweep members backwards so it's used once; any q order works since the cap merges into a different index only from below.",
   "steps": ["dp[0][0] = 1.", "For each crime (g, p), m from n down to g, q from P down to 0: dp[m][min(P, q + p)] += dp[m − g][q].", "Answer Σ dp[m][P]."],
   "note": "The member loop going backwards is what keeps it 0/1.",
   "code": """func profitableSchemes(_ n: Int, _ minProfit: Int,
                       _ group: [Int], _ profit: [Int]) -> Int {
    let mod = 1_000_000_007, P = minProfit
    let row = [Int](repeating: 0, count: P + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    dp[0][0] = 1  // no crimes, no members, no profit
    for (g, p) in zip(group, profit) where g <= n {
        for m in stride(from: n, through: g, by: -1) {
            for q in stride(from: P, through: 0, by: -1) {
                let to = min(P, q + p)  // cap at minProfit
                dp[m][to] = (dp[m][to] + dp[m - g][q]) % mod
            }
        }
    }
    return dp.reduce(0) { ($0 + $1[P]) % mod }
}"""},
 ],
 "dry": {"intro": "n = 5, P = 3, group [2, 2], profit [2, 3] · approach 2 (nonzero cells)",
  "headers": ["After", "Cells (members, profit) → ways"],
  "rows": [["start","(0, 0) → 1"],["crime 0 (2, 2)","(0, 0) 1 · (2, 2) 1"],["crime 1 (2, 3)","(0, 0) 1 · (2, 2) 1 · (2, 3) 1 · (4, 3) 1"],["answer","dp[2][3] + dp[4][3] = 2 ✓"]],
  "hit": 3},
 "side": [["Memo", "O(k·n·P)", "O(k·n·P)", "From the recursion"],
          ["Capped table", "O(k·n·P)", "O(n·P)", "Default answer"]],
 "trigger": "Count subsets under a budget with an <b>\"at least\" goal</b> → cap the goal dimension at its threshold.",
 "edges": "minProfit = 0 → every subset that fits counts (including empty) · crimes too big for n · mod every addition.",
 "related": "#474 Ones and Zeroes · #494 Target Sum · #2585 Number of Ways to Earn Points",
 "recall": "dp[members][min(P, profit)]; members backwards; sum dp[m][P].",
}

COIN_CHANGE = {
 "id": "coin-change", "lc": 322, "title": "Coin Change", "diff": "Medium",
 "tags": ["Unbounded knapsack", "Minimum count", "BFS"], "tech": "dp[a] = 1 + min over coins of dp[a − c]",
 "problem": ["Given coin values (unlimited supply) and an amount, return the fewest coins that make the amount, or −1 if impossible.",
             "Each coin can be reused, so this is an unbounded knapsack. The best way to make a ends with some coin c, leaving a − c made as cheaply as possible: dp[a] = 1 + min(dp[a − c]). Equivalently, BFS from 0 where each step adds a coin; the first time you hit the amount is the fewest coins."],
 "bullets": ["1 ≤ coins.length ≤ 12; 1 ≤ coins[i] ≤ 2³¹ − 1; 0 ≤ amount ≤ 10⁴."],
 "example": "[1, 2, 5], amount 11 → 3\n[2], amount 3 → -1\n[1], amount 0 → 0",
 "example_note": "First: 5 + 5 + 1.",
 "approaches": [
  {"title": "Memoised recursion on the amount", "time": "O(amount · coins)", "space": "O(amount)",
   "intuition": "f(a) = fewest coins for a = 1 + min f(a − c) over coins that fit.",
   "steps": ["f(0) = 0.", "Try each coin ≤ a.", "Cache results; Int.max means impossible."],
   "note": "Recursion depth can reach the amount.",
   "code": """func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    var memo = [Int: Int]()
    func f(_ a: Int) -> Int {  // Int.max = impossible
        if a == 0 { return 0 }
        if let v = memo[a] { return v }
        var best = Int.max
        for c in coins where c <= a {
            let r = f(a - c)
            if r != .max { best = min(best, r + 1) }
        }
        memo[a] = best
        return best
    }
    let r = f(amount)
    return r == .max ? -1 : r
}"""},
  {"title": "BFS over amounts", "time": "O(amount · coins)", "space": "O(amount)",
   "intuition": "amounts are nodes, adding a coin is an edge of cost 1. BFS levels are coin counts, so the first time amount appears is the answer.",
   "steps": ["Queue starts at 0; mark seen.", "Each level: add every coin to every amount in the level.", "Hit amount → return the level."],
   "note": "Stops early when the answer is small.",
   "code": """func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    if amount == 0 { return 0 }
    var seen = [Bool](repeating: false, count: amount + 1)
    var q = [0], head = 0, steps = 0
    seen[0] = true
    while head < q.count {
        steps += 1
        for _ in head..<q.count {
            let a = q[head]
            head += 1
            for c in coins where c <= amount - a {
                if a + c == amount { return steps }
                if !seen[a + c] { seen[a + c] = true; q.append(a + c) }
            }
        }
    }
    return -1
}"""},
  {"title": "Bottom-up table", "time": "O(amount · coins)", "space": "O(amount)",
   "intuition": "fill dp[1 … amount] in order; every dp[a − c] is ready before dp[a].",
   "steps": ["dp[0] = 0, others amount + 1 (acts as infinity).", "dp[a] = min(dp[a], dp[a − c] + 1).", "dp[amount] &gt; amount → −1."],
   "note": "amount + 1 is a safe infinity: no answer uses more than amount coins.",
   "code": """func coinChange(_ coins: [Int], _ amount: Int) -> Int {
    var dp = [Int](repeating: amount + 1, count: amount + 1)
    dp[0] = 0  // amount + 1 acts as infinity
    for a in stride(from: 1, through: amount, by: 1) {
        for c in coins where c <= a {
            dp[a] = min(dp[a], dp[a - c] + 1)
        }
    }
    return dp[amount] > amount ? -1 : dp[amount]
}"""},
 ],
 "dry": {"intro": "[1, 2, 5], amount 11 · approach 3",
  "headers": ["a", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"],
  "rows": [["dp","0","1","1","2","2","1","2","2","3","3","2","3 ✓"]],
  "hit": 0, "mono": True,
  "note": "dp[11] = 1 + min(dp[10], dp[9], dp[6]) = 1 + 2."},
 "side": [["Memo", "O(A·C)", "O(A)", "From the recursion"],
          ["BFS", "O(A·C)", "O(A)", "Early stop"],
          ["Table", "O(A·C)", "O(A)", "Default answer"]],
 "trigger": "Fewest items, <b>reuse allowed</b>, to reach an exact total → unbounded knapsack min, or BFS on totals.",
 "edges": "amount 0 → 0 · impossible → −1 · greedy fails ([1, 3, 4], 6 → 2, not 3).",
 "related": "#518 Coin Change II · #279 Perfect Squares · #983 Minimum Cost For Tickets",
 "recall": "dp[0] = 0, rest amount + 1; dp[a] = min(dp[a], dp[a − c] + 1).",
}

COIN_CHANGE2 = {
 "id": "coin-change-ii", "lc": 518, "title": "Coin Change II", "diff": "Medium",
 "tags": ["Unbounded knapsack", "Counting combinations"], "tech": "Coins outer, amounts inner = combinations",
 "problem": ["Return the number of combinations of coins (unlimited supply) that sum to amount. Order doesn't matter: 1 + 2 and 2 + 1 are the same.",
             "To count each multiset once, decide coin by coin: first how many of coin 0, then coin 1, and so on. In the table that means coins in the outer loop and amounts in the inner, forward loop. Swapping the loops would count orderings instead."],
 "bullets": ["1 ≤ coins.length ≤ 300; 1 ≤ coins[i] ≤ 5000; 0 ≤ amount ≤ 5000; the answer fits a signed 32-bit integer."],
 "example": "amount 5, [1, 2, 5] → 4\namount 3, [2] → 0\namount 10, [10] → 1",
 "example_note": "First: 5, 2+2+1, 2+1+1+1, 1+1+1+1+1.",
 "approaches": [
  {"title": "Memo on (coin index, amount)", "time": "O(C · A)", "space": "O(C · A)",
   "intuition": "f(i, a) = ways to make a using coins i…: use coin i again (stay on i) or move past it.",
   "steps": ["a == 0 → 1; no coins or a &lt; 0 → 0.", "f(i, a − coins[i]) + f(i + 1, a).", "Memoise."],
   "note": "Staying on i is what allows reuse; moving on prevents reordering.",
   "code": """func change(_ amount: Int, _ coins: [Int]) -> Int {
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ a: Int) -> Int {
        if a == 0 { return 1 }
        if i == coins.count || a < 0 { return 0 }
        let key = i * 5001 + a
        if let v = memo[key] { return v }
        let v = f(i, a - coins[i]) + f(i + 1, a)  // reuse or move on
        memo[key] = v
        return v
    }
    return f(0, amount)
}"""},
  {"title": "1-D table, coins outer", "time": "O(C · A)", "space": "O(A)",
   "intuition": "after processing coins 0…i, dp[a] = combinations using only those coins. A forward inner loop lets coin i be reused.",
   "steps": ["dp[0] = 1.", "For each coin c, a from c up to amount: dp[a] += dp[a − c].", "Return dp[amount]."],
   "note": "Forward = unbounded. Swap the loops and you get #377 (orderings).",
   "code": """func change(_ amount: Int, _ coins: [Int]) -> Int {
    var dp = [Int](repeating: 0, count: amount + 1)
    dp[0] = 1
    for c in coins where c <= amount {
        for a in c...amount {
            dp[a] &+= dp[a - c]  // forward: c can repeat
        }
    }
    return dp[amount]
}"""},
 ],
 "dry": {"intro": "amount 5, [1, 2, 5] · approach 2",
  "headers": ["After coin", "0", "1", "2", "3", "4", "5"],
  "rows": [["start","1","0","0","0","0","0"],["1","1","1","1","1","1","1"],["2","1","1","2","2","3","3"],["5","1","1","2","2","3","4 ✓"]],
  "hit": 3},
 "side": [["Memo", "O(C·A)", "O(C·A)", "From the recursion"],
          ["1-D coins outer", "O(C·A)", "O(A)", "Default answer"]],
 "trigger": "Count <b>combinations</b> (order ignored) with reuse → items outer, totals inner forward.",
 "edges": "amount 0 → 1 · no coin fits → 0 · intermediate counts can exceed 32 bits (&amp;+= avoids a trap).",
 "related": "#322 Coin Change · #377 Combination Sum IV · #39 Combination Sum",
 "recall": "dp[0] = 1; for coin: for a in c…amount: dp[a] += dp[a − c].",
}

SQUARES = {
 "id": "perfect-squares", "lc": 279, "title": "Perfect Squares", "diff": "Medium",
 "tags": ["Unbounded knapsack", "BFS", "Math"], "tech": "Coin Change with coins 1, 4, 9, 16, …",
 "problem": ["Return the least number of perfect squares (1, 4, 9, 16, …) that sum to n.",
             "This is Coin Change where the coins are the squares ≤ n, so dp[i] = 1 + min dp[i − j²]. A number theory fact makes it O(√n): every n is a sum of at most four squares, and exactly four only when n = 4ᵃ(8b + 7)."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "n = 12 → 3\nn = 13 → 2",
 "example_note": "12 = 4 + 4 + 4; 13 = 4 + 9.",
 "approaches": [
  {"title": "Unbounded knapsack table", "time": "O(n√n)", "space": "O(n)",
   "intuition": "dp[i] = fewest squares for i; the last square used is j² for some j.",
   "steps": ["dp[0] = 0.", "dp[i] = min over j² ≤ i of dp[i − j²] + 1.", "Return dp[n]."],
   "note": "Same shape as Coin Change.",
   "code": """func numSquares(_ n: Int) -> Int {
    var dp = [Int](repeating: Int.max, count: n + 1)
    dp[0] = 0
    for i in 1...n {
        var j = 1
        while j * j <= i {
            dp[i] = min(dp[i], dp[i - j * j] + 1)
            j += 1
        }
    }
    return dp[n]
}"""},
  {"title": "BFS by number of squares", "time": "O(n√n)", "space": "O(n)",
   "intuition": "start at n; each level subtracts one square. The first level reaching 0 is the answer.",
   "steps": ["level = 0, frontier = [n].", "Subtract every square; hitting exactly a square returns level + 1.", "Skip remainders already seen."],
   "note": "Usually stops after a few levels.",
   "code": """func numSquares(_ n: Int) -> Int {
    let sq = (1...n).lazy.map { $0 * $0 }.prefix { $0 <= n }
    var seen: Set<Int> = [n], cur = [n], level = 0
    while true {
        level += 1
        var next: [Int] = []
        for x in cur {
            for s in sq where s <= x {
                if s == x { return level }
                if seen.insert(x - s).inserted { next.append(x - s) }
            }
        }
        cur = next
    }
}"""},
  {"title": "Four-square theorem", "time": "O(√n)", "space": "O(1)",
   "intuition": "Lagrange: the answer is ≤ 4. It's 1 if n is a square; 4 if n = 4ᵃ(8b + 7) (Legendre); 2 if n − j² is a square for some j; otherwise 3.",
   "steps": ["Square → 1.", "Strip factors of 4; remainder ≡ 7 mod 8 → 4.", "Try j: n − j² square → 2.", "Else 3."],
   "note": "Worth knowing; the DP is the expected interview answer.",
   "code": """func numSquares(_ n: Int) -> Int {
    func isSquare(_ x: Int) -> Bool {
        let r = Int(Double(x).squareRoot())
        return r * r == x
    }
    if isSquare(n) { return 1 }
    var m = n
    while m % 4 == 0 { m /= 4 }
    if m % 8 == 7 { return 4 }  // Legendre's form
    var j = 1
    while j * j <= n {
        if isSquare(n - j * j) { return 2 }
        j += 1
    }
    return 3
}"""},
 ],
 "dry": {"intro": "n = 12 · approach 1",
  "headers": ["i", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
  "rows": [["dp","1","2","3","1","2","3","4","2","1","2","3","3 ✓"]],
  "hit": 0, "mono": True,
  "note": "dp[12] = 1 + min(dp[11], dp[8], dp[3]) = 1 + 2."},
 "side": [["Knapsack table", "O(n√n)", "O(n)", "Default answer"],
          ["BFS", "O(n√n)", "O(n)", "Early stop"],
          ["Four-square math", "O(√n)", "O(1)", "Fastest"]],
 "trigger": "Fewest pieces from an <b>infinite set of sizes</b> (squares, coins) → unbounded knapsack min.",
 "edges": "n a perfect square → 1 · n = 7 → 4 · n = 1 → 1.",
 "related": "#322 Coin Change · #204 Count Primes · #343 Integer Break",
 "recall": "dp[i] = min(dp[i − j²]) + 1; math: 1, 4 (4ᵃ(8b + 7)), 2, else 3.",
}

TICKETS = {
 "id": "minimum-cost-for-tickets", "lc": 983, "title": "Minimum Cost For Tickets", "diff": "Medium",
 "tags": ["1-D DP", "Unbounded choices"], "tech": "On each travel day, the pass covering it was bought 1, 7 or 30 days back",
 "problem": ["You travel on the given days of a year. Passes cost costs[0] (1 day), costs[1] (7 days) and costs[2] (30 days), and can be bought any number of times. Return the minimum total cost to cover every travel day.",
             "Look at the last travel day d. Some pass covers it: a 1-day pass (cost + best up to d − 1), a 7-day pass (cost + best up to d − 7) or a 30-day pass. Non-travel days cost nothing extra. Like Coin Change, the three passes are reusable \"coins\"."],
 "bullets": ["1 ≤ days.length ≤ 365; 1 ≤ days[i] ≤ 365, strictly increasing; costs.length = 3; costs[i] ≤ 1000."],
 "example": "days [1, 4, 6, 7, 8, 20]\ncosts [2, 7, 15] → 11\ndays [1…10, 30, 31]\ncosts [2, 7, 15] → 17",
 "example_note": "First: 1-day on day 1, 7-day for 4–10, 1-day on day 20.",
 "approaches": [
  {"title": "Memo on the next uncovered travel day", "time": "O(n · 30)", "space": "O(n)",
   "intuition": "f(i) = cheapest way to cover days[i…]. Buy a pass on days[i]; skip past every day it covers.",
   "steps": ["f(n) = 0.", "For each pass: j = first day not covered; c + f(j).", "Take the minimum."],
   "note": "The skip loop runs at most 30 steps per pass.",
   "code": """func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    var memo = [Int](repeating: -1, count: days.count + 1)
    func f(_ i: Int) -> Int {  // cover days[i...]
        if i == days.count { return 0 }
        if memo[i] >= 0 { return memo[i] }
        var best = Int.max
        for (len, c) in zip([1, 7, 30], costs) {
            var j = i
            while j < days.count && days[j] < days[i] + len { j += 1 }
            best = min(best, c + f(j))
        }
        memo[i] = best
        return best
    }
    return f(0)
}"""},
  {"title": "Table over calendar days", "time": "O(last day)", "space": "O(last day)",
   "intuition": "dp[d] = cheapest cover of all travel days ≤ d. Non-travel day: dp[d] = dp[d − 1]. Travel day: min of the three passes ending today.",
   "steps": ["dp[0] = 0.", "Travel day d: min(dp[d − 1] + c₀, dp[d − 7] + c₁, dp[d − 30] + c₂), clamping indices at 0.", "Return dp[last]."],
   "note": "At most 366 cells.",
   "code": """func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    let travel = Set(days), last = days.last!
    var dp = [Int](repeating: 0, count: last + 1)
    for d in 1...last {
        guard travel.contains(d) else { dp[d] = dp[d - 1]; continue }
        dp[d] = min(dp[d - 1] + costs[0],
                    dp[max(0, d - 7)] + costs[1],
                    dp[max(0, d - 30)] + costs[2])
    }
    return dp[last]
}"""},
  {"title": "Travel days only, two pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "dp[i + 1] = cheapest for the first i + 1 travel days. Pointers j7 and j30 mark the first travel day still inside a 7- or 30-day pass ending at days[i]; they only move forward.",
   "steps": ["Advance j7 while days[j7] ≤ days[i] − 7 (same for j30).", "dp[i + 1] = min(dp[i] + c₀, dp[j7] + c₁, dp[j30] + c₂)."],
   "note": "Independent of the calendar length.",
   "code": """func mincostTickets(_ days: [Int], _ costs: [Int]) -> Int {
    let n = days.count
    var dp = [Int](repeating: 0, count: n + 1), j7 = 0, j30 = 0
    for i in 0..<n {
        while days[j7] <= days[i] - 7 { j7 += 1 }
        while days[j30] <= days[i] - 30 { j30 += 1 }
        dp[i + 1] = min(dp[i] + costs[0],
                        dp[j7] + costs[1], dp[j30] + costs[2])
    }
    return dp[n]
}"""},
 ],
 "dry": {"intro": "days [1, 4, 6, 7, 8, 20], costs [2, 7, 15] · approach 3",
  "headers": ["i (day)", "1-day", "7-day", "30-day", "dp[i + 1]"],
  "rows": [["0 (1)","0 + 2","0 + 7","0 + 15","2"],["1 (4)","4","7","15","4"],["2 (6)","6","7","15","6"],["3 (7)","8","7","15","7"],["4 (8)","9","2 + 7 = 9","15","9"],["5 (20)","11","9 + 7 = 16","15","11 ✓"]],
  "hit": 5},
 "side": [["Memo", "O(30n)", "O(n)", "From the recursion"],
          ["Calendar table", "O(365)", "O(365)", "Simplest"],
          ["Two pointers", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Cover events with <b>reusable passes of fixed lengths</b> → dp over time, looking back each pass length.",
 "edges": "One day → min cost · a 7-day pass cheaper than a 1-day · days far apart.",
 "related": "#322 Coin Change · #2944 Minimum Number of Coins for Fruits · #1235 Maximum Profit in Job Scheduling",
 "recall": "dp[d] = min(dp[d − 1] + c₀, dp[d − 7] + c₁, dp[d − 30] + c₂); non-travel copies.",
}

ZERO_ONE = [PARTITION, TARGET_SUM, STONE2, ONES_ZEROES, SCHEMES]
UNBOUNDED = [COIN_CHANGE, COIN_CHANGE2, SQUARES, TICKETS]

TOPIC = {
    "num": "27",
    "name": "Knapsack",
    "slug": "knapsack",
    "lead": "A knapsack problem picks items, each with a <b>weight</b> (or cost), to reach or stay under a <b>capacity</b>, maximising value, minimising count, or counting ways. The table is dp[capacity]. The direction of the capacity loop decides the item rule: <b>backwards</b> means each item is used at most once (0/1), <b>forwards</b> means it can be reused (unbounded). For counting, items in the outer loop count <b>combinations</b>; capacity outer counts orderings.",
    "subtopics": [
        {"name": "0/1 Knapsack",
         "spot": "each item is used at most once: a subset reaching a sum, splitting into two groups, signs on numbers, items under one or two budgets.",
         "move": "dp over capacity; for each item, sweep capacity from high to low so dp[j − w] is still last round's value.",
         "template": """var dp = [T](repeating: zero, count: cap + 1)
dp[0] = base
for (w, v) in items {
    for j in stride(from: cap, through: w,
                    by: -1) {
        dp[j] = combine(dp[j], dp[j - w], v)
    }
}""",
         "ids": [p["id"] for p in ZERO_ONE]},
        {"name": "Unbounded Knapsack",
         "spot": "items can be reused: coins, squares, passes; fewest pieces or number of combinations reaching a total.",
         "move": "same table, but sweep capacity forwards so dp[j − w] may already include item w.",
         "template": """var dp = [T](repeating: zero, count: cap + 1)
dp[0] = base
for (w, v) in items where w <= cap {
    for j in w...cap {
        dp[j] = combine(dp[j], dp[j - w], v)
    }
}""",
         "ids": [p["id"] for p in UNBOUNDED]},
    ],
}

PROBLEMS = ZERO_ONE + UNBOUNDED
