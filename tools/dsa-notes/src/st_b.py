# Stacks · Monotonic Stack (20). Tested in /home/claude/tests/st_ports.py.

NGE_I = {
 "id": "next-greater-element-i", "lc": 496, "title": "Next Greater Element I", "diff": "Easy",
 "tags": ["Monotonic stack", "Hash map"], "tech": "Pop smaller values when a bigger one arrives",
 "problem": ["nums1 is a subset of nums2 (all distinct). For each x in nums1, find the first value to the right of x <i>in nums2</i> that is greater, or −1.",
             "Walk nums2 once. Values still waiting for something bigger sit on a stack; a bigger value answers all the smaller ones on top."],
 "bullets": ["1 ≤ nums1 ≤ nums2 ≤ 1000; values distinct.", "Follow-up: O(nums1 + nums2)."],
 "example": "nums1 = [4, 1, 2]\nnums2 = [1, 3, 4, 2]\n→ [-1, 3, -1]",
 "example_note": "4 and 2 have nothing bigger to their right in nums2.",
 "approaches": [
  {"title": "Find x in nums2, scan right", "time": "O(n₁ · n₂)", "space": "O(1) extra",
   "intuition": "for each query, locate it in nums2 and look right for the first bigger value.",
   "steps": ["j = firstIndex(of: x).", "First value &gt; x after j, else −1."],
   "note": "Fine at 1000 × 1000; fails the follow-up.",
   "code": """func nextGreaterElement(_ nums1: [Int],
                        _ nums2: [Int]) -> [Int] {
    nums1.map { x in
        let j = nums2.firstIndex(of: x)!
        return nums2[(j + 1)...].first { $0 > x } ?? -1
    }
}"""},
  {"title": "Decreasing stack over nums2 + dictionary", "time": "O(n₁ + n₂)", "space": "O(n₂)",
   "intuition": "the stack holds values with no greater element yet, so it's decreasing. A new value pops every smaller one and is their answer.",
   "steps": ["For x in nums2: while top &lt; x: next[pop] = x.", "Push x.", "Answer each query from the dictionary (−1 if missing)."],
   "note": "Each value is pushed and popped once.",
   "code": """func nextGreaterElement(_ nums1: [Int],
                        _ nums2: [Int]) -> [Int] {
    var next: [Int: Int] = [:]
    var stack: [Int] = []  // values still waiting, decreasing
    for x in nums2 {
        while let top = stack.last, top < x {
            next[stack.removeLast()] = x
        }
        stack.append(x)
    }
    return nums1.map { next[$0] ?? -1 }
}"""},
 ],
 "dry": {"intro": "nums2 = <code>[1, 3, 4, 2]</code> · approach 2",
  "headers": ["x", "Popped → answer", "Stack"],
  "rows": [["1","","1"],["3","1 → 3","3"],["4","3 → 4","4"],["2","","4 2 → 4, 2 get −1 ✓"]],
  "hit": 3},
 "side": [["Scan right", "O(n₁ · n₂)", "O(1)", "Small inputs"],
          ["Stack + map", "O(n₁ + n₂)", "O(n₂)", "Default answer"]],
 "trigger": "\"Next greater to the right\" → <b>decreasing stack</b>; a bigger arrival answers everything it pops.",
 "edges": "Strictly increasing (all answered) · strictly decreasing (all −1) · single value.",
 "related": "#503 Next Greater Element II · #739 Daily Temperatures · #556 Next Greater Element III",
 "recall": "While top &lt; x: answer[pop] = x; push x. Unanswered → −1.",
}

