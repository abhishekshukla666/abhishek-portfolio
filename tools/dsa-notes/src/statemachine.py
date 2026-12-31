# Topic 28 · State Machine DP (AlgoMaster AM-600). 4 problems.
# Logic tested in /home/claude/tests/g3_sm_ports.py (Python ports vs exhaustive action search).

COOLDOWN = {
 "id": "best-time-to-buy-and-sell-stock-with-cooldown", "lc": 309, "title": "Best Time to Buy and Sell Stock with Cooldown", "diff": "Medium",
 "tags": ["State machine DP", "Stocks"], "tech": "Three states: holding, just sold, resting",
 "problem": ["Trade as many times as you like, holding at most one share. After selling you must wait one day before buying again. Return the maximum profit.",
             "Each day you are in one of three states: <b>holding</b> a share, <b>just sold</b> (so tomorrow is a cooldown), or <b>resting</b> without a share and free to buy. Each state's best profit today depends only on yesterday's three values."],
 "bullets": ["1 ≤ n ≤ 5000; 0 ≤ prices[i] ≤ 1000."],
 "example": "[1, 2, 3, 0, 2] → 3\n[1] → 0",
 "example_note": "buy, sell, cooldown, buy, sell: (2 − 1) + (2 − 0).",
 "approaches": [
  {"title": "Memoised choice per day", "time": "O(n)", "space": "O(n)",
   "intuition": "f(i, holding) = best profit from day i on. Holding: keep, or sell and skip a day. Not holding: wait, or buy.",
   "steps": ["f(i ≥ n) = 0.", "Holding: max(f(i + 1, 1), price + f(i + 2, 0)).", "Free: max(f(i + 1, 0), −price + f(i + 1, 1))."],
   "note": "The jump to i + 2 is the cooldown.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    let n = prices.count
    var memo = [[Int?]](repeating: [nil, nil], count: n)
    func f(_ i: Int, _ holding: Int) -> Int {
        if i >= n { return 0 }
        if let v = memo[i][holding] { return v }
        let v = holding == 1
            ? max(f(i + 1, 1), prices[i] + f(i + 2, 0))  // sell, rest
            : max(f(i + 1, 0), -prices[i] + f(i + 1, 1)) // buy
        memo[i][holding] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Three rolling states", "time": "O(n)", "space": "O(1)",
   "intuition": "hold, sold and rest are the best profits ending today in each state. Selling moves hold → sold; sold becomes rest the next day; buying needs rest.",
   "steps": ["sold = hold + p.", "hold = max(hold, rest − p).", "rest = max(rest, previous sold).", "Answer: max(sold, rest)."],
   "note": "Every new value uses yesterday's values, so keep the old sold before overwriting it.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var hold = Int.min / 2, sold = 0, rest = 0
    for p in prices {
        let prevSold = sold
        sold = hold + p                 // sell today
        hold = max(hold, rest - p)      // keep, or buy from rest
        rest = max(rest, prevSold)      // cooldown ends
    }
    return max(sold, rest)
}"""},
 ],
 "dry": {"intro": "[1, 2, 3, 0, 2] · approach 2", "headers": ["p", "hold", "sold", "rest"],
         "rows": [["1", "−1", "−∞", "0"], ["2", "−1", "1", "0"], ["3", "−1", "2", "1"], ["0", "1", "−1", "2"], ["2", "1", "3", "2"], ["answer", "—", "max(3, 2)", "3 ✓"]], "hit": 5},
 "side": [["Memo per day", "O(n)", "O(n)", "From the choices"], ["Rolling states", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Buy/sell with a <b>rule after selling</b> (cooldown) → add a state for it; each state draws on yesterday's states.",
 "edges": "One day → 0 · falling prices → 0 · Int.min / 2 avoids overflow when adding a price.",
 "related": "#122 Best Time to Buy and Sell Stock II · #714 Best Time to Buy and Sell Stock with Transaction Fee · #198 House Robber",
 "recall": "sold = hold + p; hold = max(hold, rest − p); rest = max(rest, old sold); answer max(sold, rest).",
}

FEE = {
 "id": "best-time-to-buy-and-sell-stock-with-transaction-fee", "lc": 714, "title": "Best Time to Buy and Sell Stock with Transaction Fee", "diff": "Medium",
 "tags": ["State machine DP", "Stocks"], "tech": "Two states, pay the fee on selling",
 "problem": ["Trade as often as you like with at most one share held; every completed transaction costs <code>fee</code>. Return the maximum profit.",
             "Two states per day: <b>cash</b> (no share) and <b>hold</b> (one share). Selling moves hold to cash and pays the fee; buying moves cash to hold. Small price wiggles are no longer worth trading because of the fee."],
 "bullets": ["1 ≤ n ≤ 5 · 10⁴; 1 ≤ prices[i] &lt; 5 · 10⁴; 0 ≤ fee &lt; 5 · 10⁴."],
 "example": "prices = [1, 3, 2, 8, 4, 9], fee = 2 → 8\nprices = [1, 3, 7, 5, 10, 3], fee = 3 → 6",
 "example_note": "First: buy 1 sell 8, buy 4 sell 9: (7 − 2) + (5 − 2).",
 "approaches": [
  {"title": "Memoised choice per day", "time": "O(n)", "space": "O(n)",
   "intuition": "f(i, holding): holding can keep or sell (minus the fee); free can wait or buy.",
   "steps": ["f(n) = 0.", "Holding: max(f(i + 1, 1), price − fee + f(i + 1, 0)).", "Free: max(f(i + 1, 0), −price + f(i + 1, 1))."],
   "note": "5 · 10⁴ levels of recursion; the loop version avoids that.",
   "code": """func maxProfit(_ prices: [Int], _ fee: Int) -> Int {
    let n = prices.count
    var memo = [[Int?]](repeating: [nil, nil], count: n)
    func f(_ i: Int, _ holding: Int) -> Int {
        if i == n { return 0 }
        if let v = memo[i][holding] { return v }
        let v = holding == 1
            ? max(f(i + 1, 1), prices[i] - fee + f(i + 1, 0))
            : max(f(i + 1, 0), -prices[i] + f(i + 1, 1))
        memo[i][holding] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Two rolling states", "time": "O(n)", "space": "O(1)",
   "intuition": "cash = best with no share, hold = best with one. Each day: sell into cash, buy into hold.",
   "steps": ["cash = 0, hold = −prices[0].", "cash = max(cash, hold + p − fee).", "hold = max(hold, cash − p)."],
   "note": "Using today's cash for hold is safe: selling and rebuying the same day only loses the fee.",
   "code": """func maxProfit(_ prices: [Int], _ fee: Int) -> Int {
    var cash = 0, hold = -prices[0]
    for p in prices.dropFirst() {
        cash = max(cash, hold + p - fee)    // sell
        hold = max(hold, cash - p)          // buy
    }
    return cash
}"""},
 ],
 "dry": {"intro": "[1, 3, 2, 8, 4, 9], fee 2 · approach 2", "headers": ["p", "cash", "hold"],
         "rows": [["1", "0", "−1"], ["3", "0", "−1"], ["2", "0", "−1"], ["8", "5", "−1"], ["4", "5", "1"], ["9", "8", "1"], ["answer", "8 ✓", "—"]], "hit": 6},
 "side": [["Memo per day", "O(n)", "O(n)", "From the choices"], ["Two states", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Unlimited trades with a <b>cost per trade</b> → two states, subtract the cost on one transition.",
 "edges": "fee larger than every rise → 0 · one day → 0 · charge the fee once per buy-sell pair.",
 "related": "#122 Best Time to Buy and Sell Stock II · #309 Best Time to Buy and Sell Stock with Cooldown · #123 Best Time to Buy and Sell Stock III",
 "recall": "cash = max(cash, hold + p − fee); hold = max(hold, cash − p).",
}

STOCK_III = {
 "id": "best-time-to-buy-and-sell-stock-iii", "lc": 123, "title": "Best Time to Buy and Sell Stock III", "diff": "Hard",
 "tags": ["State machine DP", "Prefix / suffix"], "tech": "Four states: buy1, sell1, buy2, sell2",
 "problem": ["Make at most two transactions (buy then sell, not overlapping). Return the maximum profit.",
             "Two transactions split the days into a left part and a right part, each with one transaction. Or, as a state machine: after the first buy, after the first sell, after the second buy, after the second sell. Each state's best value updates from the one before it."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ prices[i] ≤ 10⁵."],
 "example": "[3, 3, 5, 0, 0, 3, 1, 4] → 6\n[1, 2, 3, 4, 5] → 4",
 "example_note": "First: buy 0 sell 3, buy 1 sell 4.",
 "approaches": [
  {"title": "Try every split point", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each split k, best single transaction in days [0, k) plus best in [k, n).",
   "steps": ["once(a): track the lowest price, best = max(best, p − low).", "best = max over k of once(left) + once(right)."],
   "note": "Recomputes both halves for every split.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    func once(_ a: ArraySlice<Int>) -> Int {
        var low = Int.max, best = 0
        for p in a { low = min(low, p); best = max(best, p - low) }
        return best
    }
    var best = 0
    for k in 0...prices.count {
        best = max(best, once(prices[..<k]) + once(prices[k...]))
    }
    return best
}"""},
  {"title": "Best left and best right per day", "time": "O(n)", "space": "O(n)", "tier": "Better",
   "intuition": "left[i] = best transaction within days 0…i (sweep with the running minimum); right[i] = best within i…n − 1 (sweep back with the running maximum). Answer: max left[i] + right[i].",
   "steps": ["Forward: low, left[i] = max(left[i − 1], p − low).", "Backward: high, right[i] = max(right[i + 1], high − p).", "max over i of left[i] + right[i]."],
   "note": "Sharing day i is fine: selling and buying on the same day equals one longer transaction.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    let n = prices.count
    var left = [Int](repeating: 0, count: n), right = left
    var low = prices[0]
    for i in 1..<n {
        low = min(low, prices[i])
        left[i] = max(left[i - 1], prices[i] - low)
    }
    var high = prices[n - 1]
    for i in stride(from: n - 2, through: 0, by: -1) {
        high = max(high, prices[i])
        right[i] = max(right[i + 1], high - prices[i])
    }
    return (0..<n).map { left[$0] + right[$0] }.max()!
}"""},
  {"title": "Four rolling states", "time": "O(n)", "space": "O(1)", "tier": "Optimal",
   "intuition": "buy1 = best after the first buy, sell1 after the first sell, buy2 after the second buy, sell2 after the second sell. Each state can stay or move one step forward.",
   "steps": ["buy1 = max(buy1, −p).", "sell1 = max(sell1, buy1 + p).", "buy2 = max(buy2, sell1 − p).", "sell2 = max(sell2, buy2 + p)."],
   "note": "Updating in this order within a day is safe: same-day buy-then-sell adds 0.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var buy1 = Int.min / 2, sell1 = 0
    var buy2 = Int.min / 2, sell2 = 0
    for p in prices {
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1 + p)
        buy2 = max(buy2, sell1 - p)     // second buy uses profit 1
        sell2 = max(sell2, buy2 + p)
    }
    return sell2
}"""},
 ],
 "dry": {"intro": "[3, 3, 5, 0, 0, 3, 1, 4] · approach 3", "headers": ["p", "buy1", "sell1", "buy2", "sell2"],
         "rows": [["3", "−3", "0", "−3", "0"], ["5", "−3", "2", "−3", "2"], ["0", "0", "2", "2", "2"], ["3", "0", "3", "2", "5"], ["1", "0", "3", "2", "5"], ["4", "0", "4", "2", "6 ✓"]], "hit": 5},
 "side": [["Every split", "O(n²)", "O(1)", "Small input"], ["Left + right", "O(n)", "O(n)", "Easy to explain"], ["Four states", "O(n)", "O(1)", "Default answer"]],
 "trigger": "<b>At most two</b> transactions → four states in order, or best-left + best-right per split day.",
 "edges": "Rising prices → one transaction is enough · falling → 0 · a single day → 0.",
 "related": "#188 Best Time to Buy and Sell Stock IV · #121 Best Time to Buy and Sell Stock · #689 Maximum Sum of 3 Non-Overlapping Subarrays",
 "recall": "buy1 = max(buy1, −p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 − p); sell2 = max(sell2, buy2 + p).",
}

STOCK_IV = {
 "id": "best-time-to-buy-and-sell-stock-iv", "lc": 188, "title": "Best Time to Buy and Sell Stock IV", "diff": "Hard",
 "tags": ["State machine DP", "Stocks"], "tech": "buy[t] and sell[t] for t = 1…k",
 "problem": ["Make at most k transactions. Return the maximum profit.",
             "Generalise the four states of the two-transaction version: <code>buy[t]</code> is the best after the t-th buy and <code>sell[t]</code> after the t-th sell. The t-th buy can only follow the (t − 1)-th sell."],
 "bullets": ["1 ≤ k ≤ 100; 1 ≤ n ≤ 1000; 0 ≤ prices[i] ≤ 1000."],
 "example": "k = 2, prices = [2, 4, 1] → 2\nk = 2, prices = [3, 2, 6, 5, 0, 3] → 7",
 "example_note": "Second: buy 2 sell 6, buy 0 sell 3.",
 "approaches": [
  {"title": "Table over transactions and days", "time": "O(k · n²)", "space": "O(k · n)",
   "intuition": "dp[t][i] = best profit with at most t transactions by day i. Either nothing is sold on day i, or the t-th sale is on day i after buying on some day j.",
   "steps": ["dp[t][i] = dp[t][i − 1].", "For j &lt; i: dp[t][i] = max(…, dp[t − 1][j] + prices[i] − prices[j]).", "Return dp[k][n − 1]."],
   "note": "The inner loop over j can be replaced by a running maximum of dp[t − 1][j] − prices[j].",
   "code": """func maxProfit(_ k: Int, _ prices: [Int]) -> Int {
    let n = prices.count
    if n < 2 { return 0 }
    let row = [Int](repeating: 0, count: n)
    var dp = [[Int]](repeating: row, count: k + 1)
    for t in stride(from: 1, through: k, by: 1) {
        for i in 1..<n {
            dp[t][i] = dp[t][i - 1]         // no sale today
            for j in 0..<i {                // buy on j, sell on i
                dp[t][i] = max(dp[t][i],
                               dp[t - 1][j] + prices[i] - prices[j])
            }
        }
    }
    return dp[k][n - 1]
}"""},
  {"title": "buy[t] / sell[t] states", "time": "O(k · n)", "space": "O(k)",
   "intuition": "for each price, update every transaction level: buy[t] can come from sell[t − 1], sell[t] from buy[t].",
   "steps": ["buy = −∞, sell = 0 for t = 0…k.", "Per price, t = 1…k: buy[t] = max(buy[t], sell[t − 1] − p); sell[t] = max(sell[t], buy[t] + p).", "Return sell[k]."],
   "note": "If k ≥ n / 2, the limit never binds; summing every rise gives the same answer faster.",
   "code": """func maxProfit(_ k: Int, _ prices: [Int]) -> Int {
    var buy = [Int](repeating: Int.min / 2, count: k + 1)
    var sell = [Int](repeating: 0, count: k + 1)
    for p in prices {
        for t in stride(from: 1, through: k, by: 1) {
            buy[t] = max(buy[t], sell[t - 1] - p)
            sell[t] = max(sell[t], buy[t] + p)
        }
    }
    return sell[k]
}"""},
 ],
 "dry": {"intro": "k = 2, [3, 2, 6, 5, 0, 3] · approach 2", "headers": ["p", "buy1", "sell1", "buy2", "sell2"],
         "rows": [["3", "−3", "0", "−3", "0"], ["2", "−2", "0", "−2", "0"], ["6", "−2", "4", "−2", "4"], ["5", "−2", "4", "−1", "4"], ["0", "0", "4", "4", "4"], ["3", "0", "4", "4", "7 ✓"]], "hit": 5},
 "side": [["Table, inner j loop", "O(k·n²)", "O(k·n)", "To derive the states"], ["States per level", "O(k·n)", "O(k)", "Default answer"]],
 "trigger": "<b>At most k</b> transactions → states buy[t], sell[t]; the t-th buy comes from the (t − 1)-th sell.",
 "edges": "k ≥ n / 2 → unlimited trades · n &lt; 2 → 0 · k = 1 is the classic single trade.",
 "related": "#123 Best Time to Buy and Sell Stock III · #122 Best Time to Buy and Sell Stock II · #309 Best Time to Buy and Sell Stock with Cooldown",
 "recall": "For each p, t = 1…k: buy[t] = max(buy[t], sell[t − 1] − p); sell[t] = max(sell[t], buy[t] + p).",
}

TOPIC = {
 "num": "28", "name": "State Machine DP", "slug": "statemachine",
 "lead": "Some DP problems are easiest as a small machine: each day you are in one of a few states (holding, not holding, cooling down, on transaction t), and each state's best value today comes from yesterday's states through allowed moves. Write the states and the arrows first; the code is one line per arrow.",
 "subtopics": [
  {"name": "Buy and Sell with States", "spot": "a sequence of days with a few allowed actions and rules about what may follow what (cooldown, fee, limited trades).",
   "move": "name the states, update each from the states that can lead to it, keep only yesterday's values.",
   "template": "var hold = Int.min / 2, cash = 0\nfor p in prices {\n    let prevCash = cash\n    cash = max(cash, hold + p)      // sell\n    hold = max(hold, prevCash - p)  // buy\n}\nreturn cash",
   "ids": ["best-time-to-buy-and-sell-stock-with-cooldown", "best-time-to-buy-and-sell-stock-with-transaction-fee",
           "best-time-to-buy-and-sell-stock-iii", "best-time-to-buy-and-sell-stock-iv"]},
 ],
}

_ALL = [COOLDOWN, FEE, STOCK_III, STOCK_IV]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
