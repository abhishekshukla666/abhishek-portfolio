# Prefix Sum problems (13 new). Tested via /home/claude/tests/ps_ports.py.

RUNNING_SUM = {
 "id": "running-sum", "lc": 1480, "title": "Running Sum of 1d Array", "diff": "Easy",
 "tags": ["Prefix sum", "In place"], "tech": "Each value adds the previous total",
 "problem": ["Return the running sum: <code>result[i] = nums[0] + … + nums[i]</code>.",
             "Like a bank balance after each transaction: the new balance is the old balance plus today's amount."],
 "bullets": ["1 ≤ n ≤ 1000; −10⁶ ≤ nums[i] ≤ 10⁶."],
 "example": "[1, 2, 3, 4]    → [1, 3, 6, 10]\n[1, 1, 1, 1, 1] → [1, 2, 3, 4, 5]\n[3, 1, 2, 10, 1] → [3, 4, 6, 16, 17]",
 "example_note": "This array is the prefix sum the rest of the topic builds on.",
 "approaches": [
  {"title": "Sum each prefix from scratch", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each i, add up nums[0…i] again.",
   "steps": ["result[i] = sum of nums[...i]."],
   "note": "Ignores that each total extends the previous one.",
   "code": """func runningSum(_ nums: [Int]) -> [Int] {
    nums.indices.map { nums[...$0].reduce(0, +) }
}"""},
  {"title": "Carry a running total", "time": "O(n)", "space": "O(n)",
   "intuition": "keep one total; add each value and append it.",
   "steps": ["sum += x; append sum."],
   "note": "One pass into a new array.",
   "code": """func runningSum(_ nums: [Int]) -> [Int] {
    var result: [Int] = [], sum = 0
    result.reserveCapacity(nums.count)
    for x in nums {
        sum += x
        result.append(sum)
    }
    return result
}"""},
  {"title": "In place: add the previous slot", "time": "O(n)", "space": "O(1) extra",
   "intuition": "a[i] += a[i − 1] turns the array into its own running sum, left to right.",
   "steps": ["For i from 1: a[i] += a[i − 1]."],
   "note": "No extra array beyond the copy LeetCode already gives you.",
   "code": """func runningSum(_ nums: [Int]) -> [Int] {
    var a = nums  // parameters are immutable in Swift
    for i in a.indices.dropFirst() {
        a[i] += a[i - 1]
    }
    return a
}""",
   "why": "<b>Swift note:</b> the standard library has no <code>scan</code>; <code>reduce(into:)</code> can build it: <code>nums.reduce(into: []) { $0.append(($0.last ?? 0) + $1) }</code>."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 4]</code> · approach 3",
  "headers": ["i", "a[i − 1]", "a[i] after", "Array"],
  "rows": [["1","1","2 + 1 = 3","[1, 3, 3, 4]"],["2","3","3 + 3 = 6","[1, 3, 6, 4]"],["3","6","4 + 6 = 10","[1, 3, 6, 10] ✓"]],
  "hit": 2, "mono": [3], "note": "Each step uses the slot just finished."},
 "side": [["From scratch", "O(n²)", "O(n)", "Opening answer"],
          ["Running total", "O(n)", "O(n)", "Keep the input"],
          ["In place", "O(n)", "O(1) extra", "Default answer"]],
 "trigger": "\"Total so far at each position\" → <b>running sum</b>; the foundation of every prefix-sum trick.",
 "edges": "n = 1 · negatives · values up to 10⁶ × 1000 fit easily.",
 "related": "#303 Range Sum Query - Immutable · #724 Find Pivot Index · #2574 Left and Right Sum Differences",
 "recall": "For i from 1: a[i] += a[i − 1]. O(n), O(1) extra.",
}

RANGE_SUM = {
 "id": "range-sum-query", "lc": 303, "title": "Range Sum Query - Immutable", "diff": "Easy",
 "tags": ["Design", "Prefix sum"], "tech": "prefix[r + 1] − prefix[l]",
 "problem": ["Build <code>NumArray(nums)</code> answering many <code>sumRange(left, right)</code> queries: the sum of nums[left…right] inclusive. The array never changes.",
             "Like an odometer: to know the distance between two stops, subtract the readings instead of re-driving the road."],
 "bullets": ["1 ≤ n ≤ 10⁴; up to 10⁴ queries.", "Pay once in init so each query is cheap."],
 "example": "nums = [-2, 0, 3, -5, 2, -1]\nsumRange(0, 2) → 1\nsumRange(2, 5) → -1\nsumRange(0, 5) → -3",
 "example_note": "Inclusive on both ends.",
 "approaches": [
  {"title": "Loop for every query", "time": "O(n) per query", "space": "O(1)",
   "intuition": "store the array; add up the range each time.",
   "steps": ["sumRange: reduce nums[left...right]."],
   "note": "10⁴ queries × 10⁴ values = 10⁸.",
   "code": """class NumArray {
    private let nums: [Int]
    init(_ nums: [Int]) { self.nums = nums }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        nums[left...right].reduce(0, +)
    }
}"""},
  {"title": "Precompute every answer", "time": "O(n²) init, O(1) query", "space": "O(n²)",
   "intuition": "fill a table of all (i, j) sums once; queries are lookups.",
   "steps": ["For each i, extend j and store the running sum.", "sumRange: table[left][right]."],
   "note": "10⁸ Ints of memory at n = 10⁴: impractical.",
   "code": """class NumArray {
    private var table: [[Int]]
    init(_ nums: [Int]) {
        let n = nums.count
        table = Array(repeating: Array(repeating: 0, count: n),
                      count: n)
        for i in 0..<n {
            var sum = 0
            for j in i..<n { sum += nums[j]; table[i][j] = sum }
        }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        table[left][right]
    }
}"""},
  {"title": "Prefix sums", "time": "O(n) init, O(1) query", "space": "O(n)",
   "intuition": "prefix[i] = sum of the first i values (prefix[0] = 0). The range is everything up to right minus everything before left.",
   "steps": ["prefix has n + 1 entries.", "sumRange = prefix[right + 1] − prefix[left]."],
   "note": "The extra leading 0 removes the left == 0 special case.",
   "code": """class NumArray {
    private var prefix = [0]  // prefix[i] = sum of first i
    init(_ nums: [Int]) {
        for x in nums { prefix.append(prefix.last! + x) }
    }

    func sumRange(_ left: Int, _ right: Int) -> Int {
        prefix[right + 1] - prefix[left]
    }
}""",
   "why": "<b>Follow-up, if values change:</b> prefix sums break (an update shifts O(n) entries). Use a Fenwick tree or segment tree: O(log n) for both updates and queries (#307)."},
 ],
 "dry": {"intro": "nums = <code>[-2, 0, 3, -5, 2, -1]</code> · approach 3",
  "headers": ["Query", "prefix[r + 1]", "prefix[l]", "Answer"],
  "rows": [["(0, 2)","prefix[3] = 1","prefix[0] = 0","1"],["(2, 5)","prefix[6] = −3","prefix[2] = −2","−1"],["(0, 5)","prefix[6] = −3","prefix[0] = 0","−3 ✓"]],
  "hit": 2, "note": "prefix = [0, −2, −2, 1, −4, −2, −3]."},
 "side": [["Loop per query", "O(n) / query", "O(1)", "Few queries"],
          ["All answers", "O(1) / query", "O(n²)", "Tiny n"],
          ["Prefix sums", "O(1) / query", "O(n)", "Default answer"]],
 "trigger": "<b>Many range-sum queries</b> on a fixed array → prefix sums with a leading 0.",
 "edges": "left == right · left == 0 (the leading 0 handles it) · negatives · updates → Fenwick tree.",
 "related": "#304 Range Sum Query 2D - Immutable · #307 Range Sum Query - Mutable · #560 Subarray Sum Equals K",
 "recall": "prefix = [0] + running sums; sumRange(l, r) = prefix[r + 1] − prefix[l]. O(1) per query.",
}

