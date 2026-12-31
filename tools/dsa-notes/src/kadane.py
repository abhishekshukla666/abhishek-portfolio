# Topic 07 · Kadane's Algorithm (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# 7 new problems (tested via /home/claude/tests/kad_ports.py) + Best Time I/II reused.
import arrays

_REUSED = {p["id"]: p for p in arrays.PROBLEMS if p["id"] in ("stock-1", "stock-2")}

MAX_SUBARRAY = {
 "id": "maximum-subarray", "lc": 53, "title": "Maximum Subarray", "diff": "Medium",
 "tags": ["Kadane", "Extend or restart"], "tech": "Best sum ending here",
 "problem": ["Return the largest sum of any non-empty contiguous subarray.",
             "Like a running streak of profits: carry yesterday's total forward while it helps. The moment the carried total is negative, start fresh from today."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴.", "Follow-up: divide and conquer."],
 "example": "[-2, 1, -3, 4, -1, 2, 1, -5, 4]\n→ 6   ([4, -1, 2, 1])\n[1] → 1\n[5, 4, -1, 7, 8] → 23",
 "example_note": "All-negative arrays return their largest element.",
 "approaches": [
  {"title": "Running sum from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each start, extend and keep the best running sum.",
   "steps": ["sum += nums[j]; best = max(best, sum)."],
   "note": "Quadratic.",
   "code": """func maxSubArray(_ nums: [Int]) -> Int {
    var best = nums[0]
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            best = max(best, sum)
        }
    }
    return best
}"""},
  {"title": "Divide and conquer", "time": "O(n log n)", "space": "O(log n)",
   "intuition": "the best subarray is in the left half, in the right half, or crosses the middle. The crossing one is the best suffix of the left plus the best prefix of the right.",
   "steps": ["Recurse on both halves.", "Best crossing sum: scan out from mid both ways.", "Return the max of the three."],
   "note": "The follow-up answer; also the idea behind segment-tree versions.",
   "code": """func maxSubArray(_ nums: [Int]) -> Int {
    func best(_ lo: Int, _ hi: Int) -> Int {
        if lo == hi { return nums[lo] }
        let mid = (lo + hi) / 2
        var sum = 0, leftBest = Int.min
        for i in stride(from: mid, through: lo, by: -1) {
            sum += nums[i]; leftBest = max(leftBest, sum)
        }
        sum = 0
        var rightBest = Int.min
        for i in (mid + 1)...hi {
            sum += nums[i]; rightBest = max(rightBest, sum)
        }
        return max(best(lo, mid), best(mid + 1, hi),
                   leftBest + rightBest)
    }
    return best(0, nums.count - 1)
}"""},
  {"title": "Kadane: extend or restart", "time": "O(n)", "space": "O(1)",
   "intuition": "cur = the best sum of a subarray <b>ending at i</b>. It's either nums[i] alone or nums[i] added to the best ending at i − 1, whichever is larger.",
   "steps": ["cur = max(x, cur + x).", "best = max(best, cur)."],
   "note": "Start both at nums[0] so all-negative input works.",
   "code": """func maxSubArray(_ nums: [Int]) -> Int {
    var cur = nums[0], best = nums[0]
    for x in nums.dropFirst() {
        cur = max(x, cur + x)  // extend, or restart at x
        best = max(best, cur)
    }
    return best
}""",
   "why": "<b>It's DP in disguise:</b> dp[i] = max(nums[i], dp[i − 1] + nums[i]) only needs dp[i − 1], so one variable replaces the array. To return the subarray, remember the index where cur last restarted."},
 ],
 "dry": {"intro": "nums = <code>[-2, 1, -3, 4, -1, 2, 1, -5, 4]</code> · approach 3",
  "headers": ["x", "cur = max(x, cur + x)", "best"],
  "rows": [["−2","−2 (start)","−2"],["1","1 (restart)","1"],["−3","−2","1"],["4","4 (restart)","4"],["−1, 2, 1","3, 5, 6","6"],["−5, 4","1, 5","6 ✓"]],
  "hit": 5, "note": "The winning run starts at the restart on 4."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Divide and conquer", "O(n log n)", "O(log n)", "Follow-up"],
          ["Kadane", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Best <b>contiguous</b> sum → Kadane: best ending here = max(x, previous + x).",
 "edges": "All negative → max element · single element · zeros · don't start best at 0.",
 "related": "#152 Maximum Product Subarray · #918 Maximum Sum Circular Subarray · #1186 Maximum Subarray Sum with One Deletion",
 "recall": "cur = max(x, cur + x); best = max(best, cur); both start at nums[0]. O(n), O(1).",
}

SIGHTSEEING = {
 "id": "best-sightseeing-pair", "lc": 1014, "title": "Best Sightseeing Pair", "diff": "Medium",
 "tags": ["Split the score", "Best so far"], "tech": "(v[i] + i) + (v[j] − j)",
 "problem": ["For i &lt; j, a pair scores <code>values[i] + values[j] + i − j</code>. Return the best score.",
             "Split the score into a part that depends only on i, values[i] + i, and a part that depends only on j, values[j] − j. Walk j left to right, carrying the best i-part seen so far."],
 "bullets": ["2 ≤ n ≤ 5 × 10⁴; 1 ≤ values[i] ≤ 1000."],
 "example": "[8, 1, 5, 2, 6] → 11\n  (i = 0, j = 2: 8 + 5 + 0 − 2)\n[1, 2] → 2",
 "example_note": "Distance costs one point per step.",
 "approaches": [
  {"title": "Every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "score every i &lt; j.",
   "steps": ["Two loops; keep the max."],
   "note": "1.25 × 10⁹ pairs at the limit.",
   "code": """func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    var best = Int.min
    for i in values.indices {
        for j in (i + 1)..<values.count {
            best = max(best, values[i] + values[j] + i - j)
        }
    }
    return best
}"""},
  {"title": "Best i-part as a prefix array", "time": "O(n)", "space": "O(n)",
   "intuition": "bestI[k] = max of values[i] + i over i ≤ k. For each j, pair values[j] − j with bestI[j − 1].",
   "steps": ["Prefix maximum of values[i] + i.", "best = max over j of bestI[j − 1] + values[j] − j."],
   "note": "Makes the split explicit.",
   "code": """func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    let n = values.count
    var bestI = [Int](repeating: 0, count: n)
    bestI[0] = values[0]
    for i in 1..<n { bestI[i] = max(bestI[i - 1], values[i] + i) }
    var best = Int.min
    for j in 1..<n {
        best = max(best, bestI[j - 1] + values[j] - j)
    }
    return best
}"""},
  {"title": "One pass, carry the best i-part", "time": "O(n)", "space": "O(1)",
   "intuition": "the same idea with one variable: score j against the best i-part so far, then let j become a candidate i.",
   "steps": ["best = max(best, bestI + values[j] − j).", "bestI = max(bestI, values[j] + j)."],
   "note": "Score first, then update: i must be strictly before j.",
   "code": """func maxScoreSightseeingPair(_ values: [Int]) -> Int {
    var bestI = values[0]  // max of values[i] + i so far
    var best = Int.min
    for j in 1..<values.count {
        best = max(best, bestI + values[j] - j)
        bestI = max(bestI, values[j] + j)
    }
    return best
}""",
   "why": "<b>Why is this in Kadane?</b> Same shape: one pass, carrying the best \"left part\" so far. Best Time to Buy and Sell Stock is the same trick with min price as the left part."},
 ],
 "dry": {"intro": "values = <code>[8, 1, 5, 2, 6]</code> · approach 3",
  "headers": ["j", "values[j] − j", "bestI", "Score", "best"],
  "rows": [["1","0","8","8","8"],["2","3","8","11","11"],["3","−1","8","7","11"],["4","2","8","10","11 ✓"]],
  "hit": 3, "note": "values[0] + 0 = 8 stays the best i-part throughout."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix max array", "O(n)", "O(n)", "Shows the split"],
          ["Carry best i-part", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Score of a pair i &lt; j that <b>splits into f(i) + g(j)</b> → carry the best f(i) while scanning j.",
 "edges": "n = 2 · equal values · the best i isn't always the largest value (distance matters).",
 "related": "#121 Best Time to Buy and Sell Stock · #1131 Maximum of Absolute Value Expression · #2016 Maximum Difference Between Increasing Elements",
 "recall": "best = max(best, bestI + v[j] − j); bestI = max(bestI, v[j] + j). O(n), O(1).",
}

MAX_PRODUCT = {
 "id": "maximum-product-subarray", "lc": 152, "title": "Maximum Product Subarray", "diff": "Medium",
 "tags": ["Kadane variant", "Track max and min"], "tech": "Negatives swap max and min",
 "problem": ["Return the largest product of any non-empty contiguous subarray.",
             "With products, a very negative running value can become the best one after another negative number. So carry both the largest and the smallest product ending here."],
 "bullets": ["1 ≤ n ≤ 2 × 10⁴; −10 ≤ nums[i] ≤ 10.", "Every subarray product fits in 32 bits."],
 "example": "[2, 3, -2, 4] → 6   ([2, 3])\n[-2, 0, -1]   → 0\n[-2, 3, -4]   → 24  (all three)",
 "example_note": "Zeros reset everything; negatives flip.",
 "approaches": [
  {"title": "Product from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each start, multiply forward and keep the best.",
   "steps": ["product *= nums[j]; best = max."],
   "note": "Quadratic.",
   "code": """func maxProduct(_ nums: [Int]) -> Int {
    var best = Int.min
    for i in nums.indices {
        var product = 1
        for j in i..<nums.count {
            product *= nums[j]
            best = max(best, product)
        }
    }
    return best
}"""},
  {"title": "Scan from both ends, reset at zero", "time": "O(n)", "space": "O(1)",
   "intuition": "between zeros, the best product is a prefix or a suffix of that stretch: with an odd number of negatives, drop everything up to the first or after the last. Scanning left-to-right and right-to-left covers both.",
   "steps": ["Running product; restart after a 0.", "Do it forwards and backwards.", "Best of all running products (and the elements)."],
   "note": "A neat observation-based solution.",
   "code": """func maxProduct(_ nums: [Int]) -> Int {
    var best = nums.max()!  // covers a lone 0 or negative
    var product = 1
    for x in nums {
        product = product == 0 ? x : product * x
        best = max(best, product)
    }
    product = 1
    for x in nums.reversed() {
        product = product == 0 ? x : product * x
        best = max(best, product)
    }
    return best
}"""},
  {"title": "Kadane with max and min", "time": "O(n)", "space": "O(1)",
   "intuition": "hi = largest product ending here, lo = smallest. A negative x turns the smallest into the largest, so swap them first; then extend or restart as in Kadane.",
   "steps": ["x &lt; 0 → swap(hi, lo).", "hi = max(x, hi · x); lo = min(x, lo · x).", "best = max(best, hi)."],
   "note": "The standard answer.",
   "code": """func maxProduct(_ nums: [Int]) -> Int {
    var hi = nums[0], lo = nums[0], best = nums[0]
    for x in nums.dropFirst() {
        if x < 0 { swap(&hi, &lo) }  // sign flip
        hi = max(x, hi * x)
        lo = min(x, lo * x)
        best = max(best, hi)
    }
    return best
}""",
   "why": "<b>Why keep the minimum?</b> −24 is useless now, but times −2 it becomes 48. The minimum is the only value that can turn into the new maximum."},
 ],
 "dry": {"intro": "nums = <code>[-2, 3, -4]</code> · approach 3",
  "headers": ["x", "Swap?", "hi", "lo", "best"],
  "rows": [["−2","start","−2","−2","−2"],["3","no","3","−6","3"],["−4","yes (hi −6, lo 3)","24","−12","24 ✓"]],
  "hit": 2, "note": "−6 from the previous step becomes 24."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Two-way scan", "O(n)", "O(1)", "Prefix / suffix insight"],
          ["Max and min", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Kadane on <b>products</b> → carry both max and min; swap on a negative.",
 "edges": "Zeros · a single negative → itself · two negatives multiply to a positive · all zeros.",
 "related": "#53 Maximum Subarray · #713 Subarray Product Less Than K · #1567 Maximum Length of Subarray With Positive Product",
 "recall": "If x < 0 swap(hi, lo); hi = max(x, hi·x); lo = min(x, lo·x); best = max(best, hi). O(n).",
}

CIRCULAR = {
 "id": "maximum-sum-circular", "lc": 918, "title": "Maximum Sum Circular Subarray", "diff": "Medium",
 "tags": ["Kadane variant", "Total − min"], "tech": "max(normal, total − min)",
 "problem": ["The array is circular: the end wraps to the start. Return the largest sum of a non-empty subarray, using each element at most once.",
             "A wrapping subarray leaves out one ordinary block in the middle. So the best wrap is the total minus the smallest middle block."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; −3 × 10⁴ ≤ nums[i] ≤ 3 × 10⁴."],
 "example": "[1, -2, 3, -2] → 3\n[5, -3, 5]     → 10  (5 + 5, wrapping)\n[-3, -2, -3]   → -2",
 "example_note": "All negative: total − min would be the empty subarray, which isn't allowed.",
 "approaches": [
  {"title": "Every start, every length", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, walk up to n elements with index (i + len) % n.",
   "steps": ["Running sum around the circle.", "Keep the max."],
   "note": "Quadratic.",
   "code": """func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = Int.min
    for i in 0..<n {
        var sum = 0
        for len in 0..<n {
            sum += nums[(i + len) % n]
            best = max(best, sum)
        }
    }
    return best
}"""},
  {"title": "Prefix + best suffix", "time": "O(n)", "space": "O(n)",
   "intuition": "a wrapping subarray = a prefix nums[0…i] plus a suffix starting after i. Precompute the best suffix sum from each index; combine with running prefix sums. Compare with plain Kadane.",
   "steps": ["bestSuffix[i] = max suffix sum starting at ≥ i.", "For each i: prefix(0…i) + bestSuffix[i + 1].", "Answer = max(Kadane, best wrap)."],
   "note": "Spells out what \"wrapping\" means.",
   "code": """func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    let n = nums.count
    var cur = nums[0], normal = nums[0]  // plain Kadane
    for x in nums.dropFirst() { cur = max(x, cur + x); normal = max(normal, cur) }
    var bestSuffix = [Int](repeating: Int.min, count: n + 1)
    var suffix = 0
    for i in stride(from: n - 1, through: 0, by: -1) {
        suffix += nums[i]
        bestSuffix[i] = max(bestSuffix[i + 1], suffix)
    }
    var best = normal, prefix = 0
    for i in 0..<(n - 1) {
        prefix += nums[i]
        best = max(best, prefix + bestSuffix[i + 1])
    }
    return best
}"""},
  {"title": "Total minus the minimum subarray", "time": "O(n)", "space": "O(1)",
   "intuition": "run Kadane for the max and, in the same pass, for the min. The best wrap is total − min. If every number is negative, the max is the answer (the wrap would be empty).",
   "steps": ["Max Kadane and min Kadane together.", "maxSum &lt; 0 → return maxSum.", "Else max(maxSum, total − minSum)."],
   "note": "One pass, four variables.",
   "code": """func maxSubarraySumCircular(_ nums: [Int]) -> Int {
    var curMax = 0, maxSum = Int.min
    var curMin = 0, minSum = Int.max
    var total = 0
    for x in nums {
        curMax = max(x, curMax + x); maxSum = max(maxSum, curMax)
        curMin = min(x, curMin + x); minSum = min(minSum, curMin)
        total += x
    }
    return maxSum < 0 ? maxSum : max(maxSum, total - minSum)
}""",
   "why": "<b>Why check maxSum &lt; 0?</b> When everything is negative, the minimum subarray is the whole array and total − min = 0, which would mean choosing nothing."},
 ],
 "dry": {"intro": "nums = <code>[5, -3, 5]</code> · approach 3",
  "headers": ["x", "curMax", "maxSum", "curMin", "minSum", "total"],
  "rows": [["5","5","5","5","5","5"],["−3","2","5","−3","−3","2"],["5","7","7","2","−3","7"]],
  "hit": 2, "note": "max(7, 7 − (−3)) = 10: the wrap [5, | 5] skips −3."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix + best suffix", "O(n)", "O(n)", "Explicit wrap"],
          ["Total − min", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Max subarray on a <b>circle</b> → max(normal Kadane, total − min Kadane), unless all negative.",
 "edges": "All negative → max element · single element · the whole array is the best (no wrap needed).",
 "related": "#53 Maximum Subarray · #2134 Minimum Swaps to Group All 1's Together II · #1423 Maximum Points You Can Obtain from Cards",
 "recall": "One pass: max Kadane, min Kadane, total. All negative → maxSum; else max(maxSum, total − minSum).",
}

TURBULENT = {
 "id": "longest-turbulent-subarray", "lc": 978, "title": "Longest Turbulent Subarray", "diff": "Medium",
 "tags": ["Kadane variant", "Two states"], "tech": "Up-length and down-length",
 "problem": ["A subarray is <b>turbulent</b> if the comparison sign flips between every pair of neighbours (up, down, up… or down, up, down…). Return the length of the longest one.",
             "Like a zigzag hiking trail: each step must change direction. Track the longest zigzag ending with an up-step and the longest ending with a down-step."],
 "bullets": ["1 ≤ n ≤ 4 × 10⁴; 0 ≤ arr[i] ≤ 10⁹.", "Equal neighbours break the zigzag."],
 "example": "[9, 4, 2, 10, 7, 8, 8, 1, 9] → 5\n  ([4, 2, 10, 7, 8])\n[4, 8, 12, 16] → 2\n[100] → 1",
 "example_note": "Any single element is turbulent; two different neighbours are too.",
 "approaches": [
  {"title": "Extend from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend while the direction keeps flipping.",
   "steps": ["Stop on equal neighbours or two steps in the same direction.", "Record the length."],
   "note": "Quadratic.",
   "code": """func maxTurbulenceSize(_ arr: [Int]) -> Int {
    var best = 1
    for i in arr.indices {
        var j = i
        while j + 1 < arr.count && arr[j + 1] != arr[j] {
            if j > i && (arr[j] > arr[j - 1]) == (arr[j + 1] > arr[j]) {
                break  // same direction twice
            }
            j += 1
        }
        best = max(best, j - i + 1)
    }
    return best
}"""},
  {"title": "DP arrays: up[i] and down[i]", "time": "O(n)", "space": "O(n)",
   "intuition": "up[i] = longest turbulent run ending at i with an up-step into i; down[i] likewise. An up-step extends a run that ended with a down-step, and vice versa.",
   "steps": ["arr[i] &gt; arr[i − 1] → up[i] = down[i − 1] + 1.", "arr[i] &lt; arr[i − 1] → down[i] = up[i − 1] + 1.", "Equal → both 1."],
   "note": "The state machine written out.",
   "code": """func maxTurbulenceSize(_ arr: [Int]) -> Int {
    let n = arr.count
    var up = [Int](repeating: 1, count: n), down = up
    for i in stride(from: 1, to: n, by: 1) {
        if arr[i] > arr[i - 1] { up[i] = down[i - 1] + 1 }
        else if arr[i] < arr[i - 1] { down[i] = up[i - 1] + 1 }
    }
    return max(up.max()!, down.max()!)
}"""},
  {"title": "Two counters", "time": "O(n)", "space": "O(1)",
   "intuition": "only the previous up and down lengths are needed. Like Kadane: extend the opposite state, or restart at 1.",
   "steps": ["Up-step: (up, down) = (down + 1, 1).", "Down-step: (up, down) = (1, up + 1).", "Equal: both 1."],
   "note": "Tuple assignment keeps the old values on the right-hand side.",
   "code": """func maxTurbulenceSize(_ arr: [Int]) -> Int {
    var up = 1, down = 1, best = 1
    for i in arr.indices.dropFirst() {
        if arr[i] > arr[i - 1] {
            (up, down) = (down + 1, 1)
        } else if arr[i] < arr[i - 1] {
            (up, down) = (1, up + 1)
        } else {
            (up, down) = (1, 1)
        }
        best = max(best, up, down)
    }
    return best
}""",
   "why": "<b>Swift detail:</b> <code>(up, down) = (down + 1, 1)</code> evaluates the right side first, so no temporary variable is needed."},
 ],
 "dry": {"intro": "arr = <code>[9, 4, 2, 10, 7, 8, 8, 1, 9]</code> · approach 3",
  "headers": ["x", "Step", "up", "down", "best"],
  "rows": [["4","down","1","2","2"],["2","down","1","2","2"],["10","up","3","1","3"],["7","down","1","4","4"],["8","up","5","1","5"],["8, 1, 9","equal, down, up","…","…","5 ✓"]],
  "hit": 5, "note": "The two 8s reset both counters."},
 "side": [["Extend from each start", "O(n²)", "O(1)", "Opening answer"],
          ["up / down arrays", "O(n)", "O(n)", "Shows the states"],
          ["Two counters", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Longest run where each step must <b>alternate</b> → two Kadane-style states (ended up / ended down).",
 "edges": "n = 1 → 1 · all equal → 1 · strictly monotone → 2 · equal neighbours reset.",
 "related": "#376 Wiggle Subsequence · #53 Maximum Subarray · #674 Longest Continuous Increasing Subsequence",
 "recall": "Up: (up, down) = (down + 1, 1); down: (1, up + 1); equal: (1, 1); best = max. O(n).",
}

ONE_DELETION = {
 "id": "max-subarray-one-deletion", "lc": 1186, "title": "Maximum Subarray Sum with One Deletion", "diff": "Medium",
 "tags": ["Kadane variant", "Two-state DP"], "tech": "keep / deleted-one states",
 "problem": ["Choose a non-empty subarray and optionally delete <b>at most one</b> element from it; the result must stay non-empty. Return the largest possible sum.",
             "Like Kadane with one \"skip\" token: track the best run ending here without using the token, and the best run ending here having used it."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁴ ≤ arr[i] ≤ 10⁴."],
 "example": "[1, -2, 0, 3]   → 4   (delete −2)\n[1, -2, -2, 3]  → 3\n[-1, -1, -1, -1] → -1",
 "example_note": "You can't delete the only element of a subarray.",
 "approaches": [
  {"title": "Try deleting each element, run Kadane", "time": "O(n²)", "space": "O(n)",
   "intuition": "Kadane with no deletion, then Kadane once per possible deletion.",
   "steps": ["best = Kadane(arr).", "For each k: Kadane(arr without k)."],
   "note": "n Kadane passes.",
   "code": """func maximumSum(_ arr: [Int]) -> Int {
    func kadane(_ a: [Int]) -> Int {
        var cur = a[0], best = a[0]
        for x in a.dropFirst() { cur = max(x, cur + x); best = max(best, cur) }
        return best
    }
    var best = kadane(arr)
    for k in arr.indices where arr.count > 1 {
        var rest = arr
        rest.remove(at: k)
        best = max(best, kadane(rest))
    }
    return best
}"""},
  {"title": "Best ending before + best starting after", "time": "O(n)", "space": "O(n)",
   "intuition": "deleting index i joins the best run ending at i − 1 with the best run starting at i + 1. Precompute both with Kadane from each side.",
   "steps": ["endHere[i] (left to right Kadane).", "startHere[i] (right to left).", "best = max(max(endHere), endHere[i − 1] + startHere[i + 1])."],
   "note": "Clear and linear.",
   "code": """func maximumSum(_ arr: [Int]) -> Int {
    let n = arr.count
    var endHere = arr, startHere = arr
    for i in stride(from: 1, to: n, by: 1) {
        endHere[i] = max(arr[i], endHere[i - 1] + arr[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        startHere[i] = max(arr[i], startHere[i + 1] + arr[i])
    }
    var best = endHere.max()!  // no deletion
    for i in stride(from: 1, to: n - 1, by: 1) {
        best = max(best, endHere[i - 1] + startHere[i + 1])
    }
    return best
}"""},
  {"title": "Two-state Kadane", "time": "O(n)", "space": "O(1)",
   "intuition": "keep = best sum ending here with no deletion; deleted = best ending here with one deletion used. deleted either deletes x (takes the old keep) or extends an earlier deletion with x.",
   "steps": ["deleted = max(deleted + x, keep_old).", "keep = max(x, keep + x).", "best = max(best, keep, deleted)."],
   "note": "Update deleted before keep: it needs the old keep.",
   "code": """func maximumSum(_ arr: [Int]) -> Int {
    var keep = arr[0]        // no deletion yet
    var deleted = Int.min / 2  // one deletion used
    var best = arr[0]
    for x in arr.dropFirst() {
        deleted = max(deleted + x, keep)  // extend, or delete x
        keep = max(x, keep + x)
        best = max(best, keep, deleted)
    }
    return best
}""",
   "why": "<b>Why Int.min / 2?</b> deleted is impossible at index 0 (deleting the only element leaves nothing). Half of Int.min means \"very small\" and adding x can't overflow."},
 ],
 "dry": {"intro": "arr = <code>[1, -2, 0, 3]</code> · approach 3",
  "headers": ["x", "deleted", "keep", "best"],
  "rows": [["1","impossible","1","1"],["−2","max(−∞, 1) = 1 (delete −2)","−1","1"],["0","max(1 + 0, −1) = 1","0","1"],["3","max(1 + 3, 0) = 4","3","4 ✓"]],
  "hit": 3, "mono": [1], "note": "[1, 0, 3] after deleting −2."},
 "side": [["Delete each + Kadane", "O(n²)", "O(n)", "Opening answer"],
          ["End / start arrays", "O(n)", "O(n)", "Clear"],
          ["Two-state Kadane", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Kadane plus <b>one allowed exception</b> → two states: not used yet / used.",
 "edges": "All negative → max element · deleting the only element isn't allowed · no deletion needed.",
 "related": "#53 Maximum Subarray · #487 Max Consecutive Ones II · #1749 Maximum Absolute Sum of Any Subarray",
 "recall": "deleted = max(deleted + x, keep); keep = max(x, keep + x); best = max(best, keep, deleted). O(n).",
}

ABS_SUM = {
 "id": "max-absolute-sum", "lc": 1749, "title": "Maximum Absolute Sum of Any Subarray", "diff": "Medium",
 "tags": ["Kadane max + min", "Prefix range"], "tech": "max prefix − min prefix",
 "problem": ["Return the largest <b>absolute value</b> of any subarray sum (an empty subarray counts as 0).",
             "Either the most positive or the most negative subarray wins. Even simpler: a subarray sum is the gap between two prefix sums, so take the highest prefix minus the lowest."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴."],
 "example": "[1, -3, 2, 3, -4]   → 5   ([2, 3])\n[2, -5, 1, -4, 3, -2] → 8\n  ([-5, 1, -4])",
 "example_note": "|−8| beats the best positive sum.",
 "approaches": [
  {"title": "Running sum from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each start, extend and track |sum|.",
   "steps": ["best = max(best, abs(sum))."],
   "note": "Quadratic.",
   "code": """func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            best = max(best, abs(sum))
        }
    }
    return best
}"""},
  {"title": "Kadane for max and min together", "time": "O(n)", "space": "O(1)",
   "intuition": "the answer is max(largest subarray sum, −smallest subarray sum). Run both Kadanes in one pass; starting at 0 allows the empty subarray.",
   "steps": ["curMax = max(x, curMax + x).", "curMin = min(x, curMin + x).", "best = max(best, curMax, −curMin)."],
   "note": "Reuses the Circular Subarray pass.",
   "code": """func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var curMax = 0, curMin = 0, best = 0
    for x in nums {
        curMax = max(x, curMax + x)
        curMin = min(x, curMin + x)
        best = max(best, curMax, -curMin)
    }
    return best
}"""},
  {"title": "Highest prefix minus lowest prefix", "time": "O(n)", "space": "O(1)",
   "intuition": "every subarray sum is prefix[j] − prefix[i]. Its absolute value is largest when the two prefixes are the highest and lowest seen; order doesn't matter because we take the absolute value.",
   "steps": ["Running prefix sum, starting at 0.", "Track its max and min.", "Return max − min."],
   "note": "No Kadane at all.",
   "code": """func maxAbsoluteSum(_ nums: [Int]) -> Int {
    var prefix = 0, hi = 0, lo = 0  // include the empty prefix
    for x in nums {
        prefix += x
        hi = max(hi, prefix)
        lo = min(lo, prefix)
    }
    return hi - lo
}""",
   "why": "<b>Why can we ignore which comes first?</b> If the high prefix comes after the low one, that subarray has a big positive sum; if before, a big negative sum. Either way its absolute value is hi − lo."},
 ],
 "dry": {"intro": "nums = <code>[2, -5, 1, -4, 3, -2]</code> · approach 3",
  "headers": ["x", "prefix", "hi", "lo"],
  "rows": [["2","2","2","0"],["−5","−3","2","−3"],["1","−2","2","−3"],["−4","−6","2","−6"],["3, −2","−3, −5","2","−6 → 2 − (−6) = 8 ✓"]],
  "hit": 4, "note": "The subarray between prefix 2 (after index 0) and prefix −6 (after index 3) is [−5, 1, −4]."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Max + min Kadane", "O(n)", "O(1)", "Kadane view"],
          ["Prefix max − min", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Largest <b>|subarray sum|</b> → max prefix − min prefix (or max and min Kadane).",
 "edges": "All positive → total · all negative → |total| · include prefix 0 (empty prefix).",
 "related": "#53 Maximum Subarray · #918 Maximum Sum Circular Subarray · #121 Best Time to Buy and Sell Stock",
 "recall": "prefix += x; hi = max, lo = min (both start at 0); answer hi − lo. O(n), O(1).",
}

_BY_ID = {**_REUSED, **{p["id"]: p for p in (MAX_SUBARRAY, SIGHTSEEING, MAX_PRODUCT, CIRCULAR,
                                               TURBULENT, ONE_DELETION, ABS_SUM)}}

TOPIC = {
    "num": "07",
    "name": "Kadane's Algorithm",
    "slug": "kadane",
    "lead": "Scan once, keeping the best answer that <b>ends at the current index</b>: extend the previous one or restart here. Variants carry extra states: a minimum for products, a deletion token, an up/down direction, or the best left part of a pair.",
    "subtopics": [
        {"name": "Classic Kadane",
         "spot": "best contiguous sum, or the best pair (buy, sell) / (i, j) in one left-to-right pass.",
         "move": "carry the best value ending here (or the best left part so far); update the answer at every step.",
         "template": """var cur = a[0], best = a[0]
for x in a.dropFirst() {
    cur = max(x, cur + x)  // extend or restart
    best = max(best, cur)
}""",
         "ids": ["stock-1", "maximum-subarray", "stock-2", "best-sightseeing-pair"]},
        {"name": "Kadane Variants",
         "spot": "Kadane plus a twist: products, a circular array, alternating steps, one deletion, absolute values.",
         "move": "add one more state (min product, min sum, up/down, deletion used) and update the states together each step.",
         "template": """// e.g. products: track both extremes
if x < 0 { swap(&hi, &lo) }
hi = max(x, hi * x)
lo = min(x, lo * x)
best = max(best, hi)""",
         "ids": ["maximum-product-subarray", "maximum-sum-circular", "longest-turbulent-subarray",
                 "max-subarray-one-deletion", "max-absolute-sum"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