FINAL_PRICES = {
 "id": "final-prices-discount", "lc": 1475, "title": "Final Prices With a Special Discount in a Shop", "diff": "Easy",
 "tags": ["Monotonic stack", "Next smaller"], "tech": "Next smaller-or-equal to the right",
 "problem": ["Item i gets a discount equal to prices[j] for the first j &gt; i with prices[j] ≤ prices[i] (none → no discount). Return the final prices.",
             "This is \"next smaller or equal element\": the mirror of next greater, so the stack is increasing."],
 "bullets": ["1 ≤ n ≤ 500; 1 ≤ prices ≤ 1000."],
 "example": "[8, 4, 6, 2, 3] → [4, 2, 4, 2, 3]\n[1, 2, 3, 4, 5] → [1, 2, 3, 4, 5]\n[10, 1, 1, 6]   → [9, 0, 1, 6]",
 "example_note": "Equal counts: the first 1 is discounted by the second 1.",
 "approaches": [
  {"title": "Scan right for each item", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "for each i, find the first later price ≤ it.",
   "steps": ["For i: first j &gt; i with prices[j] ≤ prices[i].", "Subtract it (or 0)."],
   "note": "Fine at n = 500.",
   "code": """func finalPrices(_ prices: [Int]) -> [Int] {
    prices.indices.map { i in
        let d = prices[(i + 1)...].first { $0 <= prices[i] }
        return prices[i] - (d ?? 0)
    }
}"""},
  {"title": "Stack of indices waiting for a discount", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds items not yet discounted (increasing prices). A price ≤ the top's price is that item's discount.",
   "steps": ["While prices[top] ≥ p: result[top] −= p; pop.", "Push j."],
   "note": "Popping on ≥ (not &gt;) is what makes equal prices count.",
   "code": """func finalPrices(_ prices: [Int]) -> [Int] {
    var result = prices
    var stack: [Int] = []  // indices still undiscounted
    for (j, p) in prices.enumerated() {
        while let i = stack.last, prices[i] >= p {
            result[i] -= p
            stack.removeLast()
        }
        stack.append(j)
    }
    return result
}"""},
 ],
 "dry": {"intro": "<code>[8, 4, 6, 2, 3]</code> · approach 2",
  "headers": ["j, p", "Discounted", "Stack (prices)"],
  "rows": [["0, 8","","8"],["1, 4","8 → 4","4"],["2, 6","","4 6"],["3, 2","6 → 4, 4 → 2","2"],["4, 3","","2 3 → [4, 2, 4, 2, 3] ✓"]],
  "hit": 4},
 "side": [["Scan right", "O(n²)", "O(1)", "Small n"],
          ["Increasing stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"First later value ≤ me\" → <b>increasing stack</b>, pop on ≥.",
 "edges": "All increasing (no discounts) · equal prices · single item.",
 "related": "#496 Next Greater Element I · #739 Daily Temperatures · #84 Largest Rectangle in Histogram",
 "recall": "While prices[top] ≥ p: result[top] −= p, pop; push j.",
}

DAILY_TEMPS = {
 "id": "daily-temperatures", "lc": 739, "title": "Daily Temperatures", "diff": "Medium",
 "tags": ["Monotonic stack", "Distance"], "tech": "Stack of indices; answer = j − i",
 "problem": ["For each day, how many days until a warmer temperature? 0 if none.",
             "Next greater element, but the answer is the distance, so the stack stores indices."],
 "bullets": ["1 ≤ n ≤ 10⁵; 30 ≤ t ≤ 100."],
 "example": "[73,74,75,71,69,72,76,73]\n→ [1, 1, 4, 2, 1, 1, 0, 0]",
 "example_note": "75 waits 4 days for 76.",
 "approaches": [
  {"title": "Scan forward from each day", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "for each day, walk right until it's warmer.",
   "steps": ["First j &gt; i with t[j] &gt; t[i]; answer j − i."],
   "note": "A falling sequence makes it quadratic.",
   "code": """func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures
    return t.indices.map { i in
        let j = t[(i + 1)...].firstIndex { $0 > t[i] }
        return j.map { $0 - i } ?? 0
    }
}"""},
  {"title": "Decreasing stack of indices", "time": "O(n)", "space": "O(n)",
   "intuition": "days waiting for a warmer day sit on the stack (temperatures decreasing). A warmer day pops each colder day and fills in the distance.",
   "steps": ["While t[top] &lt; x: answer[top] = j − top; pop.", "Push j."],
   "note": "The standard monotonic stack template.",
   "code": """func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures
    var answer = [Int](repeating: 0, count: t.count)
    var stack: [Int] = []  // indices waiting for a warmer day
    for (j, x) in t.enumerated() {
        while let i = stack.last, t[i] < x {
            answer[i] = j - i
            stack.removeLast()
        }
        stack.append(j)
    }
    return answer
}"""},
  {"title": "Right to left, jumping with known answers", "time": "O(n)", "space": "O(1) extra",
   "intuition": "go backwards. To find day i's warmer day, start at i + 1; if it isn't warmer, jump straight to its warmer day using answer[j], skipping everything in between.",
   "steps": ["j = i + 1.", "While t[j] ≤ t[i]: answer[j] == 0 → none; else j += answer[j].", "answer[i] = j − i."],
   "note": "The jumps use the output array as the only memory.",
   "code": """func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures, n = t.count
    var answer = [Int](repeating: 0, count: n)
    for i in stride(from: n - 2, through: 0, by: -1) {
        var j = i + 1
        while j < n && t[j] <= t[i] {
            if answer[j] == 0 { j = n; break }  // none warmer
            j += answer[j]  // jump to j's warmer day
        }
        if j < n { answer[i] = j - i }
    }
    return answer
}"""},
 ],
 "dry": {"intro": "<code>[73,74,75,71,69,72,76,73]</code> · approach 2",
  "headers": ["j, t", "Answered", "Stack (temps)"],
  "rows": [["0, 73","","73"],["1, 74","73: 1","74"],["2, 75","74: 1","75"],["3–4","","75 71 69"],["5, 72","69: 1, 71: 2","75 72"],["6, 76","72: 1, 75: 4","76"],["7, 73","","76 73 → rest 0 ✓"]],
  "hit": 5, "mono": [1]},
 "side": [["Scan forward", "O(n²)", "O(1)", "Small n"],
          ["Stack", "O(n)", "O(n)", "Default answer"],
          ["Backward jumps", "O(n)", "O(1) extra", "Space trick"]],
 "trigger": "\"How long until something bigger\" → <b>stack of indices</b>, answer j − i on pop.",
 "edges": "Strictly decreasing (all 0) · equal temperatures (not warmer) · n = 1.",
 "related": "#496 Next Greater Element I · #901 Online Stock Span · #1944 Number of Visible People in a Queue",
 "recall": "While t[top] &lt; t[j]: answer[top] = j − top, pop; push j.",
}

NGE_II = {
 "id": "next-greater-element-ii", "lc": 503, "title": "Next Greater Element II", "diff": "Medium",
 "tags": ["Monotonic stack", "Circular"], "tech": "Walk the array twice",
 "problem": ["The array is circular: after the last element comes the first. For each element, return the next greater value going around, or −1.",
             "Walking the array twice simulates the wrap-around: by the second lap, every element has seen everything after it."],
 "bullets": ["1 ≤ n ≤ 10⁴; values may repeat."],
 "example": "[1, 2, 1]       → [2, -1, 2]\n[1, 2, 3, 4, 3] → [2, 3, 4, -1, 4]",
 "example_note": "The last 1 wraps around to find 2.",
 "approaches": [
  {"title": "Check up to n − 1 steps around", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "for each i, look at (i + 1) % n, (i + 2) % n, … for something bigger.",
   "steps": ["For s in 1..&lt;n: nums[(i + s) % n] &gt; nums[i] → answer."],
   "note": "10⁸ steps at the limit.",
   "code": """func nextGreaterElements(_ nums: [Int]) -> [Int] {
    let n = nums.count
    return (0..<n).map { i in
        for s in 1..<max(n, 1) where nums[(i + s) % n] > nums[i] {
            return nums[(i + s) % n]
        }
        return -1
    }
}"""},
  {"title": "Decreasing stack over 2n steps", "time": "O(n)", "space": "O(n)",
   "intuition": "run the usual stack over indices 0…2n − 1 using k % n. Only push during the first lap; the second lap only answers.",
   "steps": ["x = nums[k % n].", "While nums[top] &lt; x: result[pop] = x.", "k &lt; n → push k."],
   "note": "Each index is pushed once and popped at most once.",
   "code": """func nextGreaterElements(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var result = [Int](repeating: -1, count: n)
    var stack: [Int] = []
    for k in 0..<(2 * n) {  // second lap = wrap-around
        let x = nums[k % n]
        while let i = stack.last, nums[i] < x {
            result[i] = x
            stack.removeLast()
        }
        if k < n { stack.append(k) }
    }
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 1]</code> · approach 2",
  "headers": ["k", "x", "Answered", "Stack (idx)"],
  "rows": [["0","1","","0"],["1","2","0 → 2","1"],["2","1","","1 2"],["3 (lap 2)","1","",""],["4","2","2 → 2","1 → [2, −1, 2] ✓"]],
  "hit": 4},
 "side": [["Look around", "O(n²)", "O(1)", "Small n"],
          ["2n stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Circular array + next greater → <b>iterate 2n with k % n</b>, push only in the first lap.",
 "edges": "All equal (all −1) · the maximum (−1) · n = 1.",
 "related": "#496 Next Greater Element I · #739 Daily Temperatures · #2454 Next Greater Element IV",
 "recall": "for k in 0..&lt;2n: x = nums[k % n]; pop smaller, answer x; push k only if k &lt; n.",
}

STOCK_SPAN = {
 "id": "online-stock-span", "lc": 901, "title": "Online Stock Span", "diff": "Medium",
 "tags": ["Monotonic stack", "Design", "Online"], "tech": "Absorb smaller days' spans",
 "problem": ["next(price) returns today's span: the number of consecutive days, ending today, whose price was ≤ today's.",
             "Once a day is beaten, it never matters again by itself: fold its span into today's and forget it."],
 "bullets": ["1 ≤ price ≤ 10⁵; up to 10⁴ calls."],
 "example": "prices 100 80 60 70 60 75 85\nspans    1  1  1  2  1  4  6",
 "example_note": "75 covers 60, 70, 60 and itself.",
 "approaches": [
  {"title": "Store all prices, count backwards", "time": "O(n) per call", "space": "O(n)",
   "intuition": "walk back from today while prices are ≤ today's.",
   "steps": ["Append price.", "Count back while ≤ price."],
   "note": "A rising series makes every call scan everything.",
   "code": """class StockSpanner {
    private var prices: [Int] = []
    func next(_ price: Int) -> Int {
        prices.append(price)
        var span = 0
        for p in prices.reversed() {
            if p > price { break }
            span += 1
        }
        return span
    }
}"""},
  {"title": "Stack of (price, span)", "time": "Amortised O(1)", "space": "O(n)",
   "intuition": "the stack holds strictly decreasing prices, each with how many days it already covers. Today pops every price ≤ it and adds their spans to its own.",
   "steps": ["span = 1.", "While top.price ≤ price: span += pop.span.", "Push (price, span)."],
   "note": "Each day is pushed and popped once in total.",
   "code": """class StockSpanner {
    private var stack: [(price: Int, span: Int)] = []
    func next(_ price: Int) -> Int {
        var span = 1
        while let top = stack.last, top.price <= price {
            span += top.span  // absorb the beaten days
            stack.removeLast()
        }
        stack.append((price, span))
        return span
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["price", "Absorbed", "span", "Stack"],
  "rows": [["100, 80, 60","","1, 1, 1","100 80 60"],["70","60 (1)","2","100 80 70"],["60","","1","… 70 60"],["75","60 (1), 70 (2)","4","100 80 75"],["85","75 (4), 80 (1)","6 ✓","100 85"]],
  "hit": 4},
 "side": [["Count back", "O(n) / call", "O(n)", "Simple"],
          ["(price, span) stack", "O(1) amortised", "O(n)", "Default answer"]],
 "trigger": "Streaming \"how far back until something bigger\" → <b>stack that stores spans</b>.",
 "edges": "Equal prices (≤ counts) · always rising · always falling.",
 "related": "#739 Daily Temperatures · #155 Min Stack · #496 Next Greater Element I",
 "recall": "span = 1; while top.price ≤ price: span += pop.span; push (price, span).",
}

OCEAN_VIEW = {
 "id": "buildings-ocean-view", "lc": 1762, "title": "Buildings With an Ocean View", "diff": "Medium",
 "tags": ["Monotonic stack", "Scan from right", "Premium"], "tech": "Taller than everything to its right",
 "problem": ["The ocean is to the right. A building has a view if every building to its right is strictly shorter. Return those indices in increasing order.",
             "Scanning from the right, you only need the tallest building seen so far."],
 "bullets": ["1 ≤ n ≤ 10⁵.", "LeetCode Premium problem."],
 "example": "[4, 2, 3, 1] → [0, 2, 3]\n[4, 3, 2, 1] → [0, 1, 2, 3]\n[1, 3, 2, 4] → [3]",
 "example_note": "Building 1 (height 2) is blocked by height 3.",
 "approaches": [
  {"title": "Check everything to the right", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "for each building, check whether all later buildings are shorter.",
   "steps": ["Keep i if heights[(i + 1)...] are all &lt; heights[i]."],
   "note": "Quadratic for increasing heights.",
   "code": """func findBuildings(_ heights: [Int]) -> [Int] {
    heights.indices.filter { i in
        heights[(i + 1)...].allSatisfy { $0 < heights[i] }
    }
}"""},
  {"title": "Left to right with a stack", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds buildings that still have a view. A new building blocks every one on the stack that isn't taller than it.",
   "steps": ["While heights[top] ≤ h: pop.", "Push i.", "The stack is the answer, already in order."],
   "note": "Useful when buildings arrive one at a time from the left.",
   "code": """func findBuildings(_ heights: [Int]) -> [Int] {
    var stack: [Int] = []  // buildings that still see the sea
    for (i, h) in heights.enumerated() {
        while let top = stack.last, heights[top] <= h {
            stack.removeLast()  // now blocked by i
        }
        stack.append(i)
    }
    return stack
}"""},
  {"title": "Right to left with the tallest so far", "time": "O(n)", "space": "O(1) extra",
   "intuition": "walk from the ocean. A building has a view exactly when it's taller than every building seen so far.",
   "steps": ["tallest = 0.", "heights[i] &gt; tallest → record i, update tallest.", "Reverse the result."],
   "note": "The stack from approach 2 collapses to a single number.",
   "code": """func findBuildings(_ heights: [Int]) -> [Int] {
    var result: [Int] = [], tallest = 0  // tallest to the right
    for i in heights.indices.reversed() where heights[i] > tallest {
        result.append(i)
        tallest = heights[i]
    }
    return result.reversed()
}"""},
 ],
 "dry": {"intro": "<code>[4, 2, 3, 1]</code> · approach 3",
  "headers": ["i", "height", "tallest before", "View?"],
  "rows": [["3","1","0","yes"],["2","3","1","yes"],["1","2","3","no"],["0","4","3","yes → [0, 2, 3] ✓"]],
  "hit": 3},
 "side": [["Check right", "O(n²)", "O(1)", "Brute force"],
          ["Stack", "O(n)", "O(n)", "Streaming from left"],
          ["Tallest from right", "O(n)", "O(1) extra", "Default answer"]],
 "trigger": "\"Nothing to the right as tall\" → scan <b>from the right with a running max</b>.",
 "edges": "Equal heights (blocked) · strictly increasing · single building.",
 "related": "#1944 Number of Visible People in a Queue · #739 Daily Temperatures",
 "recall": "From the right: keep i if heights[i] &gt; tallest; update tallest; reverse.",
}

CAR_FLEET = {
 "id": "car-fleet", "lc": 853, "title": "Car Fleet", "diff": "Medium",
 "tags": ["Sorting", "Stack", "Arrival times"], "tech": "Sort by position, compare arrival times",
 "problem": ["Cars drive toward target at fixed speeds; a car can't pass the car ahead, so a faster car that catches up joins it as one fleet (at the slower speed). Return how many fleets arrive.",
             "Go from the car nearest the target backwards. A car whose solo arrival time is ≤ the fleet ahead of it catches up and merges; a slower one starts a new fleet."],
 "bullets": ["1 ≤ n ≤ 10⁵; positions distinct and &lt; target.", "Catching up exactly at the target still counts as one fleet."],
 "example": "target 12\npos   [10, 8, 0, 5, 3]\nspeed [ 2, 4, 1, 1, 3]\n→ 3",
 "example_note": "Times: 1, 1, 12, 7, 3. Cars at 10 and 8 meet; 5 and 3 meet; 0 is alone.",
 "approaches": [
  {"title": "Sort, then a stack of fleet times", "time": "O(n log n)", "space": "O(n)",
   "intuition": "process cars from closest to farthest. Push a car's arrival time only if it's later than the fleet ahead (top); otherwise it joins that fleet.",
   "steps": ["Sort by position, descending.", "t = (target − p) / s.", "t ≤ top → merge (skip); else push.", "Answer = stack.count."],
   "note": "Shows the fleets explicitly.",
   "code": """func carFleet(_ target: Int, _ position: [Int],
              _ speed: [Int]) -> Int {
    let cars = zip(position, speed).sorted { $0.0 > $1.0 }
    var stack: [Double] = []  // arrival time of each fleet
    for (p, s) in cars {
        let t = Double(target - p) / Double(s)
        if let last = stack.last, t <= last { continue }  // joins
        stack.append(t)
    }
    return stack.count
}"""},
  {"title": "Sort, then track the slowest time ahead", "time": "O(n log n)", "space": "O(n) for the sort",
   "intuition": "only the top of that stack is ever read, so keep just the latest fleet's arrival time.",
   "steps": ["Same order.", "t &gt; slowest → new fleet; slowest = t."],
   "note": "The sort dominates either way.",
   "code": """func carFleet(_ target: Int, _ position: [Int],
              _ speed: [Int]) -> Int {
    let cars = zip(position, speed).sorted { $0.0 > $1.0 }
    var fleets = 0, slowest = 0.0  // latest arrival ahead
    for (p, s) in cars {
        let t = Double(target - p) / Double(s)
        if t > slowest { fleets += 1; slowest = t }
    }
    return fleets
}""",
   "why": "<b>Exact compare:</b> to avoid floating point, compare (target − p₁) · s₂ with (target − p₂) · s₁ instead of dividing."},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Car (pos)", "Time", "Action", "Fleets"],
  "rows": [["10","1","new","1"],["8","1","≤ 1 → joins","1"],["5","7","new","1 7"],["3","3","≤ 7 → joins","1 7"],["0","12","new","1 7 12 → 3 ✓"]],
  "hit": 4},
 "side": [["Stack of times", "O(n log n)", "O(n)", "Visual"],
          ["Slowest time", "O(n log n)", "O(n) sort", "Default answer"]],
 "trigger": "Things that merge when the one behind is faster → <b>sort by position</b> and compare <b>arrival times</b> from the front.",
 "edges": "One car · all merge · equal arrival times · catching up exactly at target.",
 "related": "#1776 Car Fleet II · #2211 Count Collisions on a Road",
 "recall": "Sort by position desc; t = (target − p) / s; new fleet when t &gt; slowest.",
}

REMOVE_K = {
 "id": "remove-k-digits", "lc": 402, "title": "Remove K Digits", "diff": "Medium",
 "tags": ["Monotonic stack", "Greedy"], "tech": "Pop a bigger digit when a smaller one comes",
 "problem": ["Remove exactly k digits from the number string to make the smallest possible number. Return it without leading zeros (\"0\" if empty).",
             "A smaller digit earlier always wins. So whenever a digit is smaller than the one before it, delete the one before it."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; no leading zeros except \"0\"."],
 "example": "\"1432219\", k = 3 → \"1219\"\n\"10200\",   k = 1 → \"200\"\n\"10\",      k = 2 → \"0\"",
 "example_note": "\"0200\" loses its leading zero.",
 "approaches": [
  {"title": "k rounds: delete the first peak", "time": "O(n · k)", "space": "O(n)",
   "intuition": "each round, delete the first digit that's bigger than its right neighbour (or the last digit if they never fall).",
   "steps": ["Find the first i with c[i] &gt; c[i + 1].", "Remove it; repeat k times.", "Strip leading zeros."],
   "note": "Correct greedy, but each round rescans.",
   "code": """func removeKdigits(_ num: String, _ k: Int) -> String {
    var c = Array(num)
    for _ in 0..<k {
        var i = 0
        while i + 1 < c.count && c[i] <= c[i + 1] { i += 1 }
        c.remove(at: i)  // the first digit bigger than its next
    }
    let result = c.drop(while: { $0 == "0" })
    return result.isEmpty ? "0" : String(result)
}"""},
  {"title": "Increasing stack, one pass", "time": "O(n)", "space": "O(n)",
   "intuition": "keep the digits on a non-decreasing stack. A smaller digit pops bigger ones while deletions remain. Leftover deletions come off the end, where the digits are largest.",
   "steps": ["While k &gt; 0 and top &gt; d: pop, k −= 1.", "Push d.", "Drop k more from the end.", "Strip leading zeros."],
   "note": "Each digit is pushed and popped once.",
   "code": """func removeKdigits(_ num: String, _ k: Int) -> String {
    var stack: [Character] = [], k = k
    for d in num {
        while k > 0, let top = stack.last, top > d {
            stack.removeLast(); k -= 1
        }
        stack.append(d)
    }
    stack.removeLast(k)  // still deleting: the end is largest
    let result = stack.drop(while: { $0 == "0" })
    return result.isEmpty ? "0" : String(result)
}"""},
 ],
 "dry": {"intro": "<code>\"1432219\"</code>, k = 3 · approach 2",
  "headers": ["Digit", "Popped", "k left", "Stack"],
  "rows": [["1","","3","1"],["4","","3","1 4"],["3","4","2","1 3"],["2","3","1","1 2"],["2","","1","1 2 2"],["1","2","0","1 2 1"],["9","","0","1 2 1 9 → \"1219\" ✓"]],
  "hit": 5},
 "side": [["k rounds", "O(n · k)", "O(n)", "Greedy, slow"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Smallest (or largest) result after deleting k items, keeping order → <b>monotonic stack with a deletion budget</b>.",
 "edges": "k == n → \"0\" · leading zeros · non-decreasing digits (delete from the end).",
 "related": "#316 Remove Duplicate Letters · #321 Create Maximum Number · #1673 Find the Most Competitive Subsequence",
 "recall": "While k &gt; 0 and top &gt; d: pop; push d; drop k from the end; strip zeros.",
}

REMOVE_DUP_LETTERS = {
 "id": "remove-duplicate-letters", "lc": 316, "title": "Remove Duplicate Letters", "diff": "Medium",
 "tags": ["Monotonic stack", "Greedy", "Last index"], "tech": "Pop a bigger letter if it appears later",
 "problem": ["Remove duplicate letters so each appears exactly once, and return the lexicographically smallest such result (a subsequence of s).",
             "Like Remove K Digits, but you may only drop a letter from the stack if another copy of it is still coming."],
 "bullets": ["1 ≤ n ≤ 10⁴; lowercase letters.", "Same as #1081 Smallest Subsequence of Distinct Characters."],
 "example": "\"bcabc\"    → \"abc\"\n\"cbacdcbc\" → \"acdb\"",
 "example_note": "In \"cbacdcbc\", the last d is the only d, so it stays before the final b.",
 "approaches": [
  {"title": "Pick the first letter, recurse", "time": "O(26 · n)", "space": "O(n)",
   "intuition": "the first letter of the answer is the smallest letter whose position still leaves every other letter after it. Take it, remove its other copies, and repeat on the rest.",
   "steps": ["Scan, tracking the smallest letter; stop when some letter's last copy is passed.", "first = that letter; rest = later chars without it.", "first + recurse(rest)."],
   "note": "At most 26 rounds, each O(n).",
   "code": """func removeDuplicateLetters(_ s: String) -> String {
    let c = Array(s)
    guard !c.isEmpty else { return "" }
    var count: [Character: Int] = [:]
    for ch in c { count[ch, default: 0] += 1 }
    var pos = 0  // smallest letter before any last copy
    for (i, ch) in c.enumerated() {
        if ch < c[pos] { pos = i }
        count[ch]! -= 1
        if count[ch] == 0 { break }  // can't go further
    }
    let first = c[pos]
    let rest = c[(pos + 1)...].filter { $0 != first }
    return String(first) + removeDuplicateLetters(String(rest))
}"""},
  {"title": "Stack + last index + inStack", "time": "O(n)", "space": "O(1) (26 letters)",
   "intuition": "build the answer on a stack. Skip letters already in it. Before pushing ch, pop letters that are bigger than ch <i>and</i> appear again later, since they can be placed after ch.",
   "steps": ["last[ch] = final index of ch.", "ch in stack → skip.", "While top &gt; ch and last[top] &gt; i: pop.", "Push ch."],
   "note": "The \"appears later\" check is what makes popping safe.",
   "code": """func removeDuplicateLetters(_ s: String) -> String {
    let c = Array(s)
    var last: [Character: Int] = [:]
    for (i, ch) in c.enumerated() { last[ch] = i }
    var stack: [Character] = [], inStack = Set<Character>()
    for (i, ch) in c.enumerated() where !inStack.contains(ch) {
        while let top = stack.last, top > ch, last[top]! > i {
            inStack.remove(stack.removeLast())  // comes again
        }
        stack.append(ch)
        inStack.insert(ch)
    }
    return String(stack)
}"""},
 ],
 "dry": {"intro": "<code>\"bcabc\"</code> · approach 2",
  "headers": ["i, ch", "Popped", "Stack"],
  "rows": [["0, b","","b"],["1, c","","b c"],["2, a","c (again at 4), b (again at 3)","a"],["3, b","","a b"],["4, c","","a b c ✓"]],
  "hit": 4},
 "side": [["Pick + recurse", "O(26 · n)", "O(n)", "Clear greedy"],
          ["Stack + last index", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Smallest subsequence with each item once → <b>monotonic stack</b> that pops only items that <b>appear again later</b>.",
 "edges": "All distinct · all the same letter · already sorted.",
 "related": "#402 Remove K Digits · #1081 Smallest Subsequence of Distinct Characters · #321 Create Maximum Number",
 "recall": "Skip if in stack; pop while top &gt; ch and last[top] &gt; i; push.",
}

PATTERN_132 = {
 "id": "132-pattern", "lc": 456, "title": "132 Pattern", "diff": "Medium",
 "tags": ["Monotonic stack", "Scan from right"], "tech": "Best \"2\" = largest value popped by a \"3\"",
 "problem": ["Return whether there are i &lt; j &lt; k with nums[i] &lt; nums[k] &lt; nums[j]: small, big, middle.",
             "From the right: a \"3\" that pops smaller values makes the largest popped value a candidate \"2\". Any later-seen (further left) value below that \"2\" is the \"1\"."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁵."],
 "example": "[1, 2, 3, 4]    → false\n[3, 1, 4, 2]    → true  (1, 4, 2)\n[-1, 3, 2, 0]   → true  (-1, 3, 2)",
 "example_note": "Only the order of positions matters, not adjacency.",
 "approaches": [
  {"title": "Try every triple", "time": "O(n³)", "space": "O(1)",
   "intuition": "check nums[i] &lt; nums[k] &lt; nums[j] for all i &lt; j &lt; k.",
   "steps": ["Three nested loops."],
   "note": "Only for tiny inputs.",
   "code": """func find132pattern(_ nums: [Int]) -> Bool {
    let n = nums.count
    for i in 0..<n {
        for j in (i + 1)..<max(n, i + 1) {
            for k in (j + 1)..<max(n, j + 1)
            where nums[i] < nums[k] && nums[k] < nums[j] {
                return true
            }
        }
    }
    return false
}"""},
  {"title": "Fix the \"3\", use the smallest value before it", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each j, the best \"1\" is the minimum of everything before j. Then look for a k after j with low &lt; nums[k] &lt; nums[j].",
   "steps": ["low = running min.", "For k &gt; j: low &lt; nums[k] &lt; nums[j] → true."],
   "note": "Removes one loop.",
   "code": """func find132pattern(_ nums: [Int]) -> Bool {
    var low = Int.max  // smallest value up to j
    for j in nums.indices {
        low = min(low, nums[j])
        for k in (j + 1)..<nums.count
        where low < nums[k] && nums[k] < nums[j] {
            return true
        }
    }
    return false
}"""},
  {"title": "Decreasing stack from the right", "time": "O(n)", "space": "O(n)",
   "intuition": "scan right to left. third holds the best \"2\" seen: the largest value that has a bigger value (a \"3\") to its left among those scanned. Popping smaller values when a bigger one arrives sets third.",
   "steps": ["x &lt; third → x is the \"1\": true.", "While top &lt; x: third = pop.", "Push x."],
   "note": "third only increases, so it's always the best candidate.",
   "code": """func find132pattern(_ nums: [Int]) -> Bool {
    var stack: [Int] = [], third = Int.min  // best "2"
    for x in nums.reversed() {
        if x < third { return true }  // x is the "1"
        while let top = stack.last, top < x {
            third = stack.removeLast()  // x is a "3" for it
        }
        stack.append(x)
    }
    return false
}"""},
 ],
 "dry": {"intro": "<code>[3, 1, 4, 2]</code> · approach 3 (right to left)",
  "headers": ["x", "x &lt; third?", "Popped → third", "Stack"],
  "rows": [["2","no (−∞)","","2"],["4","no","2","4"],["1","1 &lt; 2 → true ✓","",""]],
  "hit": 2},
 "side": [["All triples", "O(n³)", "O(1)", "Tiny n"],
          ["Prefix min", "O(n²)", "O(1)", "Medium n"],
          ["Stack from right", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Pattern \"low, high, middle\" across positions → scan <b>from the right</b>; the stack's pops give the best middle.",
 "edges": "n &lt; 3 · duplicates (strict inequalities) · negatives.",
 "related": "#334 Increasing Triplet Subsequence · #962 Maximum Width Ramp",
 "recall": "Right to left: if x &lt; third → true; pop smaller into third; push x.",
}

MAX_RAMP = {
 "id": "maximum-width-ramp", "lc": 962, "title": "Maximum Width Ramp", "diff": "Medium",
 "tags": ["Monotonic stack", "Two scans"], "tech": "Candidate starts decrease; scan ends from the right",
 "problem": ["A ramp is i &lt; j with nums[i] ≤ nums[j]; its width is j − i. Return the widest ramp (0 if none).",
             "A start is only useful if it's smaller than every start before it. Those candidates form a decreasing stack; then try ends from the far right."],
 "bullets": ["2 ≤ n ≤ 5 · 10⁴."],
 "example": "[6, 0, 8, 2, 1, 5]          → 4\n[9,8,1,0,1,9,4,0,4,1]       → 7",
 "example_note": "In the first, i = 1 (0) and j = 5 (5).",
 "approaches": [
  {"title": "Every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "check all i &lt; j.",
   "steps": ["nums[i] ≤ nums[j] → best = max(best, j − i)."],
   "note": "2.5 · 10⁹ pairs at the limit.",
   "code": """func maxWidthRamp(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        for j in stride(from: nums.count - 1, to: i + best,
                        by: -1) where nums[i] <= nums[j] {
            best = j - i; break  // widest for this i
        }
    }
    return best
}"""},
  {"title": "Sort indices by value", "time": "O(n log n)", "space": "O(n)",
   "intuition": "in value order, any earlier index (smaller value) can start a ramp to the current one. Track the smallest index seen so far.",
   "steps": ["Sort indices by (value, index).", "best = max(best, j − minIndex); minIndex = min(minIndex, j)."],
   "note": "Ties by index keep equal values valid.",
   "code": """func maxWidthRamp(_ nums: [Int]) -> Int {
    let order = nums.indices.sorted {
        (nums[$0], $0) < (nums[$1], $1)
    }
    var best = 0, minIndex = Int.max
    for j in order {
        best = max(best, j - minIndex)
        minIndex = min(minIndex, j)
    }
    return best
}"""},
  {"title": "Decreasing stack of starts, ends from the right", "time": "O(n)", "space": "O(n)",
   "intuition": "push i only if nums[i] is smaller than every earlier start. Then walk j from the right: while the top start fits (≤ nums[j]), record the width and pop it, since no further-left j can beat this width for that start.",
   "steps": ["Pass 1: push strictly smaller values.", "Pass 2 (j from the end): while nums[top] ≤ nums[j]: best = max(best, j − top); pop."],
   "note": "Each index is pushed and popped once.",
   "code": """func maxWidthRamp(_ nums: [Int]) -> Int {
    var stack: [Int] = []  // candidate starts, values falling
    for (i, x) in nums.enumerated()
    where stack.isEmpty || nums[stack.last!] > x {
        stack.append(i)
    }
    var best = 0
    for j in nums.indices.reversed() {
        while let i = stack.last, nums[i] <= nums[j] {
            best = max(best, j - i)
            stack.removeLast()
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[6, 0, 8, 2, 1, 5]</code> · approach 3",
  "headers": ["Phase", "Detail", "best"],
  "rows": [["Starts","indices 0 (6), 1 (0)",""],["j = 5 (5)","1 (0) ≤ 5 → width 4, pop","4"],["j = 4…2","6 &gt; values until j = 2 (8)",""],["j = 2 (8)","0 (6) ≤ 8 → width 2","4 ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["All pairs", "O(n²)", "O(1)", "Brute force"],
          ["Sort indices", "O(n log n)", "O(n)", "Neat idea"],
          ["Stack + right scan", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Maximise j − i subject to a[i] ≤ a[j] → <b>decreasing stack of starts</b>, then ends from the right.",
 "edges": "Strictly decreasing (0) · all equal (n − 1) · n = 2.",
 "related": "#1124 Longest Well-Performing Interval · #456 132 Pattern · #739 Daily Temperatures",
 "recall": "Push i if smaller than every earlier start; from the right, pop starts ≤ nums[j], best = j − i.",
}

MAX_CHUNKS = {
 "id": "max-chunks-sorted", "lc": 769, "title": "Max Chunks To Make Sorted", "diff": "Medium",
 "tags": ["Prefix max", "Monotonic stack"], "tech": "Cut where max so far == index",
 "problem": ["arr is a permutation of 0…n − 1. Split it into the most chunks such that sorting each chunk and joining them gives the sorted array.",
             "A cut after position i works exactly when arr[0…i] contains the values 0…i, which for a permutation means max(arr[0…i]) == i."],
 "bullets": ["1 ≤ n ≤ 10; a permutation of 0…n − 1."],
 "example": "[4, 3, 2, 1, 0] → 1\n[1, 0, 2, 3, 4] → 4\n  [1, 0] [2] [3] [4]",
 "example_note": "Any cut in the first example leaves a 0 on the wrong side.",
 "approaches": [
  {"title": "Stack of chunk maxima", "time": "O(n)", "space": "O(n)",
   "intuition": "each chunk is represented by its max. A new value smaller than some chunk maxima must merge those chunks (and itself) into one, keeping the largest max.",
   "steps": ["top = x.", "While stack.last &gt; x: top = max(top, pop).", "Push top; answer = stack.count."],
   "note": "Also works with duplicates and any values (#768 Max Chunks To Make Sorted II).",
   "code": """func maxChunksToSorted(_ arr: [Int]) -> Int {
    var stack: [Int] = []  // max of each chunk, increasing
    for x in arr {
        var top = x
        while let last = stack.last, last > x {
            top = max(top, stack.removeLast())  // merge chunks
        }
        stack.append(top)
    }
    return stack.count
}"""},
  {"title": "Prefix max equals index", "time": "O(n)", "space": "O(1)",
   "intuition": "keep the running maximum; whenever it equals i, the first i + 1 values are exactly 0…i, so a chunk can end here.",
   "steps": ["maxSoFar = max(maxSoFar, x).", "maxSoFar == i → chunks += 1."],
   "note": "Relies on the permutation; the stack version doesn't.",
   "code": """func maxChunksToSorted(_ arr: [Int]) -> Int {
    var chunks = 0, maxSoFar = 0
    for (i, x) in arr.enumerated() {
        maxSoFar = max(maxSoFar, x)
        if maxSoFar == i { chunks += 1 }  // holds exactly 0…i
    }
    return chunks
}"""},
 ],
 "dry": {"intro": "<code>[1, 0, 2, 3, 4]</code> · approach 2",
  "headers": ["i", "x", "maxSoFar", "Cut?"],
  "rows": [["0","1","1","no"],["1","0","1","yes (1)"],["2","2","2","yes (2)"],["3","3","3","yes (3)"],["4","4","4","yes → 4 ✓"]],
  "hit": 4},
 "side": [["Chunk-max stack", "O(n)", "O(n)", "General (#768)"],
          ["Prefix max", "O(n)", "O(1)", "Default answer here"]],
 "trigger": "Split into independently sortable chunks → cut where the <b>prefix max</b> fits (or merge chunks on a <b>stack of maxima</b>).",
 "edges": "Already sorted (n chunks) · reversed (1 chunk) · n = 1.",
 "related": "#768 Max Chunks To Make Sorted II · #581 Shortest Unsorted Continuous Subarray",
 "recall": "chunks += 1 whenever max(arr[0…i]) == i.",
}

UNSORTED_SUB = {
 "id": "shortest-unsorted-subarray", "lc": 581, "title": "Shortest Unsorted Continuous Subarray", "diff": "Medium",
 "tags": ["Monotonic stack", "Two scans"], "tech": "Last index below the max, first above the min",
 "problem": ["Find the shortest subarray that, if sorted, makes the whole array sorted. Return its length.",
             "An element is out of place if something bigger comes before it, or something smaller comes after it. The window spans the outermost such elements."],
 "bullets": ["1 ≤ n ≤ 10⁴.", "Follow-up: O(n)."],
 "example": "[2, 6, 4, 8, 10, 9, 15] → 5\n[1, 2, 3, 4]            → 0\n[1]                     → 0",
 "example_note": "Sorting [6, 4, 8, 10, 9] fixes everything.",
 "approaches": [
  {"title": "Sort a copy, compare", "time": "O(n log n)", "space": "O(n)",
   "intuition": "positions that differ from the sorted array must be inside the window.",
   "steps": ["s = sorted.", "First and last i with nums[i] ≠ s[i]."],
   "note": "Simple, but sorting is more than needed.",
   "code": """func findUnsortedSubarray(_ nums: [Int]) -> Int {
    let s = nums.sorted()
    let diff = nums.indices.filter { nums[$0] != s[$0] }
    guard let l = diff.first, let r = diff.last else { return 0 }
    return r - l + 1
}"""},
  {"title": "Stacks find where each side must start", "time": "O(n)", "space": "O(n)",
   "intuition": "left to right with an increasing stack: anything popped is out of place, and the smallest popped index is the left edge. Right to left with a decreasing stack gives the right edge.",
   "steps": ["Forward: pop while nums[top] &gt; nums[i]; left = min(left, popped).", "Backward: pop while nums[top] &lt; nums[i]; right = max(right, popped)."],
   "note": "Each index is pushed and popped at most once per pass.",
   "code": """func findUnsortedSubarray(_ nums: [Int]) -> Int {
    var left = nums.count, right = -1, stack: [Int] = []
    for i in nums.indices {
        while let t = stack.last, nums[t] > nums[i] {
            left = min(left, stack.removeLast())
        }
        stack.append(i)
    }
    stack.removeAll()
    for i in nums.indices.reversed() {
        while let t = stack.last, nums[t] < nums[i] {
            right = max(right, stack.removeLast())
        }
        stack.append(i)
    }
    return right > left ? right - left + 1 : 0
}"""},
  {"title": "Running max from the left, running min from the right", "time": "O(n)", "space": "O(1)",
   "intuition": "going right, the last i with nums[i] &lt; max so far is the right edge. Going left, the last j with nums[j] &gt; min so far is the left edge. Do both in one loop.",
   "steps": ["maxSeen from the left; nums[i] &lt; maxSeen → end = i.", "minSeen from the right; nums[j] &gt; minSeen → start = j.", "end == −1 → 0."],
   "note": "Only two numbers of state per direction.",
   "code": """func findUnsortedSubarray(_ nums: [Int]) -> Int {
    let n = nums.count
    var maxSeen = Int.min, minSeen = Int.max
    var end = -1, start = 0
    for i in 0..<n {
        maxSeen = max(maxSeen, nums[i])
        if nums[i] < maxSeen { end = i }  // bigger value before
        let j = n - 1 - i
        minSeen = min(minSeen, nums[j])
        if nums[j] > minSeen { start = j }  // smaller value after
    }
    return end == -1 ? 0 : end - start + 1
}"""},
 ],
 "dry": {"intro": "<code>[2, 6, 4, 8, 10, 9, 15]</code> · approach 3",
  "headers": ["Direction", "Out of place", "Edge"],
  "rows": [["Left → right (max)","4 (max 6), 9 (max 10)","end = 5"],["Right → left (min)","10 (min 9), 8? no, 6 (min 4)","start = 1"],["Length","5 − 1 + 1","5 ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Sort + compare", "O(n log n)", "O(n)", "Simplest"],
          ["Two stacks", "O(n)", "O(n)", "Shows the edges"],
          ["Running max / min", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Smallest window to sort → right edge = last value <b>below the running max</b>; left edge = last value <b>above the running min</b> from the right.",
 "edges": "Already sorted (0) · reversed (n) · duplicates.",
 "related": "#769 Max Chunks To Make Sorted · #1574 Shortest Subarray to be Removed to Make Array Sorted",
 "recall": "end = last i below max-so-far; start = last j above min-so-far from the right; end − start + 1.",
}

NEXT_GREATER_NODE = {
 "id": "next-greater-node-linked-list", "lc": 1019, "title": "Next Greater Node In Linked List", "diff": "Medium",
 "tags": ["Monotonic stack", "Linked list"], "tech": "Copy values, then next greater",
 "problem": ["For each node, find the value of the first later node with a strictly larger value (0 if none). Return the answers as an array.",
             "Next greater element on a list: copy the values out, then run the usual stack."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "2 → 1 → 5          → [5, 5, 0]\n2 → 7 → 4 → 3 → 5  → [7, 0, 5, 5, 0]",
 "example_note": "Missing answers are 0 here, not −1.",
 "approaches": [
  {"title": "From each node, walk forward", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "for each node, walk the rest of the list for a bigger value.",
   "steps": ["For node a: first later b with b.val &gt; a.val.", "Append b.val or 0."],
   "note": "Falling lists make it quadratic.",
   "code": """func nextLargerNodes(_ head: ListNode?) -> [Int] {
    var answer: [Int] = [], a = head
    while let node = a {
        var b = node.next
        while let n = b, n.val <= node.val { b = n.next }
        answer.append(b?.val ?? 0)
        a = node.next
    }
    return answer
}"""},
  {"title": "Values into an array, then a decreasing stack", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack needs to write answers by index, so copy the values first. Then it's exactly Next Greater Element.",
   "steps": ["vals = all values.", "While vals[top] &lt; x: answer[pop] = x.", "Push j."],
   "note": "The output is an array anyway, so the copy costs nothing extra in big-O.",
   "code": """func nextLargerNodes(_ head: ListNode?) -> [Int] {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    var answer = [Int](repeating: 0, count: vals.count)
    var stack: [Int] = []  // indices waiting for a bigger value
    for (j, x) in vals.enumerated() {
        while let i = stack.last, vals[i] < x {
            answer[i] = x
            stack.removeLast()
        }
        stack.append(j)
    }
    return answer
}"""},
 ],
 "dry": {"intro": "<code>2 → 7 → 4 → 3 → 5</code> · approach 2",
  "headers": ["j, x", "Answered", "Stack (values)"],
  "rows": [["0, 2","","2"],["1, 7","2 → 7","7"],["2, 4","","7 4"],["3, 3","","7 4 3"],["4, 5","3 → 5, 4 → 5","7 5 → [7, 0, 5, 5, 0] ✓"]],
  "hit": 4},
 "side": [["Walk forward", "O(n²)", "O(1)", "No copy"],
          ["Array + stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Next greater on a list → <b>copy to an array</b> (or store (index, value) on the stack) and run the template.",
 "edges": "Single node · increasing · equal values (not greater).",
 "related": "#496 Next Greater Element I · #739 Daily Temperatures",
 "recall": "Copy values; while vals[top] &lt; x: answer[top] = x, pop; push j.",
}

SUM_MINS = {
 "id": "sum-subarray-minimums", "lc": 907, "title": "Sum of Subarray Minimums", "diff": "Medium",
 "tags": ["Monotonic stack", "Contribution"], "tech": "arr[m] × choices left × choices right",
 "problem": ["Return the sum of min(sub) over every contiguous subarray, modulo 10⁹ + 7.",
             "Flip the question: for each element, in how many subarrays is it the minimum? That count is (choices of start) × (choices of end), bounded by the nearest smaller values on each side."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁴; 1 ≤ arr[i] ≤ 3 · 10⁴."],
 "example": "[3, 1, 2, 4]     → 17\n[11, 81, 94, 43, 3] → 444",
 "example_note": "Minimums of the 10 subarrays of [3,1,2,4]: 3,1,2,4,1,1,2,1,1,1.",
 "approaches": [
  {"title": "Every start, running minimum", "time": "O(n²)", "space": "O(1)",
   "intuition": "extend each start to the right, keeping the minimum, and add it each step.",
   "steps": ["For i: m = arr[i]; for j ≥ i: m = min(m, arr[j]); total += m."],
   "note": "4.5 · 10⁸ steps at the limit: too slow.",
   "code": """func sumSubarrayMins(_ arr: [Int]) -> Int {
    let mod = 1_000_000_007
    var total = 0
    for i in arr.indices {
        var m = arr[i]
        for j in i..<arr.count {
            m = min(m, arr[j])
            total = (total + m) % mod
        }
    }
    return total
}"""},
  {"title": "Contribution via an increasing stack", "time": "O(n)", "space": "O(n)",
   "intuition": "when index m is popped by i (arr[i] ≤ arr[m]), i is m's next smaller-or-equal, and the new top is its previous strictly smaller. So arr[m] is the minimum of (m − prev) · (i − m) subarrays.",
   "steps": ["Loop i = 0…n, with a −∞ sentinel at n.", "While arr[top] ≥ x: pop m; left = m − newTop; right = i − m.", "total += arr[m] · left · right."],
   "note": "≥ on one side and &gt; on the other counts subarrays with equal minimums exactly once.",
   "code": """func sumSubarrayMins(_ arr: [Int]) -> Int {
    let mod = 1_000_000_007, n = arr.count
    var stack: [Int] = [], total = 0  // increasing values
    for i in 0...n {
        let x = i < n ? arr[i] : Int.min  // sentinel flushes
        while let m = stack.last, arr[m] >= x {
            stack.removeLast()
            let left = m - (stack.last ?? -1)  // start choices
            let right = i - m  // end choices
            total = (total + arr[m] * left * right) % mod
        }
        stack.append(i)
    }
    return total
}"""},
 ],
 "dry": {"intro": "<code>[3, 1, 2, 4]</code> · approach 2",
  "headers": ["Popped m", "By i", "left × right", "Adds"],
  "rows": [["0 (3)","1","1 × 1","3"],["3 (4)","4 (end)","1 × 1","4"],["2 (2)","4","2 × 2","8"],["1 (1)","4","2 × 3","6"],["Total","","","3 + 4 + 8 + 6 = 21?"]],
  "hit": 4, "mono": [2, 3]},
 "side": [["All starts", "O(n²)", "O(1)", "Small n"],
          ["Contribution stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"Sum of min (or max) over all subarrays\" → <b>contribution</b>: arr[m] × (m − prevLess) × (nextLessEq − m).",
 "edges": "Equal values (count once) · single element · the modulo.",
 "related": "#2104 Sum of Subarray Ranges · #84 Largest Rectangle in Histogram · #2281 Sum of Total Strength of Wizards",
 "recall": "Pop m when arr[i] ≤ arr[m]: total += arr[m] · (m − top) · (i − m); sentinel at n.",
}

SUM_RANGES = {
 "id": "sum-subarray-ranges", "lc": 2104, "title": "Sum of Subarray Ranges", "diff": "Medium",
 "tags": ["Monotonic stack", "Contribution"], "tech": "Σ max − Σ min",
 "problem": ["The range of a subarray is max − min. Return the sum of ranges over all subarrays.",
             "Split the sum: Σ(max − min) = Σ max − Σ min. Each part is the contribution trick from Sum of Subarray Minimums."],
 "bullets": ["1 ≤ n ≤ 1000; −10⁹ ≤ nums[i] ≤ 10⁹.", "Follow-up: O(n)."],
 "example": "[1, 2, 3]      → 4\n[1, 3, 3]      → 4\n[4,-2,-3,4,1]  → 59",
 "example_note": "[1,2,3]: ranges 0,0,0,1,1,2.",
 "approaches": [
  {"title": "Every start, running max and min", "time": "O(n²)", "space": "O(1)",
   "intuition": "extend each start, tracking max and min, adding max − min each step.",
   "steps": ["For i: mx = mn = nums[i]; for j: update; total += mx − mn."],
   "note": "Fine at n = 1000; the follow-up asks for O(n).",
   "code": """func subArrayRanges(_ nums: [Int]) -> Int {
    var total = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            total += mx - mn
        }
    }
    return total
}"""},
  {"title": "Σ max via a stack, Σ min via negation", "time": "O(n)", "space": "O(n)",
   "intuition": "sumOfMax uses a decreasing stack: popping m by i gives (m − prevGreater) · (i − m) subarrays where nums[m] is the max. Since min(x) = −max(−x), Σ min = −sumOfMax(negated array).",
   "steps": ["sumOfMax: pop while a[top] ≤ a[i] (or i == n).", "total += a[m] · left · right.", "Answer = sumOfMax(nums) + sumOfMax(−nums)."],
   "note": "One helper does both halves.",
   "code": """func subArrayRanges(_ nums: [Int]) -> Int {
    func sumOfMax(_ a: [Int]) -> Int {  // Σ max over subarrays
        let n = a.count
        var stack: [Int] = [], total = 0  // decreasing values
        for i in 0...n {
            while let m = stack.last, i == n || a[m] <= a[i] {
                stack.removeLast()
                let left = m - (stack.last ?? -1), right = i - m
                total += a[m] * left * right
            }
            stack.append(i)
        }
        return total
    }
    // Σ min = −Σ max of the negated array
    return sumOfMax(nums) + sumOfMax(nums.map { -$0 })
}"""},
 ],
 "dry": {"intro": "<code>[1, 2, 3]</code> · approach 2",
  "headers": ["Part", "Contributions", "Sum"],
  "rows": [["Σ max","1·1·1 + 2·2·1 + 3·3·1","1 + 4 + 9 = 14"],["Σ min","1·1·3 + 2·1·2 + 3·1·1","3 + 4 + 3 = 10"],["Answer","14 − 10","4 ✓"]],
  "hit": 2, "mono": [1, 2]},
 "side": [["Running max / min", "O(n²)", "O(1)", "n ≤ 1000"],
          ["Two contribution sums", "O(n)", "O(n)", "Follow-up answer"]],
 "trigger": "Sum of (max − min) over subarrays → <b>Σ max − Σ min</b>, each by contribution.",
 "edges": "All equal (0) · negatives · large values (fits in Int).",
 "related": "#907 Sum of Subarray Minimums · #2281 Sum of Total Strength of Wizards",
 "recall": "Answer = sumOfMax(nums) + sumOfMax(−nums), with the contribution stack.",
}

LARGEST_RECT = {
 "id": "largest-rectangle-histogram", "lc": 84, "title": "Largest Rectangle in Histogram", "diff": "Hard",
 "tags": ["Monotonic stack", "Boundaries"], "tech": "When a bar is popped, its width is known",
 "problem": ["Bars of width 1 with the given heights. Return the area of the largest rectangle inside the histogram.",
             "For each bar, the widest rectangle of its full height stretches left and right until a shorter bar. An increasing stack finds both edges at the moment the bar is popped."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ heights ≤ 10⁴."],
 "example": "[2, 1, 5, 6, 2, 3] → 10\n[2, 4]             → 4",
 "example_note": "Bars 5 and 6 give height 5 × width 2.",
 "approaches": [
  {"title": "Every start, running minimum height", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each left edge, extend right; the height is the minimum so far.",
   "steps": ["m = min(m, h[j]); best = max(best, m · (j − i + 1))."],
   "note": "10¹⁰ steps at the limit.",
   "code": """func largestRectangleArea(_ heights: [Int]) -> Int {
    var best = 0
    for i in heights.indices {
        var m = heights[i]
        for j in i..<heights.count {
            m = min(m, heights[j])
            best = max(best, m * (j - i + 1))
        }
    }
    return best
}"""},
  {"title": "Previous and next smaller, two passes", "time": "O(n)", "space": "O(n)",
   "intuition": "left[i] = index of the previous shorter bar, right[i] = index of the next shorter bar. Bar i's rectangle is heights[i] · (right − left − 1).",
   "steps": ["Pass 1: stack gives left[i].", "Pass 2 (from the right): stack gives right[i].", "Max over i."],
   "note": "Clear, and the same arrays solve many related problems.",
   "code": """func largestRectangleArea(_ heights: [Int]) -> Int {
    let n = heights.count
    var left = [Int](repeating: -1, count: n)
    var right = [Int](repeating: n, count: n)
    var stack: [Int] = []
    for i in 0..<n {
        while let t = stack.last, heights[t] >= heights[i] {
            stack.removeLast()
        }
        left[i] = stack.last ?? -1; stack.append(i)
    }
    stack.removeAll()
    for i in stride(from: n - 1, through: 0, by: -1) {
        while let t = stack.last, heights[t] >= heights[i] {
            stack.removeLast()
        }
        right[i] = stack.last ?? n; stack.append(i)
    }
    return (0..<n).map {
        heights[$0] * (right[$0] - left[$0] - 1)
    }.max()!
}"""},
  {"title": "One pass with a 0 sentinel", "time": "O(n)", "space": "O(n)",
   "intuition": "keep an increasing stack. When a shorter bar arrives at i, the popped bar's right edge is i and its left edge is the new top. A 0-height bar at the end pops everything.",
   "steps": ["h = heights[i], or 0 at i == n.", "While heights[top] ≥ h: pop top; width = i − newTop − 1; best = max(best, heights[top] · width).", "Push i."],
   "note": "Both edges come from the stack, so one pass is enough.",
   "code": """func largestRectangleArea(_ heights: [Int]) -> Int {
    let n = heights.count
    var stack: [Int] = [], best = 0  // increasing heights
    for i in 0...n {
        let h = i < n ? heights[i] : 0  // sentinel flushes
        while let top = stack.last, heights[top] >= h {
            stack.removeLast()
            let left = stack.last ?? -1  // previous shorter bar
            best = max(best, heights[top] * (i - left - 1))
        }
        stack.append(i)
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[2, 1, 5, 6, 2, 3]</code> · approach 3",
  "headers": ["i, h", "Popped (height × width)", "best", "Stack"],
  "rows": [["1, 1","2 × 1","2","1"],["2, 5 / 3, 6","","2","1 2 3"],["4, 2","6 × 1, 5 × 2","10","1 4"],["5, 3","","10","1 4 5"],["6, 0","3 × 1, 2 × 4, 1 × 6","10 ✓",""]],
  "hit": 2, "mono": [1]},
 "side": [["All starts", "O(n²)", "O(1)", "Brute force"],
          ["Two passes", "O(n)", "O(n)", "Reusable arrays"],
          ["One pass + sentinel", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"Largest area / span where something is the minimum\" → <b>increasing stack</b>; a pop knows both edges.",
 "edges": "All equal · strictly increasing (flushed by the sentinel) · zeros.",
 "related": "#85 Maximal Rectangle · #907 Sum of Subarray Minimums · #1793 Maximum Score of a Good Subarray",
 "recall": "Sentinel 0; while heights[top] ≥ h: pop, area = heights[top] · (i − newTop − 1); push i.",
}

MAXIMAL_RECT = {
 "id": "maximal-rectangle", "lc": 85, "title": "Maximal Rectangle", "diff": "Hard",
 "tags": ["Histogram", "Monotonic stack", "Matrix"], "tech": "Each row is a histogram",
 "problem": ["A grid of \"0\" and \"1\". Return the area of the largest rectangle containing only 1s.",
             "For each row, heights[c] = how many 1s stand in an unbroken column ending at this row. Then each row is Largest Rectangle in Histogram."],
 "bullets": ["1 ≤ rows, cols ≤ 200."],
 "example": "[\"10100\",\n \"10111\",\n \"11111\",\n \"10010\"] → 6",
 "example_note": "Rows 1–2, columns 2–4.",
 "approaches": [
  {"title": "Row histograms, each solved by brute force", "time": "O(m · n²)", "space": "O(n)",
   "intuition": "build heights row by row, then try every left edge with a running minimum.",
   "steps": ["heights[c] = cell == 1 ? heights[c] + 1 : 0.", "Histogram brute force per row."],
   "note": "200 · 200² = 8 · 10⁶: fine here, but the stack is cleaner.",
   "code": """func maximalRectangle(_ matrix: [[Character]]) -> Int {
    var heights = [Int](repeating: 0, count: matrix[0].count)
    var best = 0
    for row in matrix {
        for (c, ch) in row.enumerated() {
            heights[c] = ch == "1" ? heights[c] + 1 : 0
        }
        for i in heights.indices {  // histogram brute force
            var m = heights[i]
            for j in i..<heights.count {
                m = min(m, heights[j])
                best = max(best, m * (j - i + 1))
            }
        }
    }
    return best
}"""},
  {"title": "Row histograms + the one-pass stack", "time": "O(m · n)", "space": "O(n)",
   "intuition": "same heights, but each row's histogram is solved in O(n) with the sentinel stack from #84.",
   "steps": ["Update heights.", "best = max(best, largestRectangleArea(heights))."],
   "note": "Reduces a 2-D problem to m 1-D ones.",
   "code": """func maximalRectangle(_ matrix: [[Character]]) -> Int {
    func largest(_ h: [Int]) -> Int {  // #84, one pass
        var stack: [Int] = [], best = 0
        for i in 0...h.count {
            let x = i < h.count ? h[i] : 0
            while let top = stack.last, h[top] >= x {
                stack.removeLast()
                let left = stack.last ?? -1
                best = max(best, h[top] * (i - left - 1))
            }
            stack.append(i)
        }
        return best
    }
    var heights = [Int](repeating: 0, count: matrix[0].count)
    var best = 0
    for row in matrix {
        for (c, ch) in row.enumerated() {
            heights[c] = ch == "1" ? heights[c] + 1 : 0
        }
        best = max(best, largest(heights))
    }
    return best
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Row", "heights", "Largest in row"],
  "rows": [["0","1 0 1 0 0","1"],["1","2 0 2 1 1","3"],["2","3 1 3 2 2","6 (2 × 3)"],["3","4 0 0 3 0","4 → 6 ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Histogram brute", "O(m · n²)", "O(n)", "Small grids"],
          ["Histogram stack", "O(m · n)", "O(n)", "Default answer"]],
 "trigger": "Largest all-1 rectangle in a grid → <b>heights per row</b> + Largest Rectangle in Histogram.",
 "edges": "All zeros · single row or column · all ones.",
 "related": "#84 Largest Rectangle in Histogram · #221 Maximal Square · #1504 Count Submatrices With All Ones",
 "recall": "heights[c] = cell ? heights[c] + 1 : 0 per row; answer = max over rows of the histogram stack.",
}

VISIBLE_PEOPLE = {
 "id": "visible-people-in-queue", "lc": 1944, "title": "Number of Visible People in a Queue", "diff": "Hard",
 "tags": ["Monotonic stack", "Scan from right"], "tech": "Count the pops, plus one taller",
 "problem": ["People stand in a line looking right; heights are distinct. Person i sees j &gt; i if everyone between them is shorter than both. Return how many people each person sees.",
             "From the right, person i sees every shorter person they pop off the stack (nobody between blocks them), plus the first taller person, who stops the view."],
 "bullets": ["1 ≤ n ≤ 10⁵; heights distinct."],
 "example": "[10, 6, 8, 5, 11, 9] → [3, 1, 2, 1, 1, 0]\n[5, 1, 2, 3, 10]     → [4, 1, 1, 1, 0]",
 "example_note": "10 sees 6, 8 and 11; 5 is hidden behind 8.",
 "approaches": [
  {"title": "Scan right with the tallest in between", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "j is visible if the tallest person between is shorter than both. Stop once someone taller than i appears.",
   "steps": ["between &lt; min(h[i], h[j]) → count.", "h[j] &gt; h[i] → break.", "between = max(between, h[j])."],
   "note": "Quadratic for a falling line.",
   "code": """func canSeePersonsCount(_ heights: [Int]) -> [Int] {
    let n = heights.count
    return (0..<n).map { i in
        var count = 0, between = 0  // tallest so far
        for j in (i + 1)..<max(n, i + 1) {
            if between < min(heights[i], heights[j]) { count += 1 }
            if heights[j] > heights[i] { break }  // blocks the rest
            between = max(between, heights[j])
        }
        return count
    }
}"""},
  {"title": "Decreasing stack from the right", "time": "O(n)", "space": "O(n)",
   "intuition": "scan right to left. Everyone shorter than i on the stack is visible to i and, from now on, hidden behind i: pop and count them. If someone is left, that taller person is visible too.",
   "steps": ["While top &lt; h[i]: pop, seen += 1.", "Stack not empty → seen += 1.", "Push h[i]."],
   "note": "Each height is pushed and popped once.",
   "code": """func canSeePersonsCount(_ heights: [Int]) -> [Int] {
    var answer = [Int](repeating: 0, count: heights.count)
    var stack: [Int] = []  // heights to the right, visible ones
    for i in heights.indices.reversed() {
        var seen = 0
        while let top = stack.last, top < heights[i] {
            stack.removeLast()  // seen now, hidden behind i later
            seen += 1
        }
        if !stack.isEmpty { seen += 1 }  // the first taller one
        answer[i] = seen
        stack.append(heights[i])
    }
    return answer
}"""},
 ],
 "dry": {"intro": "<code>[10, 6, 8, 5, 11, 9]</code> · approach 2 (right to left)",
  "headers": ["i, h", "Popped", "Taller left?", "answer[i]"],
  "rows": [["5, 9","","no","0"],["4, 11","9","no","1"],["3, 5","","11","1"],["2, 8","5","11","2"],["1, 6","","8","1"],["0, 10","6, 8","11","3 ✓"]],
  "hit": 5},
 "side": [["Scan right", "O(n²)", "O(1)", "Brute force"],
          ["Stack from right", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"How many can I see\" (blocked by taller ones) → <b>decreasing stack from the right</b>; count pops + 1.",
 "edges": "Last person (0) · strictly increasing · strictly decreasing.",
 "related": "#1762 Buildings With an Ocean View · #739 Daily Temperatures · #2282 Number of People That Can Be Seen in a Grid",
 "recall": "From the right: pop shorter ones (count them), +1 if anyone remains, push h[i].",
}

CREATE_MAX = {
 "id": "create-maximum-number", "lc": 321, "title": "Create Maximum Number", "diff": "Hard",
 "tags": ["Monotonic stack", "Greedy merge"], "tech": "Best i from one, k − i from the other, merge",
 "problem": ["Pick k digits in total from two digit arrays, keeping each array's relative order, to form the largest possible number. Return its digits.",
             "Split k into i digits from nums1 and k − i from nums2. Each part is \"largest subsequence of length t\" (a monotonic stack), then merge the two greedily. Try every split."],
 "bullets": ["m, n ≤ 500; k ≤ m + n."],
 "example": "nums1 = [3, 4, 6, 5]\nnums2 = [9, 1, 2, 5, 8, 3]\nk = 5 → [9, 8, 6, 5, 3]",
 "example_note": "2 digits from nums1 (6 5) and 3 from nums2 (9 8 3).",
 "approaches": [
  {"title": "Splits + window-max picking", "time": "O(k · (m + n) · k)", "space": "O(k)",
   "intuition": "to pick t digits, choose each digit as the largest one that still leaves enough digits after it. Merge by always taking from the lexicographically larger remainder.",
   "steps": ["For each position: max in nums[start … count − remaining].", "Merge: compare the remaining slices.", "Keep the best over all splits."],
   "note": "Picking rescans a window for every digit.",
   "code": """func maxNumber(_ nums1: [Int], _ nums2: [Int],
               _ k: Int) -> [Int] {
    func pick(_ nums: [Int], _ t: Int) -> [Int] {
        var out: [Int] = [], start = 0
        for remaining in stride(from: t, to: 0, by: -1) {
            var best = start  // leftmost max in the window
            for j in start...(nums.count - remaining)
            where nums[j] > nums[best] { best = j }
            out.append(nums[best]); start = best + 1
        }
        return out
    }
    func merge(_ a: [Int], _ b: [Int]) -> [Int] {
        var a = a[...], b = b[...], out: [Int] = []
        while !a.isEmpty || !b.isEmpty {
            if a.lexicographicallyPrecedes(b) {
                out.append(b.removeFirst())
            } else {
                out.append(a.removeFirst())
            }
        }
        return out
    }
    var best: [Int] = []
    for i in max(0, k - nums2.count)...min(k, nums1.count) {
        let c = merge(pick(nums1, i), pick(nums2, k - i))
        if best.lexicographicallyPrecedes(c) { best = c }
    }
    return best
}"""},
  {"title": "Splits + monotonic-stack picking", "time": "O(k · (m + n)²) worst", "space": "O(m + n)",
   "intuition": "the largest subsequence of length t is Remove K Digits in reverse: pop smaller digits while you may still drop (count − t of them).",
   "steps": ["pick: while drop &gt; 0 and top &lt; x: pop.", "Take the first t.", "Same merge and loop over splits."],
   "note": "Picking becomes O(n); the merge's slice comparisons dominate.",
   "code": """func maxNumber(_ nums1: [Int], _ nums2: [Int],
               _ k: Int) -> [Int] {
    func pick(_ nums: [Int], _ t: Int) -> [Int] {
        var stack: [Int] = [], drop = nums.count - t
        for x in nums {
            while drop > 0, let top = stack.last, top < x {
                stack.removeLast(); drop -= 1
            }
            stack.append(x)
        }
        return Array(stack.prefix(t))
    }
    func merge(_ a: [Int], _ b: [Int]) -> [Int] {
        var a = a[...], b = b[...], out: [Int] = []
        while !a.isEmpty || !b.isEmpty {
            // take from whichever remainder is larger
            if a.lexicographicallyPrecedes(b) {
                out.append(b.removeFirst())
            } else {
                out.append(a.removeFirst())
            }
        }
        return out
    }
    var best: [Int] = []
    for i in max(0, k - nums2.count)...min(k, nums1.count) {
        let c = merge(pick(nums1, i), pick(nums2, k - i))
        if best.lexicographicallyPrecedes(c) { best = c }
    }
    return best
}""",
   "why": "<b>Why compare whole remainders in merge:</b> with equal front digits, the side whose following digits are larger must go first. [6, 7] and [6, 0, 4] merge to [6, 7, 6, 0, 4], not [6, 6, 7, 0, 4]."},
 ],
 "dry": {"intro": "the example, split i = 2 · approach 2",
  "headers": ["Step", "Result"],
  "rows": [["pick(nums1, 2)","drop 2: 3 popped by 4, 4 popped by 6 → [6, 5]"],["pick(nums2, 3)","drop 3: 1, 2, 5 popped → [9, 8, 3]"],["merge","[9, 8, 6, 5, 3]"],["Other splits","none larger → [9, 8, 6, 5, 3] ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["Window max", "Slower picks", "O(k)", "Clear greedy"],
          ["Stack picks", "Faster picks", "O(m + n)", "Default answer"]],
 "trigger": "Largest number from two sequences keeping order → <b>try every split</b>, <b>stack-pick</b> each side, <b>merge by remainders</b>.",
 "edges": "k = m + n (take all) · equal digits at the merge · one array empty.",
 "related": "#402 Remove K Digits · #316 Remove Duplicate Letters · #1673 Find the Most Competitive Subsequence",
 "recall": "For each i: merge(pick(nums1, i), pick(nums2, k − i)); pick = stack dropping smaller digits; merge by comparing slices.",
}

MONO = [NGE_I, FINAL_PRICES, DAILY_TEMPS, NGE_II, STOCK_SPAN, OCEAN_VIEW, CAR_FLEET, REMOVE_K,
        REMOVE_DUP_LETTERS, PATTERN_132, MAX_RAMP, MAX_CHUNKS, UNSORTED_SUB, NEXT_GREATER_NODE,
        SUM_MINS, SUM_RANGES, LARGEST_RECT, MAXIMAL_RECT, VISIBLE_PEOPLE, CREATE_MAX]