PIVOT_INDEX = {
 "id": "find-pivot-index", "lc": 724, "title": "Find Pivot Index", "diff": "Easy",
 "tags": ["Prefix sum", "Total minus left"], "tech": "right = total − left − x",
 "problem": ["Return the leftmost index where the sum of everything to its left equals the sum of everything to its right (both exclude it), or −1.",
             "Like balancing a seesaw on one plank: the weight on each side must match. Knowing the total, the right side is whatever isn't left or under you."],
 "bullets": ["1 ≤ n ≤ 10⁴; −1000 ≤ nums[i] ≤ 1000.", "An empty side sums to 0."],
 "example": "[1, 7, 3, 6, 5, 6] → 3\n  (1 + 7 + 3 = 11 = 5 + 6)\n[1, 2, 3]          → -1\n[2, 1, -1]         → 0",
 "example_note": "In [2, 1, −1], index 0 has left 0 and right 1 + (−1) = 0.",
 "approaches": [
  {"title": "Sum both sides for each index", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each i, add up the left part and the right part.",
   "steps": ["left = sum(nums[..&lt;i]); right = sum(nums[(i + 1)...]).", "Equal → return i."],
   "note": "Re-sums almost everything each time.",
   "code": """func pivotIndex(_ nums: [Int]) -> Int {
    for i in nums.indices {
        let left = nums[..<i].reduce(0, +)
        let right = nums[(i + 1)...].reduce(0, +)
        if left == right { return i }
    }
    return -1
}"""},
  {"title": "Left and right sum arrays", "time": "O(n)", "space": "O(n)",
   "intuition": "precompute the sum strictly left of each index and strictly right of it.",
   "steps": ["left[i] = left[i − 1] + nums[i − 1].", "right[i] = right[i + 1] + nums[i + 1].", "First i with left[i] == right[i]."],
   "note": "Two extra arrays.",
   "code": """func pivotIndex(_ nums: [Int]) -> Int {
    let n = nums.count
    var left = [Int](repeating: 0, count: n), right = left
    for i in stride(from: 1, to: n, by: 1) {
        left[i] = left[i - 1] + nums[i - 1]
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        right[i] = right[i + 1] + nums[i + 1]
    }
    return nums.indices.first { left[$0] == right[$0] } ?? -1
}"""},
  {"title": "Total and a running left sum", "time": "O(n)", "space": "O(1)",
   "intuition": "right = total − left − nums[i], so only the left sum needs tracking.",
   "steps": ["total = sum of all.", "left == total − left − x → return i.", "left += x."],
   "note": "Check before adding x: the pivot belongs to neither side.",
   "code": """func pivotIndex(_ nums: [Int]) -> Int {
    let total = nums.reduce(0, +)
    var left = 0
    for (i, x) in nums.enumerated() {
        if left == total - left - x { return i }
        left += x
    }
    return -1
}""",
   "why": "<b>Why <code>stride</code> in approach 2?</b> <code>1..&lt;n</code> crashes when n is 0 (here n ≥ 1, but <code>stride(from:to:by:)</code> is safe for any n)."},
 ],
 "dry": {"intro": "nums = <code>[1, 7, 3, 6, 5, 6]</code>, total = 28 · approach 3",
  "headers": ["i", "x", "left", "right = 28 − left − x", "Equal?"],
  "rows": [["0","1","0","27","no"],["1","7","1","20","no"],["2","3","8","17","no"],["3","6","11","11","yes → 3 ✓"]],
  "hit": 3, "note": "left is updated after the check."},
 "side": [["Sum both sides", "O(n²)", "O(1)", "Opening answer"],
          ["Left / right arrays", "O(n)", "O(n)", "Clear"],
          ["Total − left", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Left part vs right part at each index\" → <b>total − left − current</b> gives the right side.",
 "edges": "Pivot at index 0 or n − 1 (an empty side is 0) · negatives · several pivots → the leftmost.",
 "related": "#1991 Find the Middle Index in Array · #2574 Left and Right Sum Differences · #238 Product of Array Except Self",
 "recall": "total = sum; for each i: if left == total − left − x return i; left += x. O(n), O(1).",
}

SUBARRAY_SUM_K = {
 "id": "subarray-sum-equals-k", "lc": 560, "title": "Subarray Sum Equals K", "diff": "Medium",
 "tags": ["Prefix sum", "Hash map"], "tech": "Count earlier prefixes = sum − k",
 "problem": ["Count the contiguous subarrays whose sum equals <b>k</b>. Values can be <b>negative</b>.",
             "A subarray sum is \"total so far now\" minus \"total so far earlier\". So at each step, ask how many earlier running totals were exactly k less than the current one."],
 "bullets": ["1 ≤ n ≤ 2 × 10⁴; −1000 ≤ nums[i] ≤ 1000; −10⁷ ≤ k ≤ 10⁷.", "Negatives rule out a sliding window."],
 "example": "[1, 1, 1], k = 2 → 2\n[1, 2, 3], k = 3 → 2   ([1, 2], [3])\n[3, 4, 7, 2, -3, 1, 4, 2], k = 7\n→ 4",
 "example_note": "Zero-sum stretches can make many subarrays share a sum.",
 "approaches": [
  {"title": "Sum every subarray from scratch", "time": "O(n³)", "space": "O(1)",
   "intuition": "for every (i, j), add up nums[i…j] and compare with k.",
   "steps": ["Two loops for the ends, one to sum."],
   "note": "Hopeless at n = 2 × 10⁴.",
   "code": """func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        for j in i..<nums.count where nums[i...j].reduce(0, +) == k {
            count += 1
        }
    }
    return count
}"""},
  {"title": "Running sum from each start", "time": "O(n²)", "space": "O(1)",
   "intuition": "extending j by one adds one value, so keep the sum as you go.",
   "steps": ["sum = 0 per start.", "sum += nums[j]; sum == k → count."],
   "note": "Can't stop early: negatives can bring the sum back.",
   "code": """func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum == k { count += 1 }
        }
    }
    return count
}"""},
  {"title": "Prefix sums + a count map", "time": "O(n)", "space": "O(n)",
   "intuition": "sum(i…j) = prefix(j) − prefix(i − 1). For each j, count earlier prefixes equal to prefix(j) − k. Start the map with {0: 1}: the empty prefix.",
   "steps": ["sum += x.", "count += seen[sum − k].", "seen[sum] += 1."],
   "note": "Look up before inserting, or k = 0 would count empty subarrays.",
   "code": """func subarraySum(_ nums: [Int], _ k: Int) -> Int {
    var seen: [Int: Int] = [0: 1]  // prefix sum → times seen
    var sum = 0, count = 0
    for x in nums {
        sum += x
        count += seen[sum - k, default: 0]
        seen[sum, default: 0] += 1
    }
    return count
}""",
   "why": "<b>Why not a sliding window?</b> With negatives, growing the window can lower the sum and shrinking can raise it, so l and r can't move monotonically. Prefix differences don't care about signs."},
 ],
 "dry": {"intro": "nums = <code>[3, 4, 7, 2, -3, 1, 4, 2]</code>, k = 7 · approach 3",
  "headers": ["x", "sum", "sum − 7", "seen[sum − 7]", "count"],
  "rows": [["3","3","−4","0","0"],["4","7","0","1","1"],["7","14","7","1","2"],["2, −3","16, 13","9, 6","0","2"],["1","14","7","1","3"],["4","18","11","0","3"],["2","20","13","1","4 ✓"]],
  "hit": 6, "note": "[3, 4], [7], [7, 2, −3, 1] and [1, 4, 2]."},
 "side": [["From scratch", "O(n³)", "O(1)", "Opening answer"],
          ["Running sum per start", "O(n²)", "O(1)", "Small n"],
          ["Prefix + count map", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Count subarrays with sum k, <b>negatives allowed</b> → prefix sums + map of earlier prefixes (seeded with 0).",
 "edges": "k = 0 · negatives · seed {0: 1} for subarrays starting at index 0 · look up before inserting.",
 "related": "#974 Subarray Sums Divisible by K · #525 Contiguous Array · #1248 Count Number of Nice Subarrays",
 "recall": "seen = [0: 1]; sum += x; count += seen[sum − k]; seen[sum] += 1. O(n).",
}

CONTIGUOUS = {
 "id": "contiguous-array", "lc": 525, "title": "Contiguous Array", "diff": "Medium",
 "tags": ["Balance", "First index"], "tech": "Same balance twice = equal 0s and 1s",
 "problem": ["Binary array. Return the length of the longest contiguous subarray with <b>equal numbers of 0s and 1s</b>.",
             "Count 1 as a step up and 0 as a step down. A stretch with equal 0s and 1s starts and ends at the same height, so look for the farthest two points at the same height."],
 "bullets": ["1 ≤ n ≤ 10⁵."],
 "example": "[0, 1]       → 2\n[0, 1, 0]    → 2\n[0, 0, 1, 0, 0, 0, 1, 1] → 6",
 "example_note": "In the last one, [1, 0, 0, 0, 1, 1] at indices 2–7.",
 "approaches": [
  {"title": "Balance from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, keep balance (+1 for 1, −1 for 0); balance 0 means equal counts.",
   "steps": ["Reset balance per start.", "Balance 0 → record the length."],
   "note": "Quadratic.",
   "code": """func findMaxLength(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var balance = 0
        for j in i..<nums.count {
            balance += nums[j] == 1 ? 1 : -1
            if balance == 0 { best = max(best, j - i + 1) }
        }
    }
    return best
}"""},
  {"title": "First index of each balance (map)", "time": "O(n)", "space": "O(n)",
   "intuition": "if the running balance is the same at i and j, the stretch between them is balanced. Keep the first index of each balance; later matches give the longest stretch.",
   "steps": ["first = [0: −1].", "Balance seen → length i − first[b].", "Else store first[b] = i."],
   "note": "Only the first occurrence matters: it gives the longest stretch.",
   "code": """func findMaxLength(_ nums: [Int]) -> Int {
    var first: [Int: Int] = [0: -1]  // balance → first index
    var balance = 0, best = 0
    for (i, x) in nums.enumerated() {
        balance += x == 1 ? 1 : -1
        if let j = first[balance] {
            best = max(best, i - j)
        } else {
            first[balance] = i
        }
    }
    return best
}"""},
  {"title": "First index in an array of size 2n + 1", "time": "O(n)", "space": "O(n)",
   "intuition": "the balance stays within −n…n, so index an array by balance + n instead of hashing.",
   "steps": ["first[n] = −1 (balance 0).", "Same logic with balance + n as the index."],
   "note": "No hashing; faster in practice.",
   "code": """func findMaxLength(_ nums: [Int]) -> Int {
    let n = nums.count
    var first = [Int](repeating: -2, count: 2 * n + 1)  // −2: unseen
    first[n] = -1
    var balance = 0, best = 0
    for (i, x) in nums.enumerated() {
        balance += x == 1 ? 1 : -1
        if first[balance + n] != -2 {
            best = max(best, i - first[balance + n])
        } else {
            first[balance + n] = i
        }
    }
    return best
}""",
   "why": "<b>The general trick:</b> map values to ±1 and \"equal counts\" becomes \"subarray sum 0\". Then it's the prefix-sum + map pattern, keeping first indices for longest."},
 ],
 "dry": {"intro": "nums = <code>[0, 0, 1, 0, 0, 0, 1, 1]</code> · approach 2",
  "headers": ["i", "x", "Balance", "First seen", "Length", "best"],
  "rows": [["0, 1","0, 0","−1, −2","stored","—","0"],["2","1","−1","0","2","2"],["3","0","−2","1","2","2"],["4, 5","0, 0","−3, −4","stored","—","2"],["6","1","−3","4","2","2"],["7","1","−2","1","6","6 ✓"]],
  "hit": 5, "note": "Balance −2 at indices 1 and 7: indices 2–7 are balanced."},
 "side": [["Balance per start", "O(n²)", "O(1)", "Opening answer"],
          ["First index (map)", "O(n)", "O(n)", "Default answer"],
          ["First index (array)", "O(n)", "O(n)", "Faster constant"]],
 "trigger": "\"Equal count of two things\" → map to <b>+1 / −1</b>; longest zero-sum subarray via the <b>first index</b> of each prefix.",
 "edges": "All 0s or all 1s → 0 · balanced whole array → n · seed balance 0 at index −1.",
 "related": "#560 Subarray Sum Equals K · #325 Maximum Size Subarray Sum Equals k · #1124 Longest Well-Performing Interval",
 "recall": "balance ± 1; first = [0: −1]; if seen, best = max(i − first[b]) else first[b] = i. O(n).",
}

DIVISIBLE_K = {
 "id": "subarray-sums-divisible-by-k", "lc": 974, "title": "Subarray Sums Divisible by K", "diff": "Medium",
 "tags": ["Prefix remainder", "Counting"], "tech": "Equal remainders pair up",
 "problem": ["Count the non-empty subarrays whose sum is divisible by <b>k</b>. Values can be negative.",
             "Two running totals with the same remainder mod k differ by a multiple of k, so the stretch between them is divisible by k. Count pairs of equal remainders."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; −10⁴ ≤ nums[i] ≤ 10⁴; 2 ≤ k ≤ 10⁴."],
 "example": "[4, 5, 0, -2, -3, 1], k = 5 → 7\n[5], k = 9                  → 0",
 "example_note": "E.g. [5], [5, 0], [0], [−2, −3], [4, 5, 0, −2, −3, 1].",
 "approaches": [
  {"title": "Running sum from each start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend and test sum % k == 0.",
   "steps": ["sum += nums[j]; sum % k == 0 → count."],
   "note": "Quadratic.",
   "code": """func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum % k == 0 { count += 1 }
        }
    }
    return count
}"""},
  {"title": "Count map of prefix remainders", "time": "O(n)", "space": "O(k)",
   "intuition": "for each prefix, normalise its remainder into 0…k − 1 and add how many earlier prefixes had the same remainder.",
   "steps": ["seen = [0: 1].", "r = ((sum % k) + k) % k.", "count += seen[r]; seen[r] += 1."],
   "note": "Normalising fixes negative remainders.",
   "code": """func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var seen: [Int: Int] = [0: 1]
    var sum = 0, count = 0
    for x in nums {
        sum += x
        let r = ((sum % k) + k) % k  // Swift's % can be negative
        count += seen[r, default: 0]
        seen[r, default: 0] += 1
    }
    return count
}"""},
  {"title": "Array of k counters, running remainder", "time": "O(n + k)", "space": "O(k)",
   "intuition": "remainders are 0…k − 1, so a plain array replaces the dictionary; carry the remainder itself instead of the full sum.",
   "steps": ["seen[0] = 1.", "rem = ((rem + x) % k + k) % k.", "count += seen[rem]; seen[rem] += 1."],
   "note": "No hashing, and the running value stays small.",
   "code": """func subarraysDivByK(_ nums: [Int], _ k: Int) -> Int {
    var seen = [Int](repeating: 0, count: k)
    seen[0] = 1
    var rem = 0, count = 0
    for x in nums {
        rem = ((rem + x) % k + k) % k
        count += seen[rem]
        seen[rem] += 1
    }
    return count
}""",
   "why": "<b>Swift trap:</b> <code>%</code> keeps the sign of the left side, so −2 % 5 is −2, not 3. Without normalising, −2 and 3 would land in different buckets though they're the same remainder."},
 ],
 "dry": {"intro": "nums = <code>[4, 5, 0, -2, -3, 1]</code>, k = 5 · approach 3",
  "headers": ["x", "rem", "seen[rem] before", "count"],
  "rows": [["4","4","0","0"],["5","4","1","1"],["0","4","2","3"],["−2","2","0","3"],["−3","4","3","6"],["1","0","1 (the seed)","7 ✓"]],
  "hit": 5, "note": "Remainder 4 appears four times: 4 · 3 / 2 = 6 pairs, plus one from remainder 0."},
 "side": [["Each start", "O(n²)", "O(1)", "Opening answer"],
          ["Map of remainders", "O(n)", "O(k)", "Clear"],
          ["Array of remainders", "O(n + k)", "O(k)", "Default answer"]],
 "trigger": "Subarray sum <b>divisible by k</b> → equal prefix remainders; normalise negatives.",
 "edges": "Negative values (normalise %) · k larger than any sum · seed remainder 0.",
 "related": "#523 Continuous Subarray Sum · #560 Subarray Sum Equals K · #1590 Make Sum Divisible by P",
 "recall": "seen[0] = 1; rem = ((rem + x) % k + k) % k; count += seen[rem]; seen[rem]++. O(n).",
}

CONTINUOUS_SUM = {
 "id": "continuous-subarray-sum", "lc": 523, "title": "Continuous Subarray Sum", "diff": "Medium",
 "tags": ["Prefix remainder", "Length ≥ 2"], "tech": "Same remainder, at least 2 apart",
 "problem": ["Is there a subarray of <b>length ≥ 2</b> whose sum is a multiple of <b>k</b>? (0 counts as a multiple.)",
             "Same remainder trick as #974, with one twist: the two equal remainders must be at least two positions apart, so remember where each remainder first appeared."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ nums[i] ≤ 10⁹; 1 ≤ k ≤ 2³¹ − 1."],
 "example": "[23, 2, 4, 6, 7],  k = 6  → true\n  ([2, 4])\n[23, 2, 6, 4, 7],  k = 13 → false\n[5, 0, 0, 0],      k = 3  → true",
 "example_note": "[0, 0] sums to 0, a multiple of every k.",
 "approaches": [
  {"title": "Every subarray of length ≥ 2", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend at least one step and test divisibility.",
   "steps": ["sum = nums[i]; for j &gt; i: sum += nums[j]; sum % k == 0 → true."],
   "note": "Quadratic.",
   "code": """func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    for i in nums.indices {
        var sum = nums[i]
        for j in (i + 1)..<nums.count {
            sum += nums[j]
            if sum % k == 0 { return true }
        }
    }
    return false
}"""},
  {"title": "First index of each remainder", "time": "O(n)", "space": "O(min(n, k))",
   "intuition": "if the remainder at j equals the remainder at an earlier i, the stretch i + 1…j is a multiple of k. Keep the first index of each remainder and require j − i ≥ 2.",
   "steps": ["first = [0: −1].", "Seen → true if i − first[r] ≥ 2.", "Else store first[r] = i (never overwrite)."],
   "note": "Keeping the first index maximises the distance.",
   "code": """func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    var first: [Int: Int] = [0: -1]  // remainder → first index
    var rem = 0
    for (i, x) in nums.enumerated() {
        rem = (rem + x) % k  // values are non-negative
        if let j = first[rem] {
            if i - j >= 2 { return true }
        } else {
            first[rem] = i
        }
    }
    return false
}"""},
  {"title": "Set with a one-step delay", "time": "O(n)", "space": "O(min(n, k))",
   "intuition": "only remainders from at least two prefixes back may match. Insert the <b>previous</b> remainder after checking the current one, so the immediately preceding prefix is never in the Set yet.",
   "steps": ["rem = (rem + x) % k.", "rem in seen → true.", "Insert prev; prev = rem."],
   "note": "Enforces the length rule without storing indices.",
   "code": """func checkSubarraySum(_ nums: [Int], _ k: Int) -> Bool {
    var seen = Set<Int>(), prev = 0, rem = 0
    for x in nums {
        rem = (rem + x) % k
        if seen.contains(rem) { return true }
        seen.insert(prev)  // the prefix two steps back is now allowed
        prev = rem
    }
    return false
}""",
   "why": "<b>Why can't we overwrite first[r]?</b> A later index with the same remainder gives a shorter stretch; keeping the earliest keeps the length check as easy to pass as possible."},
 ],
 "dry": {"intro": "nums = <code>[23, 2, 4, 6, 7]</code>, k = 6 · approach 2",
  "headers": ["i", "x", "rem", "first[rem]", "Distance", "Result"],
  "rows": [["0","23","5","—","—","store 5 → 0"],["1","2","1","—","—","store 1 → 1"],["2","4","5","0","2","true ✓ ([2, 4])"]],
  "hit": 2, "note": "Remainder 5 repeats two steps later: 2 + 4 = 6."},
 "side": [["Every subarray", "O(n²)", "O(1)", "Opening answer"],
          ["First index map", "O(n)", "O(min(n, k))", "Default answer"],
          ["Delayed Set", "O(n)", "O(min(n, k))", "No indices needed"]],
 "trigger": "Multiple of k with a <b>minimum length</b> → prefix remainders, keep the <b>first index</b>, check the distance.",
 "edges": "Two zeros in a row → true · a single element divisible by k doesn't count · huge k (remainders just equal sums).",
 "related": "#974 Subarray Sums Divisible by K · #560 Subarray Sum Equals K · #1590 Make Sum Divisible by P",
 "recall": "first = [0: −1]; rem = (rem + x) % k; seen → true if i − first ≥ 2; else store i. O(n).",
}

POPULATION = {
 "id": "max-population-year", "lc": 1854, "title": "Maximum Population Year", "diff": "Easy",
 "tags": ["Difference array", "Sweep"], "tech": "+1 at birth, −1 at death",
 "problem": ["Each log is [birth, death]: the person is alive in years birth…death − 1. Return the <b>earliest year</b> with the most people alive.",
             "Like counting people in a building from a door log: +1 when someone enters, −1 when they leave. A running total over the years gives the head count each year."],
 "bullets": ["1 ≤ logs.count ≤ 100; 1950 ≤ birth &lt; death ≤ 2050."],
 "example": "[[1993, 1999], [2000, 2010]] → 1993\n[[1950, 1961], [1960, 1971],\n [1970, 1981]]               → 1960",
 "example_note": "Death year doesn't count: in 1961 the first person is gone.",
 "approaches": [
  {"title": "Count the living for every year", "time": "O(Y · n)", "space": "O(1)",
   "intuition": "for each year 1950…2050, count people with birth ≤ year &lt; death.",
   "steps": ["101 years × n logs.", "Strictly greater keeps the earliest year."],
   "note": "Fine here (101 × 100), but scales badly.",
   "code": """func maximumPopulation(_ logs: [[Int]]) -> Int {
    var bestYear = 1950, best = 0
    for year in 1950...2050 {
        let alive = logs.filter { $0[0] <= year && year < $0[1] }.count
        if alive > best { best = alive; bestYear = year }
    }
    return bestYear
}"""},
  {"title": "Sort events and sweep", "time": "O(n log n)", "space": "O(n)",
   "intuition": "turn logs into events (year, +1) and (year, −1); sort with deaths first on ties; keep a running count.",
   "steps": ["Events sorted by (year, delta).", "Running count; a new maximum records the year."],
   "note": "Works for any range of years.",
   "code": """func maximumPopulation(_ logs: [[Int]]) -> Int {
    let events = (logs.map { ($0[0], 1) } + logs.map { ($0[1], -1) })
        .sorted { $0 < $1 }  // tuples: year, then −1 before +1
    var alive = 0, best = 0, bestYear = 1950
    for (year, delta) in events {
        alive += delta
        if alive > best { best = alive; bestYear = year }
    }
    return bestYear
}"""},
  {"title": "Difference array over the years", "time": "O(n + Y)", "space": "O(Y)",
   "intuition": "years are a small fixed range. Add +1 at birth and −1 at death in an array of 101 slots; its running sum is the population each year.",
   "steps": ["diff[birth − 1950] += 1; diff[death − 1950] −= 1.", "Prefix-sum the years; first maximum wins."],
   "note": "No sorting.",
   "code": """func maximumPopulation(_ logs: [[Int]]) -> Int {
    var diff = [Int](repeating: 0, count: 102)  // 1950…2051
    for log in logs {
        diff[log[0] - 1950] += 1
        diff[log[1] - 1950] -= 1
    }
    var alive = 0, best = 0, bestYear = 1950
    for i in 0...100 {
        alive += diff[i]
        if alive > best { best = alive; bestYear = 1950 + i }
    }
    return bestYear
}""",
   "why": "<b>Why −1 at death (not death + 1)?</b> The range is half-open: alive through death − 1. With an inclusive range [l, r] you'd subtract at r + 1 instead."},
 ],
 "dry": {"intro": "logs = <code>[[1950, 1961], [1960, 1971], [1970, 1981]]</code> · approach 3",
  "headers": ["Year", "diff", "Alive", "best (year)"],
  "rows": [["1950","+1","1","1 (1950)"],["1960","+1","2","2 (1960)"],["1961","−1","1","2"],["1970","+1","2","2 (tie: keep 1960)"],["1971, 1981","−1, −1","1, 0","→ 1960 ✓"]],
  "hit": 4, "note": "Years with diff 0 are skipped in the table."},
 "side": [["Count per year", "O(Y · n)", "O(1)", "Opening answer"],
          ["Sorted events", "O(n log n)", "O(n)", "Unbounded years"],
          ["Difference array", "O(n + Y)", "O(Y)", "Default answer"]],
 "trigger": "Intervals over a <b>small fixed range</b>, \"busiest point\" → difference array, then a running sum.",
 "edges": "Half-open ranges (death year excluded) · ties → earliest year · one person.",
 "related": "#1094 Car Pooling · #370 Range Addition · #253 Meeting Rooms II",
 "recall": "diff[birth] += 1, diff[death] −= 1; running sum over years; first strict maximum. O(n + Y).",
}

RANGE_ADDITION = {
 "id": "range-addition", "lc": 370, "title": "Range Addition", "diff": "Medium",
 "tags": ["Difference array", "Range updates"], "tech": "+v at start, −v after end",
 "problem": ["Start with <code>length</code> zeros. Each update [start, end, inc] adds inc to every index start…end (inclusive). Return the final array.",
             "Like marking on a ruler where a change begins and where it stops, then reading the ruler once from left to right."],
 "bullets": ["1 ≤ length ≤ 10⁵; up to 10⁴ updates.", "LeetCode Premium."],
 "example": "length = 5\nupdates = [[1, 3, 2], [2, 4, 3],\n           [0, 2, -2]]\n→ [-2, 0, 3, 5, 3]",
 "example_note": "Each update touches a whole range; the trick touches two cells.",
 "approaches": [
  {"tier": "Brute force", "title": "Apply every update to its range", "time": "O(n · q)", "space": "O(1) extra",
   "intuition": "loop over each update's range and add.",
   "steps": ["For each update: a[start...end] += inc."],
   "note": "10⁹ steps in the worst case.",
   "code": """func getModifiedArray(_ length: Int,
                      _ updates: [[Int]]) -> [Int] {
    var a = [Int](repeating: 0, count: length)
    for u in updates {
        for i in u[0]...u[1] { a[i] += u[2] }
    }
    return a
}"""},
  {"tier": "Optimal", "title": "Difference array", "time": "O(n + q)", "space": "O(n)",
   "intuition": "record each update as +inc at start and −inc at end + 1. A running sum spreads every update over exactly its range.",
   "steps": ["diff[start] += inc; diff[end + 1] −= inc.", "Running sum over 0…length − 1."],
   "note": "One extra slot so end + 1 never goes out of bounds.",
   "code": """func getModifiedArray(_ length: Int,
                      _ updates: [[Int]]) -> [Int] {
    var diff = [Int](repeating: 0, count: length + 1)
    for u in updates {
        diff[u[0]] += u[2]
        diff[u[1] + 1] -= u[2]  // stop after end
    }
    var result: [Int] = [], running = 0
    for i in 0..<length {
        running += diff[i]
        result.append(running)
    }
    return result
}""",
   "why": "<b>Difference vs prefix:</b> they're inverses. Prefix sums make range <i>queries</i> O(1); a difference array makes range <i>updates</i> O(1). Use a Fenwick tree when you need both, interleaved."},
 ],
 "dry": {"intro": "length = 5, updates = [[1, 3, 2], [2, 4, 3], [0, 2, −2]] · approach 2",
  "headers": ["Stage", "Array"],
  "rows": [["diff after updates","[−2, 2, 3, 2, −2, −3]"],["running sum","[−2, 0, 3, 5, 3] ✓"]],
  "hit": 1, "mono": [1], "note": "Index 3 gets +2 and +3 = 5; index 0 only −2."},
 "side": [["Apply each update", "O(n · q)", "O(1)", "Few short ranges"],
          ["Difference array", "O(n + q)", "O(n)", "Default answer"]],
 "trigger": "<b>Many range updates</b>, then one read → difference array: +v at l, −v at r + 1.",
 "edges": "end = length − 1 (needs the extra slot) · negative increments · no updates → zeros.",
 "related": "#1094 Car Pooling · #1109 Corporate Flight Bookings · #598 Range Addition II",
 "recall": "diff[s] += v; diff[e + 1] −= v; result = running sum of diff. O(n + q).",
}

CAR_POOLING = {
 "id": "car-pooling", "lc": 1094, "title": "Car Pooling", "diff": "Medium",
 "tags": ["Difference array", "Capacity check"], "tech": "Board +p, drop −p, running load",
 "problem": ["A car drives east only, with <code>capacity</code> seats. Each trip [p, from, to] picks up p passengers at <code>from</code> and drops them at <code>to</code>. Can all trips be served?",
             "Like a bus conductor's tally: add passengers at each pickup stop, subtract at each drop-off, and make sure the tally never exceeds the seats."],
 "bullets": ["1 ≤ trips ≤ 1000; 0 ≤ from &lt; to ≤ 1000.", "Passengers leave at <code>to</code> before new ones board there."],
 "example": "trips = [[2, 1, 5], [3, 3, 7]]\ncapacity = 4 → false\ncapacity = 5 → true",
 "example_note": "Between stops 3 and 5, 2 + 3 = 5 people are on board.",
 "approaches": [
  {"title": "Fill each trip's stretch", "time": "O(q · L)", "space": "O(L)",
   "intuition": "add each trip's passengers to every location from from to to − 1, then check the maximum.",
   "steps": ["load[from..&lt;to] += p for each trip.", "All loads ≤ capacity?"],
   "note": "Up to 10⁶ steps: fine here, but it's the slow way.",
   "code": """func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    var load = [Int](repeating: 0, count: 1001)
    for t in trips {
        for stop in t[1]..<t[2] { load[stop] += t[0] }
    }
    return load.allSatisfy { $0 <= capacity }
}"""},
  {"title": "Sort events and sweep", "time": "O(q log q)", "space": "O(q)",
   "intuition": "events (from, +p) and (to, −p), sorted by location with drop-offs first on ties; the running load must stay within capacity.",
   "steps": ["Build and sort events.", "Running load &gt; capacity → false."],
   "note": "Works when locations are huge.",
   "code": """func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    let events = (trips.map { ($0[1], $0[0]) }
                  + trips.map { ($0[2], -$0[0]) })
        .sorted { $0 < $1 }  // same stop: drop-offs (−) first
    var load = 0
    for (_, change) in events {
        load += change
        if load > capacity { return false }
    }
    return true
}"""},
  {"title": "Difference array over the stops", "time": "O(q + L)", "space": "O(L)",
   "intuition": "stops are 0…1000: +p at from, −p at to, then one running sum.",
   "steps": ["diff[from] += p; diff[to] −= p.", "Running load; &gt; capacity → false."],
   "note": "No sorting.",
   "code": """func carPooling(_ trips: [[Int]], _ capacity: Int) -> Bool {
    var diff = [Int](repeating: 0, count: 1001)
    for t in trips {
        diff[t[1]] += t[0]  // board
        diff[t[2]] -= t[0]  // leave
    }
    var load = 0
    for change in diff {
        load += change
        if load > capacity { return false }
    }
    return true
}""",
   "why": "<b>Why do drop-offs go first?</b> Passengers leave at <code>to</code> before others board there. In the difference array that's automatic: both changes land in the same slot and are summed together."},
 ],
 "dry": {"intro": "trips = [[2, 1, 5], [3, 3, 7]], capacity = 4 · approach 3",
  "headers": ["Stop", "diff", "Load", "≤ 4?"],
  "rows": [["1","+2","2","yes"],["3","+3","5","no → false ✓"]],
  "hit": 1, "note": "With capacity 5 the load goes 2, 5, 3 (stop 5), 0 (stop 7): true."},
 "side": [["Fill each stretch", "O(q · L)", "O(L)", "Opening answer"],
          ["Sorted events", "O(q log q)", "O(q)", "Large coordinates"],
          ["Difference array", "O(q + L)", "O(L)", "Default answer"]],
 "trigger": "Intervals adding load on a line, \"ever over capacity?\" → difference array (small range) or sorted events (large).",
 "edges": "Drop-off and pickup at the same stop · one trip over capacity · from = 0 or to = 1000.",
 "related": "#1854 Maximum Population Year · #253 Meeting Rooms II · #732 My Calendar III",
 "recall": "diff[from] += p, diff[to] −= p; running load must stay ≤ capacity. O(q + L).",
}

INCREMENT_SUBMATRICES = {
 "id": "increment-submatrices", "lc": 2536, "title": "Increment Submatrices by One", "diff": "Medium",
 "tags": ["2D difference array", "Inclusion–exclusion"], "tech": "Four corners, then 2D prefix",
 "problem": ["Start with an n × n zero matrix. Each query [r1, c1, r2, c2] adds 1 to every cell in that rectangle. Return the matrix.",
             "Range Addition in two dimensions: mark the rectangle's four corners with +1 / −1 so that a 2D running sum spreads the +1 over exactly that rectangle."],
 "bullets": ["1 ≤ n ≤ 500; 1 ≤ queries ≤ 10⁴."],
 "example": "n = 3\nqueries = [[1, 1, 2, 2], [0, 0, 1, 1]]\n→ [[1, 1, 0],\n   [1, 2, 1],\n   [0, 1, 1]]",
 "example_note": "Cell (1, 1) is in both rectangles.",
 "approaches": [
  {"title": "Fill every rectangle", "time": "O(q · n²)", "space": "O(1) extra",
   "intuition": "loop over each query's cells and add 1.",
   "steps": ["For each query, two nested loops."],
   "note": "Up to 2.5 × 10⁹ steps.",
   "code": """func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var m = Array(repeating: [Int](repeating: 0, count: n), count: n)
    for q in queries {
        for r in q[0]...q[2] {
            for c in q[1]...q[3] { m[r][c] += 1 }
        }
    }
    return m
}"""},
  {"title": "A difference array per row", "time": "O(q · n + n²)", "space": "O(n²)",
   "intuition": "for each row in the rectangle, mark +1 at c1 and −1 at c2 + 1; then prefix-sum each row.",
   "steps": ["Each query touches its rows twice.", "Running sum along each row."],
   "note": "One dimension solved with difference arrays.",
   "code": """func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var d = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: n)
    for q in queries {
        for r in q[0]...q[2] {
            d[r][q[1]] += 1
            d[r][q[3] + 1] -= 1
        }
    }
    return d.map { row in
        var running = 0
        return row.dropLast().map { running += $0; return running }
    }
}"""},
  {"title": "2D difference array", "time": "O(q + n²)", "space": "O(n²)",
   "intuition": "mark the four corners: +1 at (r1, c1), −1 at (r1, c2 + 1) and (r2 + 1, c1), +1 at (r2 + 1, c2 + 1). A 2D prefix sum then adds 1 exactly inside the rectangle.",
   "steps": ["Four updates per query.", "d[r][c] += up + left − diagonal.", "Return the n × n corner."],
   "note": "Each query is O(1).",
   "code": """func rangeAddQueries(_ n: Int, _ queries: [[Int]]) -> [[Int]] {
    var d = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: n + 1)
    for q in queries {
        let (r1, c1, r2, c2) = (q[0], q[1], q[2], q[3])
        d[r1][c1] += 1
        d[r1][c2 + 1] -= 1
        d[r2 + 1][c1] -= 1
        d[r2 + 1][c2 + 1] += 1  // add back the double-cancel
    }
    for r in 0..<n {
        for c in 0..<n {
            if r > 0 { d[r][c] += d[r - 1][c] }
            if c > 0 { d[r][c] += d[r][c - 1] }
            if r > 0 && c > 0 { d[r][c] -= d[r - 1][c - 1] }
        }
    }
    return (0..<n).map { Array(d[$0][..<n]) }
}""",
   "why": "<b>Why +1 at the far corner?</b> The two −1 marks both cancel the region below-right of (r2 + 1, c2 + 1), so it would end up at −1. The fourth corner adds it back: inclusion–exclusion."},
 ],
 "dry": {"intro": "n = 3, queries = [[1, 1, 2, 2], [0, 0, 1, 1]] · approach 3",
  "headers": ["Stage", "Matrix (rows)"],
  "rows": [["Corner marks","[1, 0, −1, 0] · [0, 1, 0, −1] · [−1, 0, 1, 0] · [0, −1, 0, 1]"],["After 2D prefix sum","[1, 1, 0] · [1, 2, 1] · [0, 1, 1] ✓"]],
  "hit": 1, "mono": [1], "note": "The 4 × 4 mark grid has one spare row and column for r2 + 1 and c2 + 1."},
 "side": [["Fill rectangles", "O(q · n²)", "O(1)", "Opening answer"],
          ["Row differences", "O(q · n + n²)", "O(n²)", "Halfway"],
          ["2D difference", "O(q + n²)", "O(n²)", "Default answer"]],
 "trigger": "Many <b>rectangle updates</b> on a grid → 2D difference array (four corners) + 2D prefix sum.",
 "edges": "Rectangles touching the last row/column (spare row and column) · single cells · full-grid updates.",
 "related": "#370 Range Addition · #304 Range Sum Query 2D - Immutable · #2132 Stamping the Grid",
 "recall": "+1 (r1, c1), −1 (r1, c2+1), −1 (r2+1, c1), +1 (r2+1, c2+1); then d += up + left − diagonal.",
}

RANGE_SUM_2D = {
 "id": "range-sum-query-2d", "lc": 304, "title": "Range Sum Query 2D - Immutable", "diff": "Medium",
 "tags": ["2D prefix sum", "Inclusion–exclusion"], "tech": "Four lookups per rectangle",
 "problem": ["Build <code>NumMatrix(matrix)</code> answering many <code>sumRegion(r1, c1, r2, c2)</code> queries: the sum of the rectangle with those corners (inclusive), each in O(1).",
             "Like the 1D odometer trick in two directions: precompute the total of every top-left rectangle, then combine four of them."],
 "bullets": ["1 ≤ m, n ≤ 200; up to 10⁴ queries.", "The matrix never changes."],
 "example": "sumRegion(2, 1, 4, 3) → 8\nsumRegion(1, 1, 2, 2) → 11\nsumRegion(1, 2, 2, 4) → 12",
 "example_note": "On LeetCode's 5 × 5 example matrix.",
 "approaches": [
  {"title": "Loop over the rectangle", "time": "O(m · n) per query", "space": "O(1)",
   "intuition": "add up every cell in the rectangle each time.",
   "steps": ["Two loops over rows and columns."],
   "note": "4 × 10⁸ steps at the limits.",
   "code": """class NumMatrix {
    private let m: [[Int]]
    init(_ matrix: [[Int]]) { m = matrix }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + m[$1][c1...c2].reduce(0, +) }
    }
}"""},
  {"title": "Prefix sums per row", "time": "O(m) per query", "space": "O(m · n)",
   "intuition": "give each row its own prefix sums; a rectangle is one subtraction per row.",
   "steps": ["rows[r][c + 1] = rows[r][c] + matrix[r][c].", "Sum rows[r][c2 + 1] − rows[r][c1] over r1…r2."],
   "note": "1D prefix sums, one dimension at a time.",
   "code": """class NumMatrix {
    private var rows: [[Int]] = []
    init(_ matrix: [[Int]]) {
        for row in matrix {
            var p = [0]
            for x in row { p.append(p.last! + x) }
            rows.append(p)
        }
    }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        (r1...r2).reduce(0) { $0 + rows[$1][c2 + 1] - rows[$1][c1] }
    }
}"""},
  {"title": "2D prefix sums", "time": "O(1) per query", "space": "O(m · n)",
   "intuition": "P[r][c] = sum of the top-left r × c block. Build it with up + left − diagonal; a rectangle is the big block minus the strip above, minus the strip to the left, plus the corner subtracted twice.",
   "steps": ["P[r + 1][c + 1] = cell + P[r][c + 1] + P[r + 1][c] − P[r][c].", "Answer = P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1]."],
   "note": "The extra row and column of zeros remove all edge cases.",
   "code": """class NumMatrix {
    private var p: [[Int]]
    init(_ matrix: [[Int]]) {
        let m = matrix.count, n = matrix[0].count
        p = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: m + 1)
        for r in 0..<m {
            for c in 0..<n {
                p[r + 1][c + 1] = matrix[r][c] + p[r][c + 1]
                                + p[r + 1][c] - p[r][c]
            }
        }
    }

    func sumRegion(_ r1: Int, _ c1: Int,
                   _ r2: Int, _ c2: Int) -> Int {
        p[r2 + 1][c2 + 1] - p[r1][c2 + 1]
            - p[r2 + 1][c1] + p[r1][c1]
    }
}""",
   "why": "<b>Draw it once:</b> the four terms are the whole top-left block, the part above the rectangle, the part to its left, and their overlap (removed twice, so added back)."},
 ],
 "dry": {"intro": "sumRegion(2, 1, 4, 3) on the example · approach 3",
  "headers": ["Term", "Block", "Value"],
  "rows": [["P[5][4]","rows 0–4, cols 0–3","38"],["− P[2][4]","rows 0–1, cols 0–3","24"],["− P[5][1]","rows 0–4, col 0","14"],["+ P[2][1]","rows 0–1, col 0","8"],["Result","","38 − 24 − 14 + 8 = 8 ✓"]],
  "hit": 4, "note": "Matrix rows: [3,0,1,4,2] [5,6,3,2,1] [1,2,0,1,5] [4,1,0,1,7] [1,0,3,0,5]."},
 "side": [["Loop per query", "O(m · n)", "O(1)", "Few queries"],
          ["Row prefix sums", "O(m)", "O(m · n)", "Halfway"],
          ["2D prefix sums", "O(1)", "O(m · n)", "Default answer"]],
 "trigger": "Many <b>rectangle-sum queries</b> → 2D prefix sums with a zero border; four lookups per query.",
 "edges": "Single cell · full matrix · first row / column (the zero border handles them) · negatives.",
 "related": "#303 Range Sum Query - Immutable · #1314 Matrix Block Sum · #308 Range Sum Query 2D - Mutable",
 "recall": "P[r+1][c+1] = cell + up + left − diagonal; query = P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1].",
}

MATRIX_BLOCK = {
 "id": "matrix-block-sum", "lc": 1314, "title": "Matrix Block Sum", "diff": "Medium",
 "tags": ["2D prefix sum", "Clamped rectangles"], "tech": "Clamp the block, then four lookups",
 "problem": ["For every cell (i, j), return the sum of all cells within distance k in both directions: rows i − k…i + k and columns j − k…j + k, clipped to the matrix.",
             "Like blurring a photo with a k-wide box: each output pixel is the total of a square around it. 2D prefix sums make every square one O(1) lookup."],
 "bullets": ["1 ≤ m, n, k ≤ 100."],
 "example": "mat = [[1, 2, 3],\n       [4, 5, 6],\n       [7, 8, 9]], k = 1\n→ [[12, 21, 16],\n   [27, 45, 33],\n   [24, 39, 28]]",
 "example_note": "The centre sees the whole matrix: 45.",
 "approaches": [
  {"title": "Sum each block directly", "time": "O(m · n · k²)", "space": "O(1) extra",
   "intuition": "for every cell, loop over its clamped block.",
   "steps": ["Clamp the rows and columns.", "Two loops to sum."],
   "note": "10⁸ steps at the limits.",
   "code": """func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var out = Array(repeating: [Int](repeating: 0, count: n),
                    count: m)
    for i in 0..<m {
        for j in 0..<n {
            for r in max(0, i - k)...min(m - 1, i + k) {
                for c in max(0, j - k)...min(n - 1, j + k) {
                    out[i][j] += mat[r][c]
                }
            }
        }
    }
    return out
}"""},
  {"title": "Prefix sums per row", "time": "O(m · n · k)", "space": "O(m · n)",
   "intuition": "each row's part of the block is one subtraction from that row's prefix sums.",
   "steps": ["Row prefix sums.", "For each cell, add one row-difference per row of its block."],
   "note": "Removes one dimension of looping.",
   "code": """func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    let rows = mat.map { row in
        row.reduce(into: [0]) { $0.append($0.last! + $1) }
    }
    var out = Array(repeating: [Int](repeating: 0, count: n),
                    count: m)
    for i in 0..<m {
        for j in 0..<n {
            let lo = max(0, j - k), hi = min(n, j + k + 1)
            for r in max(0, i - k)...min(m - 1, i + k) {
                out[i][j] += rows[r][hi] - rows[r][lo]
            }
        }
    }
    return out
}"""},
  {"title": "2D prefix sums", "time": "O(m · n)", "space": "O(m · n)",
   "intuition": "build P once, then each clamped block is the four-lookup formula from Range Sum Query 2D.",
   "steps": ["Build P with a zero border.", "Clamp r1, c1, r2, c2 to the matrix.", "Four lookups per cell."],
   "note": "Independent of k.",
   "code": """func matrixBlockSum(_ mat: [[Int]], _ k: Int) -> [[Int]] {
    let m = mat.count, n = mat[0].count
    var p = Array(repeating: [Int](repeating: 0, count: n + 1),
                  count: m + 1)
    for r in 0..<m {
        for c in 0..<n {
            p[r + 1][c + 1] = mat[r][c] + p[r][c + 1]
                            + p[r + 1][c] - p[r][c]
        }
    }
    return (0..<m).map { i in
        (0..<n).map { j in
            let r1 = max(0, i - k), c1 = max(0, j - k)
            let r2 = min(m - 1, i + k), c2 = min(n - 1, j + k)
            return p[r2 + 1][c2 + 1] - p[r1][c2 + 1]
                 - p[r2 + 1][c1] + p[r1][c1]
        }
    }
}""",
   "why": "<b>Clamping is the whole trick:</b> blocks near the edges are just smaller rectangles. Clamp the corners into the matrix and reuse the formula unchanged."},
 ],
 "dry": {"intro": "the 3 × 3 example, k = 1 · approach 3",
  "headers": ["Cell", "Clamped block", "Lookup", "Sum"],
  "rows": [["(0, 0)","rows 0–1, cols 0–1","P[2][2]","12"],["(1, 1)","rows 0–2, cols 0–2","P[3][3]","45"],["(2, 2)","rows 1–2, cols 1–2","P[3][3] − P[1][3] − P[3][1] + P[1][1] = 45 − 6 − 12 + 1","28 ✓"]],
  "hit": 2, "mono": [2], "note": "P rows: [0,0,0,0] [0,1,3,6] [0,5,12,21] [0,12,27,45]."},
 "side": [["Sum each block", "O(m · n · k²)", "O(1)", "Opening answer"],
          ["Row prefix sums", "O(m · n · k)", "O(m · n)", "Halfway"],
          ["2D prefix sums", "O(m · n)", "O(m · n)", "Default answer"]],
 "trigger": "Box sums around every cell → 2D prefix sums with <b>clamped</b> corners.",
 "edges": "k larger than the matrix (every block is the whole matrix) · 1 × n or m × 1 · corners.",
 "related": "#304 Range Sum Query 2D - Immutable · #1292 Maximum Side Length of a Square with Sum ≤ Threshold · #221 Maximal Square",
 "recall": "Build P; for each cell clamp r1, c1, r2, c2; answer = four-lookup formula. O(m · n).",
}
