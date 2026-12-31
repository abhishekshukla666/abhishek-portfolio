# Binary Search · On Answer (5), On Matrix (2), Advanced (5). Tested via /home/claude/tests/bs_ports.py.

KOKO = {
 "id": "koko-eating-bananas", "lc": 875, "title": "Koko Eating Bananas", "diff": "Medium",
 "tags": ["Search the answer", "Monotone check"], "tech": "Smallest speed that fits in h hours",
 "problem": ["Koko eats from one pile per hour at speed k bananas/hour (a pile smaller than k takes a full hour). Find the minimum integer k that finishes all piles within <b>h</b> hours.",
             "Instead of searching an array, search the answer: try a speed, check whether it's fast enough, and halve the range of possible speeds."],
 "bullets": ["1 ≤ piles.count ≤ h ≤ 10⁹; 1 ≤ piles[i] ≤ 10⁹."],
 "example": "piles = [3, 6, 7, 11], h = 8 → 4\npiles = [30, 11, 23, 4, 20], h = 5\n→ 30",
 "example_note": "Hours at speed k = Σ ⌈pile / k⌉, which only falls as k grows.",
 "approaches": [
  {"tier": "Brute force", "title": "Try speeds 1, 2, 3, …", "time": "O(max · n)", "space": "O(1)",
   "intuition": "the first speed whose total hours fits in h is the answer.",
   "steps": ["k = 1; while hours(k) &gt; h: k += 1."],
   "note": "Up to 10⁹ speeds.",
   "code": """func minEatingSpeed(_ piles: [Int], _ h: Int) -> Int {
    var k = 1
    while hours(piles, k) > h { k += 1 }
    return k
}

// total hours at speed k: sum of ceil(pile / k)
private func hours(_ piles: [Int], _ k: Int) -> Int {
    piles.reduce(0) { $0 + ($1 + k - 1) / k }
}"""},
  {"tier": "Optimal", "title": "Binary search on the speed", "time": "O(n log max)", "space": "O(1)",
   "intuition": "\"speed k is enough\" is false…false, true…true as k grows. Binary search for the first true in 1…max(piles).",
   "steps": ["lo = 1, hi = max(piles) (always enough).", "hours(mid) ≤ h → hi = mid; else lo = mid + 1.", "Return lo."],
   "note": "About 30 checks of O(n) each.",
   "code": """func minEatingSpeed(_ piles: [Int], _ h: Int) -> Int {
    var lo = 1, hi = piles.max()!
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if hours(piles, mid) <= h { hi = mid } else { lo = mid + 1 }
    }
    return lo
}

private func hours(_ piles: [Int], _ k: Int) -> Int {
    piles.reduce(0) { $0 + ($1 + k - 1) / k }  // ceil
}""",
   "why": "<b>Integer ceiling:</b> ⌈p / k⌉ = (p + k − 1) / k for positive integers, avoiding floating point. Totals can reach 10¹⁴, fine for a 64-bit Int."},
 ],
 "dry": {"intro": "piles = <code>[3, 6, 7, 11]</code>, h = 8 · approach 2",
  "headers": ["lo", "hi", "mid", "Hours", "Action"],
  "rows": [["1","11","6","1+1+2+2 = 6","≤ 8 → hi = 6"],["1","6","3","1+2+3+4 = 10","&gt; 8 → lo = 4"],["4","6","5","1+2+2+3 = 8","hi = 5"],["4","5","4","1+2+2+3 = 8","hi = 4 → 4 ✓"]],
  "hit": 3, "note": "Speed 3 needs 10 hours; speed 4 is the smallest that fits."},
 "side": [["Try every speed", "O(max · n)", "O(1)", "Small values"],
          ["Search the speed", "O(n log max)", "O(1)", "Default answer"]],
 "trigger": "\"<b>Minimum</b> value such that a check passes\", and the check is monotone → binary search on the answer.",
 "edges": "h == piles.count → max pile · one pile · huge piles (use integer ceiling).",
 "related": "#1011 Capacity To Ship Packages Within D Days · #1482 Minimum Number of Days to Make m Bouquets · #410 Split Array Largest Sum",
 "recall": "lo = 1, hi = max; hours(mid) ≤ h ? hi = mid : lo = mid + 1. hours = Σ (p + k − 1) / k.",
}

SHIP = {
 "id": "ship-within-days", "lc": 1011, "title": "Capacity To Ship Packages Within D Days", "diff": "Medium",
 "tags": ["Search the answer", "Greedy check"], "tech": "Smallest capacity that fits in D days",
 "problem": ["Packages must ship <b>in order</b>; each day the ship carries a prefix of what's left without exceeding its capacity. Find the smallest capacity that ships everything within <b>days</b> days.",
             "Like packing boxes onto a truck in queue order: a bigger truck needs fewer trips. Find the smallest truck that needs at most D trips."],
 "bullets": ["1 ≤ days ≤ n ≤ 5 × 10⁴; 1 ≤ weights[i] ≤ 500."],
 "example": "weights = [1, 2, …, 10], days = 5 → 15\nweights = [3, 2, 2, 4, 1, 4], days = 3\n→ 6",
 "example_note": "Capacity 15: [1–5], [6, 7], [8], [9], [10].",
 "approaches": [
  {"tier": "Brute force", "title": "Try capacities upward", "time": "O(n · sum)", "space": "O(1)",
   "intuition": "start at the heaviest package (anything smaller can't ship it) and increase until the day count fits.",
   "steps": ["cap = max; while daysNeeded(cap) &gt; days: cap += 1."],
   "note": "Up to 2.5 × 10⁷ capacities.",
   "code": """func shipWithinDays(_ weights: [Int], _ days: Int) -> Int {
    var cap = weights.max()!
    while daysNeeded(weights, cap) > days { cap += 1 }
    return cap
}

// greedy: fill each day until the next package won't fit
private func daysNeeded(_ weights: [Int], _ cap: Int) -> Int {
    var d = 1, load = 0
    for w in weights {
        if load + w > cap { d += 1; load = 0 }
        load += w
    }
    return d
}"""},
  {"tier": "Optimal", "title": "Binary search on the capacity", "time": "O(n log sum)", "space": "O(1)",
   "intuition": "more capacity never needs more days, so binary search capacities in [max weight, total weight] for the first that fits.",
   "steps": ["lo = max(weights), hi = sum(weights).", "daysNeeded(mid) ≤ days → hi = mid; else lo = mid + 1."],
   "note": "The greedy day count is the check.",
   "code": """func shipWithinDays(_ weights: [Int], _ days: Int) -> Int {
    var lo = weights.max()!, hi = weights.reduce(0, +)
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if daysNeeded(weights, mid) <= days { hi = mid }
        else { lo = mid + 1 }
    }
    return lo
}

private func daysNeeded(_ weights: [Int], _ cap: Int) -> Int {
    var d = 1, load = 0
    for w in weights {
        if load + w > cap { d += 1; load = 0 }  // start a new day
        load += w
    }
    return d
}""",
   "why": "<b>Why is greedy filling right for the check?</b> Putting a package on today's ship when it fits can never force more days later, so the greedy count is the minimum for that capacity."},
 ],
 "dry": {"intro": "weights = 1…10, days = 5 · approach 2 (lo = 10, hi = 55)",
  "headers": ["lo", "hi", "mid", "Days needed", "Action"],
  "rows": [["10","55","32","2","hi = 32"],["10","32","21","3","hi = 21"],["10","21","15","5","hi = 15"],["10","15","12","6","lo = 13"],["13","15","14","6","lo = 15 → 15 ✓"]],
  "hit": 4, "note": "Capacity 14 needs 6 days; 15 is the first that fits."},
 "side": [["Try capacities", "O(n · sum)", "O(1)", "Tiny input"],
          ["Search capacity", "O(n log sum)", "O(1)", "Default answer"]],
 "trigger": "Split a sequence <b>in order</b> into ≤ D groups, minimise the largest group → binary search the limit, greedy check.",
 "edges": "days = 1 → total · days = n → max weight · one heavy package.",
 "related": "#410 Split Array Largest Sum · #875 Koko Eating Bananas · #1482 Minimum Number of Days to Make m Bouquets",
 "recall": "lo = max, hi = sum; daysNeeded(mid) ≤ days ? hi = mid : lo = mid + 1. Greedy fill for daysNeeded.",
}

BOUQUETS = {
 "id": "min-days-bouquets", "lc": 1482, "title": "Minimum Number of Days to Make m Bouquets", "diff": "Medium",
 "tags": ["Search the answer", "Adjacent runs"], "tech": "Smallest day with m runs of k",
 "problem": ["Flower i blooms on bloomDay[i]. A bouquet needs <b>k adjacent</b> bloomed flowers. Return the minimum day by which you can make <b>m</b> bouquets, or −1 if impossible.",
             "Waiting longer only makes more flowers bloom, so \"enough bouquets by day d\" is monotone: binary search the day."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ bloomDay[i] ≤ 10⁹; 1 ≤ m ≤ 10⁶; 1 ≤ k ≤ n."],
 "example": "bloomDay = [1, 10, 3, 10, 2]\nm = 3, k = 1 → 3\nm = 3, k = 2 → -1\n\n[7,7,7,7,12,7,7], m = 2, k = 3 → 12",
 "example_note": "m · k &gt; n → −1 at once.",
 "approaches": [
  {"tier": "Brute force", "title": "Try each bloom day in order", "time": "O(n · d)", "space": "O(d)",
   "intuition": "the answer is one of the bloom days. Try them from smallest to largest.",
   "steps": ["m · k &gt; n → −1.", "Sorted distinct days; first with bouquets(day) ≥ m."],
   "note": "Up to n distinct days, each check O(n).",
   "code": """func minDays(_ bloomDay: [Int], _ m: Int, _ k: Int) -> Int {
    guard m * k <= bloomDay.count else { return -1 }
    for day in Set(bloomDay).sorted()
    where bouquets(bloomDay, day, k) >= m {
        return day
    }
    return -1
}

private func bouquets(_ bloom: [Int], _ day: Int,
                      _ k: Int) -> Int {
    var made = 0, run = 0
    for d in bloom {
        run = d <= day ? run + 1 : 0
        if run == k { made += 1; run = 0 }
    }
    return made
}"""},
  {"tier": "Optimal", "title": "Binary search on the day", "time": "O(n log max)", "space": "O(1)",
   "intuition": "search days in [min, max] for the first day with at least m bouquets. The check counts runs of k bloomed flowers.",
   "steps": ["m · k &gt; n → −1.", "bouquets(mid) ≥ m → hi = mid; else lo = mid + 1."],
   "note": "Same check, about 30 times.",
   "code": """func minDays(_ bloomDay: [Int], _ m: Int, _ k: Int) -> Int {
    guard m * k <= bloomDay.count else { return -1 }
    var lo = bloomDay.min()!, hi = bloomDay.max()!
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if bouquets(bloomDay, mid, k) >= m { hi = mid }
        else { lo = mid + 1 }
    }
    return lo
}

private func bouquets(_ bloom: [Int], _ day: Int,
                      _ k: Int) -> Int {
    var made = 0, run = 0  // run = adjacent bloomed flowers
    for d in bloom {
        run = d <= day ? run + 1 : 0
        if run == k { made += 1; run = 0 }
    }
    return made
}""",
   "why": "<b>Overflow:</b> m · k can reach 10¹¹, which overflows a 32-bit int but not Swift's 64-bit Int. Check feasibility before searching."},
 ],
 "dry": {"intro": "bloomDay = <code>[1, 10, 3, 10, 2]</code>, m = 3, k = 1 · approach 2",
  "headers": ["lo", "hi", "mid", "Bouquets", "Action"],
  "rows": [["1","10","5","3 (days 1, 3, 2)","hi = 5"],["1","5","3","3","hi = 3"],["1","3","2","2","lo = 3 → 3 ✓"]],
  "hit": 2, "note": "By day 3, flowers 0, 2 and 4 have bloomed."},
 "side": [["Each bloom day", "O(n · d)", "O(d)", "Few distinct days"],
          ["Search the day", "O(n log max)", "O(1)", "Default answer"]],
 "trigger": "\"Earliest time when enough X exist\" and X only grows with time → binary search on time.",
 "edges": "m · k &gt; n → −1 · k = 1 · a late flower breaking a run.",
 "related": "#875 Koko Eating Bananas · #1011 Capacity To Ship Packages Within D Days · #2226 Maximum Candies Allocated to K Children",
 "recall": "If m·k > n → −1. Search day in [min, max]: bouquets(day) ≥ m ? hi = mid : lo = mid + 1.",
}

MAGNETIC = {
 "id": "magnetic-force", "lc": 1552, "title": "Magnetic Force Between Two Balls", "diff": "Medium",
 "tags": ["Maximise the minimum", "Greedy placement"], "tech": "Largest gap that still fits m balls",
 "problem": ["Place <b>m</b> balls in baskets at the given positions to <b>maximise the minimum distance</b> between any two balls.",
             "Like seating people at a long bench as far apart as possible: pick a minimum gap, seat greedily from the left, and check whether everyone fits. Larger gaps fit fewer people."],
 "bullets": ["2 ≤ n ≤ 10⁵; positions distinct, up to 10⁹; 2 ≤ m ≤ n."],
 "example": "position = [1, 2, 3, 4, 7], m = 3 → 3\n  (balls at 1, 4, 7)\nposition = [5, 4, 3, 2, 1, 1000000000]\nm = 2 → 999999999",
 "example_note": "Sort the positions first.",
 "approaches": [
  {"tier": "Brute force", "title": "Try every distance", "time": "O(n · span)", "space": "O(1)",
   "intuition": "test distances from 1 upward; the last one that fits is the answer.",
   "steps": ["Sort.", "For d = 1…: canPlace(d)? keep going; else stop."],
   "note": "Span up to 10⁹.",
   "code": """func maxDistance(_ position: [Int], _ m: Int) -> Int {
    let pos = position.sorted()
    var d = 1
    while canPlace(pos, d + 1, m) { d += 1 }
    return d
}

private func canPlace(_ pos: [Int], _ gap: Int, _ m: Int) -> Bool {
    var count = 1, last = pos[0]
    for p in pos.dropFirst() where p - last >= gap {
        count += 1; last = p
    }
    return count >= m
}"""},
  {"tier": "Optimal", "title": "Binary search the largest gap", "time": "O(n log n + n log span)", "space": "O(1)",
   "intuition": "\"gap d fits\" is true…true, false…false. Binary search for the <b>last</b> true; round mid up so the range always shrinks.",
   "steps": ["Sort; lo = 1, hi = span / (m − 1).", "canPlace(mid) → lo = mid; else hi = mid − 1.", "mid = lo + (hi − lo + 1) / 2."],
   "note": "\"Maximise the minimum\" = last true.",
   "code": """func maxDistance(_ position: [Int], _ m: Int) -> Int {
    let pos = position.sorted()
    var lo = 1, hi = (pos.last! - pos[0]) / (m - 1)
    while lo < hi {
        let mid = lo + (hi - lo + 1) / 2  // round up
        if canPlace(pos, mid, m) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}

// greedy: place each ball at the first basket far enough
private func canPlace(_ pos: [Int], _ gap: Int, _ m: Int) -> Bool {
    var count = 1, last = pos[0]
    for p in pos.dropFirst() where p - last >= gap {
        count += 1; last = p
    }
    return count >= m
}""",
   "why": "<b>Why round mid up?</b> With lo = mid on success, rounding down would leave lo == mid when hi = lo + 1, and the loop would never end."},
 ],
 "dry": {"intro": "sorted positions <code>[1, 2, 3, 4, 7]</code>, m = 3 · approach 2 (lo = 1, hi = 6 / 2 = 3)",
  "headers": ["lo", "hi", "mid", "Placement", "Fits?"],
  "rows": [["1","3","2","1, 3, 7","yes → lo = 2"],["2","3","3","1, 4, 7","yes → lo = 3 → 3 ✓"]],
  "hit": 1, "note": "hi starts at span / (m − 1): m balls can't all be further apart than that."},
 "side": [["Try every distance", "O(n · span)", "O(1)", "Small span"],
          ["Search the gap", "O(n log n + n log span)", "O(1)", "Default answer"]],
 "trigger": "\"<b>Maximise the minimum</b>\" (or minimise the maximum) → binary search the answer with a greedy check.",
 "edges": "m = 2 → span · m = n → smallest neighbour gap · unsorted input.",
 "related": "#2517 Maximum Tastiness of Candy Basket · #1011 Capacity To Ship Packages Within D Days · #410 Split Array Largest Sum",
 "recall": "Sort; lo = 1, hi = span / (m − 1); mid rounded up; canPlace ? lo = mid : hi = mid − 1.",
}

SPLIT_ARRAY = {
 "id": "split-array-largest-sum", "lc": 410, "title": "Split Array Largest Sum", "diff": "Hard",
 "tags": ["Search the answer", "DP"], "tech": "Smallest cap that needs ≤ k parts",
 "problem": ["Split <code>nums</code> into <b>k</b> non-empty contiguous parts so the <b>largest part sum</b> is as small as possible. Return that sum.",
             "Ship-within-days in disguise: k days, and each part is a day's load. Search the cap and count how many parts the greedy split needs."],
 "bullets": ["1 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 10⁶; 1 ≤ k ≤ min(50, n)."],
 "example": "[7, 2, 5, 10, 8], k = 2 → 18\n  ([7, 2, 5] | [10, 8])\n[1, 2, 3, 4, 5], k = 2 → 9",
 "example_note": "Parts must be contiguous and keep their order.",
 "approaches": [
  {"title": "Try every cut (recursion)", "time": "O(nᵏ)", "space": "O(k)",
   "intuition": "choose where the first part ends, then solve the rest with k − 1 parts; take the best worst-part.",
   "steps": ["k == 1 → the sum of the rest.", "For each end leaving room for k − 1 parts: max(this part, best(rest)).", "Minimise."],
   "note": "Exponential without memoisation.",
   "code": """func splitArray(_ nums: [Int], _ k: Int) -> Int {
    func best(_ start: Int, _ parts: Int) -> Int {
        if parts == 1 { return nums[start...].reduce(0, +) }
        var result = Int.max, sum = 0
        for end in start...(nums.count - parts) {
            sum += nums[end]
            result = min(result, max(sum, best(end + 1, parts - 1)))
        }
        return result
    }
    return best(0, k)
}"""},
  {"title": "DP over prefixes", "time": "O(k · n²)", "space": "O(k · n)",
   "intuition": "dp[p][i] = best largest sum when the first i numbers form p parts. The last part is j…i − 1 for some j.",
   "steps": ["dp[0][0] = 0.", "dp[p][i] = min over j of max(dp[p − 1][j], sum(j..&lt;i)).", "Answer dp[k][n]."],
   "note": "2.5 × 10⁷ steps at the limits: fine, but slower.",
   "code": """func splitArray(_ nums: [Int], _ k: Int) -> Int {
    let n = nums.count
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    let row = [Int](repeating: Int.max, count: n + 1)
    var dp = [[Int]](repeating: row, count: k + 1)
    dp[0][0] = 0
    for p in 1...k {
        for i in 1...n {
            for j in (p - 1)..<i where dp[p - 1][j] != Int.max {
                let last = prefix[i] - prefix[j]
                dp[p][i] = min(dp[p][i], max(dp[p - 1][j], last))
            }
        }
    }
    return dp[k][n]
}"""},
  {"title": "Binary search the cap, greedy count", "time": "O(n log sum)", "space": "O(1)",
   "intuition": "a cap is feasible if the greedy split needs at most k parts. Larger caps need fewer parts, so search caps in [max, sum].",
   "steps": ["lo = max(nums), hi = sum(nums).", "parts(mid) ≤ k → hi = mid; else lo = mid + 1."],
   "note": "Exactly Capacity To Ship Packages.",
   "code": """func splitArray(_ nums: [Int], _ k: Int) -> Int {
    var lo = nums.max()!, hi = nums.reduce(0, +)
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if parts(nums, mid) <= k { hi = mid } else { lo = mid + 1 }
    }
    return lo
}

private func parts(_ nums: [Int], _ cap: Int) -> Int {
    var count = 1, sum = 0
    for x in nums {
        if sum + x > cap { count += 1; sum = 0 }
        sum += x
    }
    return count
}""",
   "why": "<b>≤ k, not == k:</b> if the greedy uses fewer parts, any part can be split further without raising the maximum (values are ≥ 0), so exactly k parts is still possible."},
 ],
 "dry": {"intro": "nums = <code>[7, 2, 5, 10, 8]</code>, k = 2 · approach 3 (lo = 10, hi = 32)",
  "headers": ["lo", "hi", "mid", "Parts needed", "Action"],
  "rows": [["10","32","21","2","hi = 21"],["10","21","15","3","lo = 16"],["16","21","18","2","hi = 18"],["16","18","17","3","lo = 18 → 18 ✓"]],
  "hit": 3, "note": "Cap 17 forces [7, 2, 5] [10] [8]."},
 "side": [["Recursion", "O(nᵏ)", "O(k)", "Tiny input"],
          ["Prefix DP", "O(k · n²)", "O(k · n)", "Exact DP"],
          ["Search the cap", "O(n log sum)", "O(1)", "Default answer"]],
 "trigger": "<b>Minimise the largest</b> part of an ordered split into k parts → binary search the cap.",
 "edges": "k = 1 → total · k = n → max element · zeros in the array.",
 "related": "#1011 Capacity To Ship Packages Within D Days · #875 Koko Eating Bananas · #1231 Divide Chocolate",
 "recall": "lo = max, hi = sum; parts(mid) ≤ k ? hi = mid : lo = mid + 1. Greedy parts count.",
}

MATRIX_I = {
 "id": "search-2d-matrix", "lc": 74, "title": "Search a 2D Matrix", "diff": "Medium",
 "tags": ["Matrix as array", "Index mapping"], "tech": "Index k ↔ (k / n, k % n)",
 "problem": ["Each row is sorted, and each row's first value is greater than the previous row's last. Is <code>target</code> in the matrix? O(log(m · n)).",
             "Read row by row, the matrix is one long sorted list. Binary search that list, turning each index back into a row and column."],
 "bullets": ["1 ≤ m, n ≤ 100."],
 "example": "[[1, 3, 5, 7],\n [10, 11, 16, 20],\n [23, 30, 34, 60]], target = 3\n→ true\ntarget = 13 → false",
 "example_note": "Index 5 in the flat list is row 5 / 4 = 1, column 5 % 4 = 1.",
 "approaches": [
  {"title": "Scan every cell", "time": "O(m · n)", "space": "O(1)",
   "intuition": "check each row.",
   "steps": ["contains(target) on each row."],
   "note": "Ignores the order.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    matrix.contains { $0.contains(target) }
}"""},
  {"title": "Find the row, then search it", "time": "O(log m + log n)", "space": "O(1)",
   "intuition": "binary search the last row whose first value ≤ target, then binary search inside that row.",
   "steps": ["Row search (last true, mid rounded up).", "Column search in that row."],
   "note": "Two small searches.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    var lo = 0, hi = matrix.count - 1
    while lo < hi {  // last row with first value <= target
        let mid = lo + (hi - lo + 1) / 2
        if matrix[mid][0] <= target { lo = mid } else { hi = mid - 1 }
    }
    let row = matrix[lo]
    var l = 0, r = row.count - 1
    while l <= r {
        let mid = l + (r - l) / 2
        if row[mid] == target { return true }
        if row[mid] < target { l = mid + 1 } else { r = mid - 1 }
    }
    return false
}"""},
  {"title": "One search over the flattened index", "time": "O(log(m · n))", "space": "O(1)",
   "intuition": "treat indices 0…m·n − 1 as one sorted array; cell k is matrix[k / n][k % n].",
   "steps": ["lo = 0, hi = m · n − 1.", "value = matrix[mid / n][mid % n].", "Plain binary search."],
   "note": "No copying; just index arithmetic.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    let m = matrix.count, n = matrix[0].count
    var lo = 0, hi = m * n - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        let value = matrix[mid / n][mid % n]  // row, column
        if value == target { return true }
        if value < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return false
}""",
   "why": "<b>Row-major order:</b> cell (r, c) is at flat index r · n + c, so index k maps back to (k / n, k % n). The same mapping turns any grid into a 1D array."},
 ],
 "dry": {"intro": "the example, target = 3 · approach 3 (n = 4)",
  "headers": ["lo", "hi", "mid", "(r, c)", "Value", "Action"],
  "rows": [["0","11","5","(1, 1)","11","hi = 4"],["0","4","2","(0, 2)","5","hi = 1"],["0","1","0","(0, 0)","1","lo = 1"],["1","1","1","(0, 1)","3","found ✓"]],
  "hit": 3, "note": "Four probes over 12 cells."},
 "side": [["Scan", "O(m · n)", "O(1)", "Unsorted grid"],
          ["Row, then column", "O(log m + log n)", "O(1)", "Two searches"],
          ["Flattened index", "O(log(m · n))", "O(1)", "Default answer"]],
 "trigger": "A matrix that's <b>sorted end to end</b> (row by row) → one binary search with k ↔ (k / n, k % n).",
 "edges": "Single row or column · target smaller than everything · target bigger than everything.",
 "related": "#240 Search a 2D Matrix II · #704 Binary Search · #378 Kth Smallest Element in a Sorted Matrix",
 "recall": "lo = 0, hi = m·n − 1; value = matrix[mid / n][mid % n]; standard binary search.",
}

MATRIX_II = {
 "id": "search-2d-matrix-ii", "lc": 240, "title": "Search a 2D Matrix II", "diff": "Medium",
 "tags": ["Staircase search", "Sorted rows and columns"], "tech": "Start top-right, drop a row or column",
 "problem": ["Rows are sorted left to right and columns top to bottom, but rows don't continue from each other. Is <code>target</code> present?",
             "Stand at the top-right corner: everything to the left is smaller, everything below is bigger. Each comparison rules out a whole row or a whole column."],
 "bullets": ["1 ≤ m, n ≤ 300."],
 "example": "[[1,  4,  7, 11, 15],\n [2,  5,  8, 12, 19],\n [3,  6,  9, 16, 22],\n [10, 13, 14, 17, 24],\n [18, 21, 23, 26, 30]]\ntarget = 5 → true, 20 → false",
 "example_note": "Not one sorted list: 11 is in row 0, but 10 is in row 3.",
 "approaches": [
  {"title": "Scan every cell", "time": "O(m · n)", "space": "O(1)",
   "intuition": "check each cell.",
   "steps": ["contains on each row."],
   "note": "Ignores all ordering.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    matrix.contains { $0.contains(target) }
}"""},
  {"title": "Binary search every row", "time": "O(m log n)", "space": "O(1)",
   "intuition": "each row is sorted, so binary search each one.",
   "steps": ["For each row: standard binary search."],
   "note": "Uses only the row order.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    for row in matrix {
        var lo = 0, hi = row.count - 1
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            if row[mid] == target { return true }
            if row[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
        }
    }
    return false
}"""},
  {"title": "Staircase from the top-right", "time": "O(m + n)", "space": "O(1)",
   "intuition": "at (r, c), a value bigger than target means column c is too big from here down, so move left. Smaller means row r is too small from here left, so move down.",
   "steps": ["Start at (0, n − 1).", "Equal → true; bigger → c −= 1; smaller → r += 1.", "Leaving the grid → false."],
   "note": "At most m + n steps.",
   "code": """func searchMatrix(_ matrix: [[Int]], _ target: Int) -> Bool {
    var r = 0, c = matrix[0].count - 1
    while r < matrix.count && c >= 0 {
        let v = matrix[r][c]
        if v == target { return true }
        if v > target { c -= 1 }  // column c is too big below
        else { r += 1 }           // row r is too small to the left
    }
    return false
}""",
   "why": "<b>Why not start top-left?</b> There, both moves (right and down) increase the value, so a comparison doesn't tell you which way to go. Top-right (or bottom-left) gives one move that grows and one that shrinks."},
 ],
 "dry": {"intro": "the example, target = 5 · approach 3",
  "headers": ["(r, c)", "Value", "Action"],
  "rows": [["(0, 4)","15","&gt; 5 → left"],["(0, 3)","11","left"],["(0, 2)","7","left"],["(0, 1)","4","&lt; 5 → down"],["(1, 1)","5","found ✓"]],
  "hit": 4, "mono": [0], "note": "Five steps on a 5 × 5 grid."},
 "side": [["Scan", "O(m · n)", "O(1)", "Opening answer"],
          ["Search each row", "O(m log n)", "O(1)", "Wide matrices"],
          ["Staircase", "O(m + n)", "O(1)", "Default answer"]],
 "trigger": "Rows <b>and</b> columns sorted, not row-continuous → staircase from the top-right corner.",
 "edges": "1 × 1 · target in a corner · target absent.",
 "related": "#74 Search a 2D Matrix · #378 Kth Smallest Element in a Sorted Matrix · #1351 Count Negative Numbers in a Sorted Matrix",
 "recall": "Start (0, n − 1): equal → true; bigger → left; smaller → down. O(m + n).",
}

RANDOM_PICK = {
 "id": "random-pick-weight", "lc": 528, "title": "Random Pick with Weight", "diff": "Medium",
 "tags": ["Prefix sums", "Lower bound"], "tech": "Random point on the prefix line",
 "problem": ["Given positive weights w, implement <code>pickIndex()</code> returning index i with probability w[i] / sum(w).",
             "Lay the weights end to end on a ruler: index 0 covers [1, w0], index 1 the next w1 units, and so on. Pick a random point on the ruler and find whose segment it lands in."],
 "bullets": ["1 ≤ w.count ≤ 10⁴; 1 ≤ w[i] ≤ 10⁵; up to 10⁴ calls."],
 "example": "w = [1, 3]\npickIndex() → 0 about 25% of the time\npickIndex() → 1 about 75% of the time",
 "example_note": "Prefix sums [1, 4]: a point 1 → index 0; 2, 3, 4 → index 1.",
 "approaches": [
  {"title": "Expand into a pool", "time": "O(1) pick, O(sum) build", "space": "O(sum)",
   "intuition": "put index i into a list w[i] times and pick a random element.",
   "steps": ["pool = each i repeated w[i] times.", "pool.randomElement()."],
   "note": "Sum can reach 10⁹ entries: not practical.",
   "code": """class Solution {
    private var pool: [Int] = []
    init(_ w: [Int]) {
        for (i, weight) in w.enumerated() {
            pool += Array(repeating: i, count: weight)
        }
    }
    func pickIndex() -> Int { pool.randomElement()! }
}"""},
  {"title": "Prefix sums + linear scan", "time": "O(n) pick", "space": "O(n)",
   "intuition": "draw r in 1…total; walk the prefix sums to the first one ≥ r.",
   "steps": ["prefix[i] = w[0] + … + w[i].", "r = random 1…total; first i with prefix[i] ≥ r."],
   "note": "10⁸ steps for 10⁴ calls.",
   "code": """class Solution {
    private var prefix: [Int] = []
    init(_ w: [Int]) {
        var sum = 0
        for x in w { sum += x; prefix.append(sum) }
    }
    func pickIndex() -> Int {
        let r = Int.random(in: 1...prefix.last!)
        return prefix.firstIndex { $0 >= r }!
    }
}"""},
  {"title": "Prefix sums + binary search", "time": "O(log n) pick", "space": "O(n)",
   "intuition": "the prefix sums are strictly increasing, so the first prefix ≥ r is a lower bound.",
   "steps": ["Build prefix sums once.", "r in 1…total.", "Lower bound of r."],
   "note": "The standard answer.",
   "code": """class Solution {
    private var prefix: [Int] = []
    init(_ w: [Int]) {
        var sum = 0
        for x in w { sum += x; prefix.append(sum) }
    }
    func pickIndex() -> Int {
        let r = Int.random(in: 1...prefix.last!)
        var lo = 0, hi = prefix.count - 1
        while lo < hi {  // first prefix >= r
            let mid = lo + (hi - lo) / 2
            if prefix[mid] < r { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
}""",
   "why": "<b>Why 1…total, not 0..&lt;total?</b> Segments are (prefix[i − 1], prefix[i]], so r = 1 must land in index 0. With 0-based r, search for the first prefix &gt; r instead."},
 ],
 "dry": {"intro": "w = [1, 3, 2] → prefix = [1, 4, 6] · approach 3",
  "headers": ["r", "First prefix ≥ r", "Index"],
  "rows": [["1","1","0"],["2, 3, 4","4","1"],["5, 6","6","2 ✓"]],
  "hit": 2, "note": "Index 1 owns 3 of the 6 points: probability 3 / 6."},
 "side": [["Expanded pool", "O(1) pick", "O(sum)", "Tiny weights"],
          ["Linear scan", "O(n) pick", "O(n)", "Few picks"],
          ["Binary search", "O(log n) pick", "O(n)", "Default answer"]],
 "trigger": "<b>Weighted random</b> choice → prefix sums + random point + lower bound.",
 "edges": "One weight → always 0 · huge weights (sum up to 10⁹ fits Int) · 1-based vs 0-based random point.",
 "related": "#497 Random Point in Non-overlapping Rectangles · #710 Random Pick with Blacklist · #303 Range Sum Query - Immutable",
 "recall": "prefix sums; r = random(1...total); lower bound of r in prefix. O(log n) per pick.",
}

K_CLOSEST = {
 "id": "k-closest-elements", "lc": 658, "title": "Find K Closest Elements", "diff": "Medium",
 "tags": ["Binary search a window", "Two pointers"], "tech": "Search the window's left edge",
 "problem": ["<code>arr</code> is sorted. Return the <b>k</b> elements closest to <code>x</code>, sorted ascending. On a tie, the smaller element wins.",
             "The answer is one contiguous window of length k. Slide a k-wide frame along the sorted array and compare what it would drop on the left with what it would gain on the right."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁴; values and x in ±10⁴."],
 "example": "[1, 2, 3, 4, 5], k = 4, x = 3\n→ [1, 2, 3, 4]\n[1, 1, 2, 3, 4, 5], k = 4, x = -1\n→ [1, 1, 2, 3]",
 "example_note": "|1 − 3| = |5 − 3|; the tie keeps 1.",
 "approaches": [
  {"title": "Sort by distance", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort by (|a − x|, a), take k, sort those back.",
   "steps": ["Sort by distance then value.", "Prefix k, sorted."],
   "note": "Ignores that arr is already sorted.",
   "code": """func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    let byDistance = arr.sorted {
        (abs($0 - x), $0) < (abs($1 - x), $1)
    }
    return Array(byDistance.prefix(k)).sorted()
}"""},
  {"title": "Shrink from both ends", "time": "O(n − k)", "space": "O(1)",
   "intuition": "start with the whole array and drop the farther end until k remain; on a tie drop the right end.",
   "steps": ["|arr[l] − x| &gt; |arr[r] − x| → l += 1; else r −= 1.", "Stop at length k."],
   "note": "Linear in how much is removed.",
   "code": """func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    var l = 0, r = arr.count - 1
    while r - l + 1 > k {
        if abs(arr[l] - x) > abs(arr[r] - x) { l += 1 }
        else { r -= 1 }  // tie: keep the smaller (left) one
    }
    return Array(arr[l...r])
}"""},
  {"title": "Binary search the window's left edge", "time": "O(log(n − k) + k)", "space": "O(1)",
   "intuition": "the answer starts somewhere in 0…n − k. For start mid, compare x − arr[mid] (what the left end loses) with arr[mid + k] − x (what moving right gains). If the left end is farther, the window should move right.",
   "steps": ["lo = 0, hi = n − k.", "x − arr[mid] &gt; arr[mid + k] − x → lo = mid + 1; else hi = mid.", "Return arr[lo..&lt;lo + k]."],
   "note": "Comparing without abs() handles x outside the window correctly.",
   "code": """func findClosestElements(_ arr: [Int], _ k: Int,
                         _ x: Int) -> [Int] {
    var lo = 0, hi = arr.count - k
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if x - arr[mid] > arr[mid + k] - x {
            lo = mid + 1  // left end is farther: shift right
        } else {
            hi = mid
        }
    }
    return Array(arr[lo..<(lo + k)])
}""",
   "why": "<b>Why no abs()?</b> If x is right of both arr[mid] and arr[mid + k], x − arr[mid] is larger, so we shift right, which is correct. With abs() that case would compare the wrong way when duplicates are involved."},
 ],
 "dry": {"intro": "arr = <code>[1, 2, 3, 4, 5]</code>, k = 4, x = 3 · approach 3 (lo = 0, hi = 1)",
  "headers": ["lo", "hi", "mid", "x − arr[mid]", "arr[mid + k] − x", "Action"],
  "rows": [["0","1","0","2","2","not greater → hi = 0"],["0","0","—","—","—","→ [1, 2, 3, 4] ✓"]],
  "hit": 1, "note": "The tie keeps the window on the left (smaller values)."},
 "side": [["Sort by distance", "O(n log n)", "O(n)", "Unsorted input"],
          ["Shrink both ends", "O(n − k)", "O(1)", "Simple"],
          ["Search left edge", "O(log(n − k) + k)", "O(1)", "Default answer"]],
 "trigger": "\"k closest in a sorted array\" → the answer is a window; <b>binary search its start</b>.",
 "edges": "x below all values · x above all values · duplicates · ties favour smaller values.",
 "related": "#475 Heaters · #1385 Find the Distance Value Between Two Arrays · #973 K Closest Points to Origin",
 "recall": "lo = 0, hi = n − k; x − arr[mid] > arr[mid + k] − x ? lo = mid + 1 : hi = mid. Return arr[lo..<lo+k].",
}

HEATERS = {
 "id": "heaters", "lc": 475, "title": "Heaters", "diff": "Medium",
 "tags": ["Nearest neighbour", "Lower bound"], "tech": "Max over houses of distance to nearest heater",
 "problem": ["Houses and heaters sit on a line. All heaters share one radius. Return the <b>minimum radius</b> so every house is within range of some heater.",
             "Each house only cares about its nearest heater. The radius must cover the worst-off house, so it's the largest of those nearest distances."],
 "bullets": ["1 ≤ houses, heaters ≤ 3 × 10⁴; positions 1…10⁹."],
 "example": "houses = [1, 2, 3], heaters = [2] → 1\nhouses = [1, 2, 3, 4]\nheaters = [1, 4] → 1\nhouses = [1, 5], heaters = [2] → 3",
 "example_note": "The answer is max over houses of min distance to a heater.",
 "approaches": [
  {"title": "Every house against every heater", "time": "O(h · t)", "space": "O(1)",
   "intuition": "for each house, scan all heaters for the nearest; take the maximum.",
   "steps": ["nearest = min |house − heater|.", "radius = max of nearest."],
   "note": "9 × 10⁸ pairs at the limit.",
   "code": """func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    houses.map { h in heaters.map { abs($0 - h) }.min()! }.max()!
}"""},
  {"title": "Sort heaters, binary search each house", "time": "O((h + t) log t)", "space": "O(t)",
   "intuition": "in sorted heaters, the nearest one to a house is either the first heater ≥ house or the one just before it.",
   "steps": ["Sort heaters.", "i = lower bound of house.", "nearest = min(heaters[i] − house, house − heaters[i − 1])."],
   "note": "Handle i == 0 and i == t.",
   "code": """func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    let hs = heaters.sorted()
    var radius = 0
    for house in houses {
        var lo = 0, hi = hs.count
        while lo < hi {  // first heater >= house
            let mid = lo + (hi - lo) / 2
            if hs[mid] < house { lo = mid + 1 } else { hi = mid }
        }
        let right = lo < hs.count ? hs[lo] - house : Int.max
        let left = lo > 0 ? house - hs[lo - 1] : Int.max
        radius = max(radius, min(left, right))
    }
    return radius
}"""},
  {"title": "Sort both, sweep with one pointer", "time": "O(h log h + t log t)", "space": "O(1) extra",
   "intuition": "with houses sorted, the nearest heater never moves left. Advance the heater pointer while the next heater is at least as close.",
   "steps": ["Sort houses and heaters.", "While the next heater is no farther, j += 1.", "radius = max(radius, |heaters[j] − house|)."],
   "note": "After sorting, the sweep is linear.",
   "code": """func findRadius(_ houses: [Int], _ heaters: [Int]) -> Int {
    let hs = houses.sorted(), ht = heaters.sorted()
    var j = 0, radius = 0
    for house in hs {
        while j + 1 < ht.count
              && abs(ht[j + 1] - house) <= abs(ht[j] - house) {
            j += 1  // the next heater is at least as close
        }
        radius = max(radius, abs(ht[j] - house))
    }
    return radius
}""",
   "why": "<b>Why ≤ when advancing?</b> With equal distances, moving to the right heater is never worse for the houses still to come, which are further right."},
 ],
 "dry": {"intro": "houses = [1, 2, 3, 4], heaters = [1, 4] · approach 2",
  "headers": ["House", "Lower bound i", "Left / right heater", "Nearest", "radius"],
  "rows": [["1","0","— / 1","0","0"],["2","1","1 / 4","1","1"],["3","1","1 / 4","1","1"],["4","1","1 / 4","0","1 ✓"]],
  "hit": 3, "note": "Houses 2 and 3 are each 1 away from a heater."},
 "side": [["All pairs", "O(h · t)", "O(1)", "Opening answer"],
          ["Binary search per house", "O((h + t) log t)", "O(t)", "Default answer"],
          ["Two-pointer sweep", "O(h log h + t log t)", "O(1)", "Both sorted"]],
 "trigger": "\"Nearest X for each Y\" on a line → sort X, <b>lower bound</b> for each Y, check both neighbours.",
 "edges": "House left of every heater · right of every heater · house on a heater · duplicate positions.",
 "related": "#658 Find K Closest Elements · #35 Search Insert Position · #1300 Sum of Mutated Array Closest to Target",
 "recall": "Sort heaters; for each house: i = lowerBound; nearest = min(right, left); radius = max(nearest).",
}

MEDIAN = {
 "id": "median-two-sorted", "lc": 4, "title": "Median of Two Sorted Arrays", "diff": "Hard",
 "tags": ["Partition search", "log(min(m, n))"], "tech": "Cut both arrays so lefts ≤ rights",
 "problem": ["Two sorted arrays of sizes m and n. Return the median of all m + n values in <b>O(log(m + n))</b>.",
             "Cut both arrays so the left pieces together hold half the values, and every left value ≤ every right value. Then the median sits right at the cut."],
 "bullets": ["0 ≤ m, n ≤ 1000; 1 ≤ m + n ≤ 2000.", "Return a Double."],
 "example": "[1, 3], [2]    → 2.0\n[1, 2], [3, 4] → 2.5",
 "example_note": "Even total: average of the two middle values.",
 "approaches": [
  {"title": "Merge everything", "time": "O(m + n)", "space": "O(m + n)",
   "intuition": "merge into one sorted array and read the middle.",
   "steps": ["Merge (or concatenate and sort).", "Middle value(s)."],
   "note": "Simple; misses the required log time.",
   "code": """func findMedianSortedArrays(_ a: [Int], _ b: [Int]) -> Double {
    let all = (a + b).sorted(), n = all.count
    return n % 2 == 1 ? Double(all[n / 2])
        : Double(all[n / 2 - 1] + all[n / 2]) / 2
}"""},
  {"title": "Walk to the middle, two pointers", "time": "O(m + n)", "space": "O(1)",
   "intuition": "merge virtually, stopping at the middle; keep the last two values seen.",
   "steps": ["Take the smaller head (m + n) / 2 + 1 times.", "Odd → current; even → (previous + current) / 2."],
   "note": "No extra array.",
   "code": """func findMedianSortedArrays(_ a: [Int], _ b: [Int]) -> Double {
    let total = a.count + b.count
    var i = 0, j = 0, prev = 0, cur = 0
    for _ in 0...(total / 2) {
        prev = cur
        if j >= b.count || (i < a.count && a[i] <= b[j]) {
            cur = a[i]; i += 1
        } else {
            cur = b[j]; j += 1
        }
    }
    return total % 2 == 1 ? Double(cur) : Double(prev + cur) / 2
}"""},
  {"title": "Binary search the partition of the shorter array", "time": "O(log min(m, n))", "space": "O(1)",
   "intuition": "take i values from a (the shorter) and j = half − i from b. The cut is right when a[i − 1] ≤ b[j] and b[j − 1] ≤ a[i]. Too far right in a → move left; too far left → move right.",
   "steps": ["Ensure a is shorter; half = (m + n + 1) / 2.", "Binary search i in 0…m; j = half − i.", "Valid cut → median from max(lefts) and min(rights)."],
   "note": "Missing neighbours count as ±∞.",
   "code": """func findMedianSortedArrays(_ nums1: [Int],
                            _ nums2: [Int]) -> Double {
    let (a, b) = nums1.count <= nums2.count
        ? (nums1, nums2) : (nums2, nums1)
    let m = a.count, n = b.count, half = (m + n + 1) / 2
    var lo = 0, hi = m
    while true {
        let i = (lo + hi) / 2, j = half - i  // left takes i + j
        let aL = i > 0 ? a[i - 1] : Int.min
        let aR = i < m ? a[i] : Int.max
        let bL = j > 0 ? b[j - 1] : Int.min
        let bR = j < n ? b[j] : Int.max
        if aL <= bR && bL <= aR {  // a valid cut
            if (m + n) % 2 == 1 { return Double(max(aL, bL)) }
            return Double(max(aL, bL) + min(aR, bR)) / 2
        }
        if aL > bR { hi = i - 1 } else { lo = i + 1 }
    }
}""",
   "why": "<b>Why search the shorter array?</b> Then j = half − i is always between 0 and n, so b's indices stay valid. It also makes the search O(log min(m, n))."},
 ],
 "dry": {"intro": "a = [1, 2], b = [3, 4], half = 2 · approach 3",
  "headers": ["i", "j", "aL, aR", "bL, bR", "Valid?", "Action"],
  "rows": [["1","1","1, 2","3, 4","bL 3 &gt; aR 2","lo = 2"],["2","0","2, +∞","−∞, 3","yes","(max(2, −∞) + min(∞, 3)) / 2 = 2.5 ✓"]],
  "hit": 1, "note": "Left side {1, 2}, right side {3, 4}."},
 "side": [["Merge", "O(m + n)", "O(m + n)", "Simplest"],
          ["Walk to middle", "O(m + n)", "O(1)", "No extra memory"],
          ["Partition search", "O(log min)", "O(1)", "Default answer"]],
 "trigger": "Median / k-th of <b>two sorted arrays</b> in log time → binary search a cut so lefts ≤ rights.",
 "edges": "One array empty · arrays not overlapping · all equal · odd vs even total.",
 "related": "#295 Find Median from Data Stream · #719 Find K-th Smallest Pair Distance · #2040 Kth Smallest Product of Two Sorted Arrays",
 "recall": "Shorter a; half = (m+n+1)/2; i in 0…m, j = half − i; valid when aL ≤ bR and bL ≤ aR; else move i.",
}

PAIR_DISTANCE = {
 "id": "kth-smallest-pair-distance", "lc": 719, "title": "Find K-th Smallest Pair Distance", "diff": "Hard",
 "tags": ["Search the answer", "Count with two pointers"], "tech": "Count pairs ≤ d, search d",
 "problem": ["The distance of a pair (i &lt; j) is |nums[i] − nums[j]|. Return the <b>k-th smallest</b> distance among all pairs.",
             "Don't list the n² distances. Instead, guess a distance d and count how many pairs are within d; the answer is the smallest d with at least k pairs."],
 "bullets": ["2 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 10⁶; 1 ≤ k ≤ n(n − 1)/2."],
 "example": "[1, 3, 1], k = 1 → 0   (1, 1)\n[1, 1, 1], k = 2 → 0\n[1, 6, 1], k = 3 → 5",
 "example_note": "Distances of [1, 6, 1]: 0, 5, 5.",
 "approaches": [
  {"title": "List and sort every distance", "time": "O(n² log n)", "space": "O(n²)",
   "intuition": "compute all pair distances, sort, take the k-th.",
   "steps": ["n(n − 1)/2 distances.", "Sort; index k − 1."],
   "note": "5 × 10⁷ distances at the limit.",
   "code": """func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    var all: [Int] = []
    for i in nums.indices {
        for j in (i + 1)..<nums.count { all.append(abs(nums[i] - nums[j])) }
    }
    return all.sorted()[k - 1]
}"""},
  {"title": "Count distances in buckets", "time": "O(n² + W)", "space": "O(W)",
   "intuition": "distances are 0…W where W = max − min. Count each distance in an array, then walk until k are used up.",
   "steps": ["count[d] += 1 for every pair.", "Subtract counts from k until it reaches ≤ 0."],
   "note": "Still visits every pair.",
   "code": """func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    let w = nums.max()! - nums.min()!
    var count = [Int](repeating: 0, count: w + 1)
    for i in nums.indices {
        for j in (i + 1)..<nums.count { count[abs(nums[i] - nums[j])] += 1 }
    }
    var left = k
    for d in 0...w {
        left -= count[d]
        if left <= 0 { return d }
    }
    return w
}"""},
  {"title": "Binary search d, count pairs with a window", "time": "O(n log n + n log W)", "space": "O(1) extra",
   "intuition": "after sorting, pairs with distance ≤ d ending at r are those with l in a window: move l right while a[r] − a[l] &gt; d. That counts all pairs ≤ d in O(n). Then binary search the first d with count ≥ k.",
   "steps": ["Sort; lo = 0, hi = max − min.", "count(mid) ≥ k → hi = mid; else lo = mid + 1.", "count: sliding window adding r − l per r."],
   "note": "Search on the answer + a sliding-window check.",
   "code": """func smallestDistancePair(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    func pairs(within d: Int) -> Int {  // pairs with distance <= d
        var count = 0, l = 0
        for r in a.indices {
            while a[r] - a[l] > d { l += 1 }
            count += r - l
        }
        return count
    }
    var lo = 0, hi = a.last! - a[0]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if pairs(within: mid) >= k { hi = mid } else { lo = mid + 1 }
    }
    return lo
}""",
   "why": "<b>Why is lo always a real distance?</b> The first d with count ≥ k is exactly the k-th smallest: count(d − 1) &lt; k ≤ count(d) means some pair has distance exactly d."},
 ],
 "dry": {"intro": "nums = <code>[1, 6, 1]</code> → sorted [1, 1, 6], k = 3 · approach 3",
  "headers": ["lo", "hi", "mid", "Pairs ≤ mid", "Action"],
  "rows": [["0","5","2","1","&lt; 3 → lo = 3"],["3","5","4","1","lo = 5"],["5","5","—","—","→ 5 ✓"]],
  "hit": 2, "note": "Only the pair (1, 1) is within 4; all three pairs are within 5."},
 "side": [["Sort all distances", "O(n² log n)", "O(n²)", "Small n"],
          ["Bucket counts", "O(n² + W)", "O(W)", "Small values"],
          ["Search + window count", "O(n log n + n log W)", "O(1)", "Default answer"]],
 "trigger": "\"<b>k-th smallest</b>\" of something you can't list cheaply → binary search the value, count how many are ≤ it.",
 "edges": "Duplicates (distance 0) · k = 1 · k = all pairs → max − min.",
 "related": "#378 Kth Smallest Element in a Sorted Matrix · #668 Kth Smallest Number in Multiplication Table · #4 Median of Two Sorted Arrays",
 "recall": "Sort; search d in [0, max − min]; count pairs ≤ d with a window (count += r − l); first d with count ≥ k.",
}

ON_ANSWER = [KOKO, SHIP, BOUQUETS, MAGNETIC, SPLIT_ARRAY]
ON_MATRIX = [MATRIX_I, MATRIX_II]
ADVANCED = [RANDOM_PICK, K_CLOSEST, HEATERS, MEDIAN, PAIR_DISTANCE]
