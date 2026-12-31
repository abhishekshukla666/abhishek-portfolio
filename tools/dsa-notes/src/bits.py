# Content for Topic 03 · Bit Manipulation (AlgoMaster AM-600).

TOPIC = {
    "num": "03",
    "name": "Bit Manipulation",
    "slug": "bits",
    "lead": "A handful of identities do most of the work: XOR cancels pairs, <code>x &amp; (x − 1)</code> clears the lowest set bit, and the lowest set bit splits a set into two groups. Learn the toolkit below first; every problem is a short combination of these moves.",
    "cheat_title": "Bit toolkit",
    "cheat": {
        "headers": ["Expression", "What it does", "Example (4 bits)"],
        "rows": [
            ["x &amp; 1", "Lowest bit: 1 if x is odd", "0110 &amp; 1 = 0"],
            ["(x &gt;&gt; i) &amp; 1", "Reads bit i", "(0110 &gt;&gt; 2) &amp; 1 = 1"],
            ["x | (1 &lt;&lt; i)", "Sets bit i", "0110 | 0001 = 0111"],
            ["x &amp; ~(1 &lt;&lt; i)", "Clears bit i", "0110 &amp; 1011 = 0010"],
            ["x &amp; (x − 1)", "Clears the lowest set bit", "0110 → 0100"],
            ["1 &lt;&lt; x.trailingZeroBitCount", "Keeps only the lowest set bit (same as x &amp; −x)", "0110 → 0010"],
            ["x ^ x = 0, x ^ 0 = x", "XOR cancels pairs; order doesn't matter", "5 ^ 3 ^ 5 = 3"],
            ["x.nonzeroBitCount", "Number of 1 bits (one CPU instruction)", "0110 → 2"],
            ["x &gt;&gt; 1, x &lt;&lt; 1", "Divide / multiply by 2", "0110 &gt;&gt; 1 = 0011"],
        ],
        "note": "<b>Swift rules that matter here:</b> Int is 64-bit two's complement. <code>+</code>, <code>-</code>, <code>*</code> <b>trap</b> on overflow (use <code>&amp;+</code>, <code>&amp;-</code>, <code>&amp;*</code> to wrap), and <code>-x</code> traps when x is <code>Int.min</code>. Shifts never trap: shifting too far gives 0 (or −1 for a negative <code>&gt;&gt;</code>). Unlike C, <code>&amp;</code> binds tighter than <code>==</code>, so <code>x &amp; 1 == 1</code> means <code>(x &amp; 1) == 1</code>.",
    },
}


PROBLEMS = [
# ───────────────────────── Single Number
{
 "id": "single-number", "lc": 136, "title": "Single Number", "diff": "Easy",
 "tags": ["XOR", "Pairs cancel"], "tech": "XOR everything",
 "problem": ["Every value appears <b>twice</b> except one. Find the one, in O(n) time and O(1) extra space.",
             "Like socks out of the dryer: pair them all up, and the one without a partner is left over."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; −3 × 10⁴ ≤ nums[i] ≤ 3 × 10⁴.", "Exactly one value appears once."],
 "example": "Input:  [2, 2, 1]\nOutput: 1\n\nInput:  [4, 1, 2, 1, 2]\nOutput: 4",
 "example_note": "1 ^ 1 and 2 ^ 2 cancel to 0, leaving 4.",
 "approaches": [
  {"title": "Count each value", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each value, count it with a second scan; the one with count 1 is the answer.",
   "steps": ["For each x, count matches.", "count == 1 → return x."],
   "note": "Quadratic.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    for x in nums {
        var count = 0
        for y in nums where y == x { count += 1 }
        if count == 1 { return x }
    }
    return -1  // unreachable for valid input
}"""},
  {"title": "Toggle in a Set", "time": "O(n)", "space": "O(n)",
   "intuition": "insert a value the first time you see it, remove it the second time. Only the single value stays.",
   "steps": ["<code>remove(x) == nil</code> → insert it.", "Return the one value left."],
   "note": "Linear, but up to n/2 values in the Set at once.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    var seen = Set<Int>()
    for x in nums {
        if seen.remove(x) == nil { seen.insert(x) }  // toggle
    }
    return seen.first!
}"""},
  {"title": "XOR everything", "time": "O(n)", "space": "O(1)",
   "intuition": "XOR is like the Set toggle, done bit by bit: <code>x ^ x = 0</code>, <code>x ^ 0 = x</code>, and order doesn't matter. Every pair cancels, leaving the single value.",
   "steps": ["<code>nums.reduce(0, ^)</code>."],
   "note": "One pass, one variable.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    nums.reduce(0, ^)  // pairs cancel: x ^ x = 0
}""",
   "why": "<b>Why does order not matter?</b> XOR is commutative and associative, so 4 ^ 1 ^ 2 ^ 1 ^ 2 = 4 ^ (1 ^ 1) ^ (2 ^ 2) = 4 ^ 0 ^ 0. Negative numbers work too: their bit patterns cancel just the same."},
 ],
 "dry": {"intro": "nums = <code>[4, 1, 2, 1, 2]</code> · approach 3, low 3 bits shown",
  "headers": ["x", "x in binary", "result after ^= x", "result"],
  "rows": [["4","100","100","4"],["1","001","101","5"],["2","010","111","7"],["1","001","110","6"],["2","010","100","4 ✓"]],
  "hit": 4, "note": "Each bit flips on and back off for a pair; only 4's bit stays on."},
 "side": [["Count each value", "O(n²)", "O(1)", "Opening answer only"],
          ["Set toggle", "O(n)", "O(n)", "Explains the idea"],
          ["XOR", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Everything appears twice except…\" → <b>XOR</b> cancels the pairs.",
 "edges": "One element → itself · negative values · the single value can be 0.",
 "related": "#137 Single Number II · #260 Single Number III · #268 Missing Number · #389 Find the Difference",
 "recall": "XOR all values; pairs cancel (x ^ x = 0), the single one remains. O(n), O(1).",
},
# ───────────────────────── Missing Number
{
 "id": "missing-number", "lc": 268, "title": "Missing Number", "diff": "Easy",
 "tags": ["XOR", "Gauss sum"], "tech": "XOR indices with values",
 "problem": ["<code>nums</code> holds n <b>distinct</b> values from <code>0…n</code>, so exactly one is missing. Return it.",
             "Like a roll call for seats 0 to n: everyone answers except one, and you match names against seat numbers to find who."],
 "bullets": ["1 ≤ n ≤ 10⁴; all values distinct.", "Follow-up: O(1) extra space, O(n) time."],
 "example": "Input:  [3, 0, 1]\nOutput: 2\n\nInput:  [9,6,4,2,3,5,7,0,1]\nOutput: 8",
 "example_note": "n = 3, so the range is 0…3; 2 is absent.",
 "approaches": [
  {"title": "Set lookup", "time": "O(n)", "space": "O(n)",
   "intuition": "put the values in a Set and check 0…n in order.",
   "steps": ["<code>seen = Set(nums)</code>.", "First v in 0…n not in seen."],
   "note": "Breaks the O(1) space follow-up.",
   "code": """func missingNumber(_ nums: [Int]) -> Int {
    let seen = Set(nums)
    for v in 0...nums.count where !seen.contains(v) {
        return v
    }
    return -1  // unreachable
}"""},
  {"title": "Expected sum minus actual sum", "time": "O(n)", "space": "O(1)",
   "intuition": "0 + 1 + … + n = n(n + 1)/2. Subtract what's actually there; the difference is the missing value.",
   "steps": ["<code>n * (n + 1) / 2</code>.", "Minus the sum of nums."],
   "note": "Fine here; see the overflow note below.",
   "code": """func missingNumber(_ nums: [Int]) -> Int {
    let n = nums.count
    return n * (n + 1) / 2 - nums.reduce(0, +)
}"""},
  {"title": "XOR indices with values", "time": "O(n)", "space": "O(1)",
   "intuition": "XOR every index 0…n with every value. Each present value cancels its matching index; the missing value has no partner and survives.",
   "steps": ["Start with <code>result = n</code> (the index with no slot).", "<code>result ^= i ^ nums[i]</code> for every i."],
   "note": "Can't overflow, whatever n is.",
   "code": """func missingNumber(_ nums: [Int]) -> Int {
    var result = nums.count  // the index without a slot
    for (i, x) in nums.enumerated() {
        result ^= i ^ x
    }
    return result
}""",
   "why": "<b>Overflow:</b> in Swift, <code>+</code> and <code>*</code> trap on overflow instead of wrapping. n(n + 1) is tiny here in 64-bit, but in a 32-bit setting it overflows past n ≈ 46,000. XOR never overflows, which is why it's the safer default."},
 ],
 "dry": {"intro": "nums = <code>[3, 0, 1]</code>, n = 3 · approach 3",
  "headers": ["i", "nums[i]", "result ^= i ^ nums[i]", "result"],
  "rows": [["start","—","result = n = 3","3"],["0","3","3 ^ 0 ^ 3","0"],["1","0","0 ^ 1 ^ 0","1"],["2","1","1 ^ 2 ^ 1","2 ✓"]],
  "hit": 3, "mono": [2], "note": "Indices 0, 1, 2, 3 and values 3, 0, 1 all pair up except 2."},
 "side": [["Set lookup", "O(n)", "O(n)", "Quick to explain"],
          ["Gauss sum", "O(n)", "O(1)", "Fine with 64-bit Int"],
          ["XOR", "O(n)", "O(1)", "Default: no overflow risk"]],
 "trigger": "\"One value from 0…n is missing\" → <b>XOR indices with values</b> (or the Gauss sum).",
 "edges": "Missing 0 · missing n (no index holds it, so start result at n) · n = 1.",
 "related": "#136 Single Number · #645 Set Mismatch · #41 First Missing Positive · #448 Find All Numbers Disappeared",
 "recall": "result = n; for each i, result ^= i ^ nums[i]. Pairs cancel; the missing value remains. O(n), O(1).",
},
# ───────────────────────── Set Mismatch
{
 "id": "set-mismatch", "lc": 645, "title": "Set Mismatch", "diff": "Easy",
 "tags": ["XOR split", "Math"], "tech": "XOR, then split by a bit",
 "problem": ["<code>nums</code> should hold 1…n, but one value was <b>duplicated</b>, replacing another, which is now <b>missing</b>. Return <code>[duplicate, missing]</code>.",
             "Like a numbered coat-check where one ticket was printed twice and another never printed."],
 "bullets": ["2 ≤ n ≤ 10⁴; 1 ≤ nums[i] ≤ n."],
 "example": "Input:  [1, 2, 2, 4]\nOutput: [2, 3]\n\nInput:  [1, 1]\nOutput: [1, 2]",
 "example_note": "2 appears twice; 3 never appears.",
 "approaches": [
  {"title": "Count each value", "time": "O(n)", "space": "O(n)",
   "intuition": "count every value in an array of size n + 1; count 2 is the duplicate, count 0 is the missing one.",
   "steps": ["<code>count[x] += 1</code>.", "Scan 1…n for counts 2 and 0."],
   "note": "Simple and linear; uses n extra slots.",
   "code": """func findErrorNums(_ nums: [Int]) -> [Int] {
    var count = [Int](repeating: 0, count: nums.count + 1)
    for x in nums { count[x] += 1 }
    var dup = 0, missing = 0
    for v in 1...nums.count {
        if count[v] == 2 { dup = v }
        if count[v] == 0 { missing = v }
    }
    return [dup, missing]
}"""},
  {"title": "Sum and sum of squares", "time": "O(n)", "space": "O(1)",
   "intuition": "Σnums − Σ(1…n) = dup − missing. The same with squares gives dup² − missing² = (dup − missing)(dup + missing). Two equations, two unknowns.",
   "steps": ["<code>diff</code> = dup − missing.", "<code>sqDiff / diff</code> = dup + missing.", "Solve for both."],
   "note": "Constant space, but needs care with overflow in other languages.",
   "code": """func findErrorNums(_ nums: [Int]) -> [Int] {
    let n = nums.count
    let sum = nums.reduce(0, +)
    let squares = nums.reduce(0) { $0 + $1 * $1 }
    let diff = sum - n * (n + 1) / 2                // dup - miss
    let sqDiff = squares - n * (n + 1) * (2 * n + 1) / 6
    let total = sqDiff / diff                       // dup + miss
    let dup = (diff + total) / 2
    return [dup, dup - diff]
}"""},
  {"title": "XOR, then split by a differing bit", "time": "O(n)", "space": "O(1)",
   "intuition": "XOR all values with 1…n: everything cancels except <code>dup ^ missing</code>. Pick a bit where they differ, split all numbers into two groups by that bit, and XOR each group: one group gives dup, the other missing.",
   "steps": ["<code>x = dup ^ missing</code>.", "<code>low = 1 &lt;&lt; x.trailingZeroBitCount</code>.", "XOR each group; the one found in nums is dup."],
   "note": "The same split trick as Single Number III.",
   "code": """func findErrorNums(_ nums: [Int]) -> [Int] {
    var x = 0
    for (i, v) in nums.enumerated() { x ^= v ^ (i + 1) }
    let low = 1 << x.trailingZeroBitCount  // dup, miss differ
    var a = 0, b = 0
    for (i, v) in nums.enumerated() {
        if v & low != 0 { a ^= v } else { b ^= v }
        let k = i + 1
        if k & low != 0 { a ^= k } else { b ^= k }
    }
    return nums.contains(a) ? [a, b] : [b, a]
}""",
   "why": "<b>Why does the split work?</b> Inside each group, every value other than dup and missing still appears an even number of times and cancels. The dup appears three times in total (twice in nums, once in 1…n), so it survives like a single value."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 2, 4]</code> · approach 3",
  "headers": ["Step", "Computation", "Value"],
  "rows": [["1","x = (1^2^2^4) ^ (1^2^3^4)","1 = 001 (= 2 ^ 3)"],["2","low = lowest set bit of x","001"],
           ["3","odd group: 1 (nums) and 1, 3 (range) → 1 ^ 1 ^ 3","a = 3"],["4","even group: 2, 2, 4 (nums) and 2, 4 (range)","b = 2"],
           ["5","3 isn't in nums → [b, a]","[2, 3] ✓"]],
  "hit": 4, "mono": [2], "note": "Bit 0 separates 2 (even) from 3 (odd)."},
 "side": [["Count array", "O(n)", "O(n)", "Clearest"],
          ["Sum + squares", "O(n)", "O(1)", "Neat maths"],
          ["XOR split", "O(n)", "O(1)", "Bit-manipulation answer"]],
 "trigger": "Two unknown values hidden among pairs → XOR gives <b>a ^ b</b>; any set bit of it <b>splits</b> them into separate groups.",
 "edges": "Duplicate next to the missing value ([1, 1] → [1, 2]) · the last pass decides which result is the duplicate · n = 2.",
 "related": "#260 Single Number III · #268 Missing Number · #287 Find the Duplicate Number · #442 Find All Duplicates",
 "recall": "x = XOR(nums) ^ XOR(1…n) = dup ^ miss. Split everything by x's lowest set bit; XOR each group. The one in nums is dup. O(n), O(1).",
},
# ───────────────────────── Power of Two
{
 "id": "power-of-two", "lc": 231, "title": "Power of Two", "diff": "Easy",
 "tags": ["x & (x − 1)", "One bit"], "tech": "Exactly one set bit",
 "problem": ["Return <code>true</code> if n is a <b>power of two</b> (1, 2, 4, 8, …).",
             "In binary a power of two is a single 1 followed by zeros, like a light board with exactly one bulb on."],
 "bullets": ["−2³¹ ≤ n ≤ 2³¹ − 1.", "Follow-up: no loops or recursion."],
 "example": "Input:  1   → true  (2⁰)\nInput:  16  → true  (2⁴)\nInput:  3   → false",
 "example_note": "0 and negatives are never powers of two.",
 "approaches": [
  {"title": "Divide by 2 while even", "time": "O(log n)", "space": "O(1)",
   "intuition": "keep halving while the number is even; a power of two ends at exactly 1.",
   "steps": ["n ≤ 0 → false.", "While even: halve.", "Ends at 1 → true."],
   "note": "Uses a loop, so it misses the follow-up.",
   "code": """func isPowerOfTwo(_ n: Int) -> Bool {
    guard n > 0 else { return false }
    var x = n
    while x % 2 == 0 { x /= 2 }
    return x == 1
}"""},
  {"title": "Count the set bits", "time": "O(1)", "space": "O(1)",
   "intuition": "a power of two has exactly one 1 bit.",
   "steps": ["<code>n &gt; 0 &amp;&amp; n.nonzeroBitCount == 1</code>."],
   "note": "<code>nonzeroBitCount</code> is a single CPU instruction.",
   "code": """func isPowerOfTwo(_ n: Int) -> Bool {
    n > 0 && n.nonzeroBitCount == 1
}"""},
  {"title": "n & (n − 1) == 0", "time": "O(1)", "space": "O(1)",
   "intuition": "<code>n − 1</code> flips the lowest 1 bit and every 0 below it. ANDing with n clears that lowest 1 bit; if nothing is left, there was only one.",
   "steps": ["<code>n &gt; 0</code>.", "<code>n &amp; (n - 1) == 0</code>."],
   "note": "The classic interview answer.",
   "code": """func isPowerOfTwo(_ n: Int) -> Bool {
    n > 0 && n & (n - 1) == 0  // only one set bit
}""",
   "why": "<b>Why <code>n &gt; 0</code>?</b> 0 &amp; −1 is 0, which would wrongly pass. Negative numbers fail the check anyway in two's complement, but the guard keeps intent clear. In Swift, <code>&amp;</code> binds tighter than <code>==</code>, so no extra parentheses are needed."},
 ],
 "dry": {"intro": "n &amp; (n − 1) for a few values (4 bits shown)",
  "headers": ["n", "n in binary", "n − 1", "n &amp; (n − 1)", "Power of two?"],
  "rows": [["8","1000","0111","0000","yes ✓"],["6","0110","0101","0100","no"],["1","0001","0000","0000","yes"]],
  "hit": 0, "note": "For 6, clearing the lowest 1 bit still leaves a 1 behind."},
 "side": [["Divide by 2", "O(log n)", "O(1)", "Without bit tricks"],
          ["nonzeroBitCount", "O(1)", "O(1)", "Most readable in Swift"],
          ["n &amp; (n − 1)", "O(1)", "O(1)", "Default interview answer"]],
 "trigger": "\"Exactly one bit set\" or \"power of two\" → <code>n &gt; 0 &amp;&amp; n &amp; (n − 1) == 0</code>.",
 "edges": "0 → false · negative numbers → false · 1 → true (2⁰) · the largest power, 2³⁰, in range.",
 "related": "#191 Number of 1 Bits · #342 Power of Four · #326 Power of Three",
 "recall": "n > 0 && n & (n − 1) == 0: clearing the lowest set bit leaves nothing. O(1).",
},
# ───────────────────────── Number of 1 Bits
{
 "id": "number-of-1-bits", "lc": 191, "title": "Number of 1 Bits", "diff": "Easy",
 "tags": ["Popcount", "Kernighan"], "tech": "Clear the lowest set bit",
 "problem": ["Return how many bits are <b>1</b> in the binary form of n (its Hamming weight).",
             "Like counting lit windows on a building: you can check every window, or jump straight from one lit window to the next."],
 "bullets": ["1 ≤ n ≤ 2³¹ − 1.", "Follow-up: if it's called many times, how would you optimise it?"],
 "example": "Input:  11          (1011)\nOutput: 3\n\nInput:  2147483645  (1111…1101)\nOutput: 30",
 "example_note": "11 = 8 + 2 + 1.",
 "approaches": [
  {"title": "Check all 32 bits", "time": "O(32)", "space": "O(1)",
   "intuition": "shift each bit down to position 0 and test it.",
   "steps": ["For i in 0..&lt;32: <code>(n &gt;&gt; i) &amp; 1 == 1</code> → count."],
   "note": "Always 32 steps, even for n = 1.",
   "code": """func hammingWeight(_ n: Int) -> Int {
    var count = 0
    for i in 0..<32 where (n >> i) & 1 == 1 {
        count += 1
    }
    return count
}"""},
  {"title": "Brian Kernighan's trick", "time": "O(set bits)", "space": "O(1)",
   "intuition": "<code>x &amp;= x - 1</code> clears the lowest 1 bit. Count how many times you can do that before x is 0.",
   "steps": ["While x ≠ 0: <code>x &amp;= x - 1</code>, count += 1."],
   "note": "Loops once per 1 bit, not once per bit position.",
   "code": """func hammingWeight(_ n: Int) -> Int {
    var x = n, count = 0
    while x != 0 {
        x &= x - 1  // clear the lowest set bit
        count += 1
    }
    return count
}"""},
  {"title": "nonzeroBitCount", "time": "O(1)", "space": "O(1)",
   "intuition": "Swift exposes the CPU's population-count instruction directly.",
   "steps": ["<code>n.nonzeroBitCount</code>."],
   "note": "What you'd write in production.",
   "code": """func hammingWeight(_ n: Int) -> Int {
    n.nonzeroBitCount  // compiles to a single POPCNT
}""",
   "why": "<b>The follow-up:</b> for many calls, the built-in is already one instruction. Without it, precompute the counts of all 256 bytes once and add up the 4 byte lookups, or use the divide-and-conquer \"SWAR\" masks (0x55…, 0x33…, 0x0F…) that add neighbouring bit counts in parallel."},
 ],
 "dry": {"intro": "n = <code>11</code> = 1011 · approach 2",
  "headers": ["x", "x − 1", "x &amp; (x − 1)", "count"],
  "rows": [["1011","1010","1010","1"],["1010","1001","1000","2"],["1000","0111","0000","3 → stop ✓"]],
  "hit": 2, "note": "Three loops for three 1 bits; the zero bit in between costs nothing."},
 "side": [["Check 32 bits", "O(32)", "O(1)", "Explains bits"],
          ["Kernighan", "O(set bits)", "O(1)", "Interview favourite"],
          ["nonzeroBitCount", "O(1)", "O(1)", "Production"]],
 "trigger": "\"Count the 1 bits\" → <code>x &amp;= x − 1</code> in a loop, or the built-in popcount.",
 "edges": "n with all 31 low bits set · powers of two (one loop) · in other languages the input may be unsigned 32-bit.",
 "related": "#338 Counting Bits · #461 Hamming Distance · #231 Power of Two · #190 Reverse Bits",
 "recall": "Kernighan: while x ≠ 0 { x &= x − 1; count += 1 }. One loop per set bit. Swift: n.nonzeroBitCount.",
},
# ───────────────────────── Counting Bits
{
 "id": "counting-bits", "lc": 338, "title": "Counting Bits", "diff": "Easy",
 "tags": ["DP on bits", "Reuse answers"], "tech": "ans[i] = ans[i >> 1] + (i & 1)",
 "problem": ["For every i from 0 to n, return how many 1 bits i has.",
             "Like filling in a times table: every row can be built from a smaller row you've already filled in."],
 "bullets": ["0 ≤ n ≤ 10⁵.", "Follow-up: O(n) without a built-in popcount."],
 "example": "Input:  n = 5\nOutput: [0, 1, 1, 2, 1, 2]",
 "example_note": "0 = 000, 1 = 001, 2 = 010, 3 = 011, 4 = 100, 5 = 101.",
 "approaches": [
  {"title": "Popcount each number", "time": "O(n log n)", "space": "O(1) extra",
   "intuition": "count the bits of every i separately with Kernighan's loop.",
   "steps": ["For each i: clear bits until 0, counting."],
   "note": "Recomputes work shared between numbers.",
   "code": """func countBits(_ n: Int) -> [Int] {
    (0...n).map { i in
        var x = i, c = 0
        while x != 0 { x &= x - 1; c += 1 }
        return c
    }
}"""},
  {"title": "Drop the last bit: i >> 1", "time": "O(n)", "space": "O(1) extra",
   "intuition": "i and i &gt;&gt; 1 share every bit except the last one. So <code>ans[i] = ans[i &gt;&gt; 1] + (i &amp; 1)</code>, and i &gt;&gt; 1 is already computed.",
   "steps": ["<code>ans[0] = 0</code>.", "<code>ans[i] = ans[i &gt;&gt; 1] + (i &amp; 1)</code>."],
   "note": "Each answer is one lookup and one add.",
   "code": """func countBits(_ n: Int) -> [Int] {
    var ans = [Int](repeating: 0, count: n + 1)
    for i in stride(from: 1, through: n, by: 1) {
        ans[i] = ans[i >> 1] + (i & 1)  // drop the last bit
    }
    return ans
}"""},
  {"title": "Drop the lowest set bit: i & (i − 1)", "time": "O(n)", "space": "O(1) extra",
   "intuition": "<code>i &amp; (i − 1)</code> is i with its lowest 1 bit cleared: a smaller number with exactly one fewer 1 bit.",
   "steps": ["<code>ans[i] = ans[i &amp; (i - 1)] + 1</code>."],
   "note": "Same O(n); a different recurrence worth knowing.",
   "code": """func countBits(_ n: Int) -> [Int] {
    var ans = [Int](repeating: 0, count: n + 1)
    for i in stride(from: 1, through: n, by: 1) {
        ans[i] = ans[i & (i - 1)] + 1  // one fewer set bit
    }
    return ans
}""",
   "why": "<b>Swift trap:</b> <code>for i in 1...n</code> crashes when n = 0, because 1...0 is an invalid range. <code>stride(from: 1, through: n, by: 1)</code> is simply empty instead."},
 ],
 "dry": {"intro": "n = 5 · approach 2",
  "headers": ["i", "Binary", "i &gt;&gt; 1", "i &amp; 1", "ans[i]"],
  "rows": [["0","000","—","—","0"],["1","001","0","1","0 + 1 = 1"],["2","010","1","0","1 + 0 = 1"],["3","011","1","1","1 + 1 = 2"],["4","100","2","0","1 + 0 = 1"],["5","101","2","1","1 + 1 = 2 ✓"]],
  "hit": 5, "mono": [1, 2, 3, 4], "note": "Each row only looks back at a row about half its size."},
 "side": [["Popcount each", "O(n log n)", "O(1)", "Opening answer"],
          ["ans[i >> 1] + (i & 1)", "O(n)", "O(1) extra", "Default answer"],
          ["ans[i & (i − 1)] + 1", "O(n)", "O(1) extra", "Alternative recurrence"]],
 "trigger": "Answers for every number 0…n → <b>DP</b> where i's answer comes from a smaller number (<code>i &gt;&gt; 1</code> or <code>i &amp; (i − 1)</code>).",
 "edges": "n = 0 → [0] (avoid <code>1...0</code>) · powers of two have 1 bit · the output array itself doesn't count as extra space.",
 "related": "#191 Number of 1 Bits · #461 Hamming Distance · #1356 Sort Integers by The Number of 1 Bits",
 "recall": "ans[0] = 0; ans[i] = ans[i >> 1] + (i & 1). O(n). Loop with stride so n = 0 is safe.",
},
# ───────────────────────── Hamming Distance
{
 "id": "hamming-distance", "lc": 461, "title": "Hamming Distance", "diff": "Easy",
 "tags": ["XOR", "Popcount"], "tech": "Popcount of x ^ y",
 "problem": ["Count the bit positions where x and y <b>differ</b>.",
             "Like comparing two rows of light switches and counting the switches set differently."],
 "bullets": ["0 ≤ x, y ≤ 2³¹ − 1."],
 "example": "Input:  x = 1, y = 4\nOutput: 2\n\n1 = 0001\n4 = 0100",
 "example_note": "Bits 0 and 2 differ.",
 "approaches": [
  {"title": "Compare bit by bit", "time": "O(32)", "space": "O(1)",
   "intuition": "read bit i of both numbers and count the positions that differ.",
   "steps": ["For i in 0..&lt;32: bits differ → count."],
   "note": "Always 32 steps.",
   "code": """func hammingDistance(_ x: Int, _ y: Int) -> Int {
    var count = 0
    for i in 0..<32 where (x >> i) & 1 != (y >> i) & 1 {
        count += 1
    }
    return count
}"""},
  {"title": "XOR, then Kernighan", "time": "O(differing bits)", "space": "O(1)",
   "intuition": "<code>x ^ y</code> has a 1 exactly where the bits differ. Count its 1 bits by clearing them one at a time.",
   "steps": ["<code>d = x ^ y</code>.", "While d ≠ 0: <code>d &amp;= d - 1</code>, count += 1."],
   "note": "Combines two toolkit moves.",
   "code": """func hammingDistance(_ x: Int, _ y: Int) -> Int {
    var d = x ^ y, count = 0
    while d != 0 {
        d &= d - 1
        count += 1
    }
    return count
}"""},
  {"title": "XOR + nonzeroBitCount", "time": "O(1)", "space": "O(1)",
   "intuition": "the same idea with the built-in popcount.",
   "steps": ["<code>(x ^ y).nonzeroBitCount</code>."],
   "note": "One line.",
   "code": """func hammingDistance(_ x: Int, _ y: Int) -> Int {
    (x ^ y).nonzeroBitCount
}""",
   "why": "<b>Generalising:</b> #477 Total Hamming Distance asks for the sum over all pairs. Don't XOR every pair: for each bit position, count k numbers with a 1 there; that bit contributes k · (n − k)."},
 ],
 "dry": {"intro": "x = 1, y = 4 (4 bits shown)",
  "headers": ["Value", "Binary"],
  "rows": [["x = 1","0001"],["y = 4","0100"],["x ^ y","0101"],["popcount","2 ✓"]],
  "hit": 3, "note": "Each 1 in x ^ y marks one differing position."},
 "side": [["Bit by bit", "O(32)", "O(1)", "Explains the idea"],
          ["XOR + Kernighan", "O(k)", "O(1)", "Without built-ins"],
          ["XOR + nonzeroBitCount", "O(1)", "O(1)", "Default answer"]],
 "trigger": "\"Where do two bit patterns differ\" → <b>XOR</b> them, then count the 1 bits.",
 "edges": "x == y → 0 · one of them 0 → popcount of the other · large values near 2³¹.",
 "related": "#191 Number of 1 Bits · #477 Total Hamming Distance · #338 Counting Bits",
 "recall": "(x ^ y).nonzeroBitCount: XOR marks differing bits, popcount counts them. O(1).",
},
# ───────────────────────── Reverse Bits
{
 "id": "reverse-bits", "lc": 190, "title": "Reverse Bits", "diff": "Easy",
 "tags": ["32-bit", "Masks"], "tech": "Shift out, shift in",
 "problem": ["Reverse the order of the <b>32 bits</b> of n: bit 0 becomes bit 31, bit 1 becomes bit 30, and so on.",
             "Like reading a 32-character barcode from the other end."],
 "bullets": ["n is a 32-bit unsigned value.", "Follow-up: if it's called many times, how would you optimise it?"],
 "example": "Input:  43261596\n  00000010100101000001111010011100\nOutput: 964176192\n  00111001011110000010100101000000",
 "example_note": "Leading zeros matter: they become trailing zeros.",
 "approaches": [
  {"title": "Pad a binary string and reverse it", "time": "O(32)", "space": "O(32)",
   "intuition": "write n in binary, pad it to 32 characters, reverse the string, parse it back.",
   "steps": ["<code>String(n, radix: 2)</code>, pad with zeros.", "Reverse and parse."],
   "note": "Correct, but string work for a bit problem.",
   "code": """func reverseBits(_ n: Int) -> Int {
    let bits = String(n, radix: 2)
    let pad = String(repeating: "0", count: 32 - bits.count)
    return Int(String((pad + bits).reversed()), radix: 2)!
}"""},
  {"title": "Shift out, shift in", "time": "O(32)", "space": "O(1)",
   "intuition": "32 times: take the lowest bit of x and push it onto the right of the result. The first bit taken ends up highest.",
   "steps": ["<code>result = (result &lt;&lt; 1) | (x &amp; 1)</code>.", "<code>x &gt;&gt;= 1</code>; repeat 32 times."],
   "note": "The standard answer.",
   "code": """func reverseBits(_ n: Int) -> Int {
    var x = n, result = 0
    for _ in 0..<32 {
        result = (result << 1) | (x & 1)  // take lowest bit
        x >>= 1
    }
    return result
}"""},
  {"title": "Swap halves with masks", "time": "O(1)", "space": "O(1)",
   "intuition": "swap the two 16-bit halves, then the bytes inside each half, then the nibbles, the bit pairs, and finally neighbouring bits. Five steps reverse all 32 bits.",
   "steps": ["Swap 16, 8, 4, 2, 1-bit blocks.", "Each step: <code>(x &amp; mask) &gt;&gt; k | (x &amp; ~mask) &lt;&lt; k</code>."],
   "note": "No loop: five fixed operations.",
   "code": """func reverseBits(_ n: Int) -> Int {
    var x = UInt32(truncatingIfNeeded: n)
    x = (x >> 16) | (x << 16)
    x = ((x & 0xFF00FF00) >> 8) | ((x & 0x00FF00FF) << 8)
    x = ((x & 0xF0F0F0F0) >> 4) | ((x & 0x0F0F0F0F) << 4)
    x = ((x & 0xCCCCCCCC) >> 2) | ((x & 0x33333333) << 2)
    x = ((x & 0xAAAAAAAA) >> 1) | ((x & 0x55555555) << 1)
    return Int(x)
}""",
   "why": "<b>Why UInt32?</b> The masks and shifts must act on exactly 32 bits; in 64-bit Int, <code>x &lt;&lt; 16</code> would keep bits that should fall off. <b>Follow-up:</b> cache the reverse of all 256 bytes and combine 4 lookups."},
 ],
 "dry": {"title": "6 · Dry run (the swap idea on 8 bits)", "intro": "x = <code>10110001</code> · the 32-bit version adds one more swap level",
  "headers": ["Step", "Bits"],
  "rows": [["start","1011 0001"],["swap 4-bit halves","0001 1011"],["swap 2-bit pairs","01 00 11 10"],["swap neighbouring bits","1000 1101 ✓"]],
  "hit": 3, "note": "10110001 read backwards is 10001101."},
 "side": [["Binary string", "O(32)", "O(32)", "Quick check"],
          ["Shift out, shift in", "O(32)", "O(1)", "Default answer"],
          ["Mask swaps", "O(1)", "O(1)", "Called very often"]],
 "trigger": "Reverse or reorder bits → shift one out of x and into the result; for speed, <b>swap blocks with masks</b>.",
 "edges": "Leading zeros must become trailing zeros (always loop 32 times) · n = 0 → 0 · all 32 bits set.",
 "related": "#191 Number of 1 Bits · #7 Reverse Integer · #1009 Complement of Base 10 Integer",
 "recall": "32 times: result = (result << 1) | (x & 1); x >>= 1. Or five mask swaps on UInt32.",
},
# ───────────────────────── Bitwise AND of Numbers Range
{
 "id": "range-bitwise-and", "lc": 201, "title": "Bitwise AND of Numbers Range", "diff": "Medium",
 "tags": ["Common prefix", "Kernighan"], "tech": "Common binary prefix",
 "problem": ["Return the bitwise AND of <b>every</b> integer in <code>[left, right]</code>.",
             "Like an odometer: every digit to the right of the ones that never change rolls through 0 somewhere in the range, so only the unchanging prefix survives the AND."],
 "bullets": ["0 ≤ left ≤ right ≤ 2³¹ − 1."],
 "example": "Input:  left = 5, right = 7\nOutput: 4\n\n5 = 101, 6 = 110, 7 = 111\nAND  = 100",
 "example_note": "Only the leading 1 is shared by all three.",
 "approaches": [
  {"title": "AND every number", "time": "O(right − left)", "space": "O(1)",
   "intuition": "AND them all in a loop.",
   "steps": ["<code>result &amp;= v</code> for v in left…right."],
   "note": "Up to 2³¹ numbers: far too slow.",
   "code": """func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var result = left
    for v in left...right { result &= v }
    return result
}"""},
  {"title": "Shift to the common prefix", "time": "O(log n)", "space": "O(1)",
   "intuition": "shift both ends right until they're equal; that's their common binary prefix. Shift it back left, filling with zeros.",
   "steps": ["While l ≠ r: shift both right, count shifts.", "Return <code>l &lt;&lt; shifts</code>."],
   "note": "At most 31 shifts.",
   "code": """func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var l = left, r = right, shifts = 0
    while l != r {  // strip bits until only the prefix is left
        l >>= 1
        r >>= 1
        shifts += 1
    }
    return l << shifts
}"""},
  {"title": "Clear right's low bits", "time": "O(log n)", "space": "O(1)",
   "intuition": "keep clearing the lowest set bit of <code>right</code> while it's still above <code>left</code>. What remains is the common prefix.",
   "steps": ["While right &gt; left: <code>right &amp;= right - 1</code>.", "Return right."],
   "note": "Loops once per set bit removed.",
   "code": """func rangeBitwiseAnd(_ left: Int, _ right: Int) -> Int {
    var r = right
    while r > left {
        r &= r - 1  // drop right's lowest set bit
    }
    return r
}""",
   "why": "<b>Why only the prefix survives:</b> below the first bit where left and right differ, the range passes through a number with a 0 in every one of those positions (…0111 then …1000). One 0 anywhere makes that bit 0 in the AND."},
 ],
 "dry": {"intro": "left = 5, right = 7 · approach 2",
  "headers": ["l", "r", "Equal?", "shifts"],
  "rows": [["101","111","no","0"],["010","011","no","1"],["001","001","yes → 1 &lt;&lt; 2 = 100 = 4 ✓","2"]],
  "hit": 2, "mono": [0, 1, 3], "note": "Approach 3 gets there too: 111 → 110 → 100, which is no longer above 101."},
 "side": [["AND every number", "O(right − left)", "O(1)", "Never for large ranges"],
          ["Shift to prefix", "O(log n)", "O(1)", "Default answer"],
          ["Clear right's bits", "O(log n)", "O(1)", "Shorter"]],
 "trigger": "AND (or OR) over a whole <b>range</b> → only the <b>common binary prefix</b> of the ends matters.",
 "edges": "left == right → left · left = 0 → 0 · ranges crossing a power of two → 0 below that bit.",
 "related": "#191 Number of 1 Bits · #2419 Longest Subarray With Maximum Bitwise AND · #1521 Find a Value of a Mysterious Function",
 "recall": "Shift left and right down until equal, then shift back up. Or: while right > left, right &= right − 1. O(log n).",
},
# ───────────────────────── Single Number II
{
 "id": "single-number-ii", "lc": 137, "title": "Single Number II", "diff": "Medium",
 "tags": ["Bit counts mod 3", "State machine"], "tech": "Count each bit mod 3",
 "problem": ["Every value appears <b>three times</b> except one, which appears once. Find it in O(n) time and O(1) space.",
             "Like a game where every three matching cards are cleared from the table: the odd card out is all that's left."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; values fit in 32-bit signed ints.", "Negative values are allowed."],
 "example": "Input:  [2, 2, 3, 2]\nOutput: 3\n\nInput:  [0, 1, 0, 1, 0, 1, 99]\nOutput: 99",
 "example_note": "XOR alone fails here: three copies don't cancel.",
 "approaches": [
  {"title": "Frequency map", "time": "O(n)", "space": "O(n)",
   "intuition": "count every value; return the one with count 1.",
   "steps": ["<code>freq[x, default: 0] += 1</code>.", "Find the count of 1."],
   "note": "Misses the O(1) space requirement.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.first { $0.value == 1 }!.key
}"""},
  {"title": "Count each bit mod 3", "time": "O(64·n)", "space": "O(1)",
   "intuition": "at each bit position, the tripled values add a multiple of 3 to the count of 1s. The remainder mod 3 is the single value's bit.",
   "steps": ["For each bit: count 1s across nums.", "<code>count % 3 != 0</code> → set that bit."],
   "note": "Easy to reason about; 64 passes in Swift's Int.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    var result = 0
    for bit in 0..<64 {
        var count = 0
        for x in nums { count += (x >> bit) & 1 }
        if count % 3 != 0 { result |= 1 << bit }
    }
    return result
}"""},
  {"title": "ones / twos state machine", "time": "O(n)", "space": "O(1)",
   "intuition": "track, for every bit at once, whether its count mod 3 is 1 (<code>ones</code>) or 2 (<code>twos</code>). Each new value moves bits 0 → 1 → 2 → 0.",
   "steps": ["<code>ones = (ones ^ x) &amp; ~twos</code>.", "<code>twos = (twos ^ x) &amp; ~ones</code>.", "Return <code>ones</code>."],
   "note": "One pass, two variables.",
   "code": """func singleNumber(_ nums: [Int]) -> Int {
    var ones = 0, twos = 0
    for x in nums {
        ones = (ones ^ x) & ~twos  // seen once (mod 3)
        twos = (twos ^ x) & ~ones  // seen twice (mod 3)
    }
    return ones
}""",
   "why": "<b>Negative numbers in Swift:</b> Int is 64-bit and <code>&gt;&gt;</code> on a negative value fills with 1s, so a negative single value has bits 32…63 set and counted like any other. Version 2 loops 64 bits, and <code>1 &lt;&lt; 63</code> is <code>Int.min</code> without trapping, so the sign comes back correctly."},
 ],
 "dry": {"intro": "nums = <code>[2, 2, 3, 2]</code> · approach 3, low 2 bits shown",
  "headers": ["x", "x in binary", "ones", "twos"],
  "rows": [["2","10","10","00"],["2","10","00","10"],["3","11","01","00"],["2","10","11","00 → ones = 3 ✓"]],
  "hit": 3, "mono": [1, 2, 3], "note": "Bit 1 is seen three times (2, 2, 2 plus 3's bit 1 makes four → one left); bit 0 once."},
 "side": [["Frequency map", "O(n)", "O(n)", "Opening answer"],
          ["Bit counts mod 3", "O(64·n)", "O(1)", "Easy to explain"],
          ["ones / twos", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Every value appears k times except one\" → count each <b>bit mod k</b> (or a small state machine per bit).",
 "edges": "Negative single value · single value 0 · works for any k by counting bits mod k.",
 "related": "#136 Single Number · #260 Single Number III · #1442 Count Triplets That Can Form Two Arrays of Equal XOR",
 "recall": "ones = (ones ^ x) & ~twos; twos = (twos ^ x) & ~ones; return ones. Or count each bit mod 3. O(n), O(1).",
},
# ───────────────────────── Single Number III
{
 "id": "single-number-iii", "lc": 260, "title": "Single Number III", "diff": "Medium",
 "tags": ["XOR split", "Lowest set bit"], "tech": "XOR, split by a bit",
 "problem": ["Every value appears <b>twice</b> except <b>two</b> values that appear once. Return those two, in any order, with O(n) time and O(1) space.",
             "Like two odd socks in the laundry: one property where they differ (say, colour) lets you split the pile so each odd sock sits in its own half."],
 "bullets": ["2 ≤ n ≤ 3 × 10⁴; values fit in 32-bit signed ints."],
 "example": "Input:  [1, 2, 1, 3, 2, 5]\nOutput: [3, 5]\n\nInput:  [-1, 0]\nOutput: [-1, 0]",
 "example_note": "3 = 011 and 5 = 101 differ at bit 1.",
 "approaches": [
  {"title": "Toggle in a Set", "time": "O(n)", "space": "O(n)",
   "intuition": "insert on first sight, remove on second; two values remain.",
   "steps": ["Toggle each value.", "Return what's left."],
   "note": "Breaks the space requirement.",
   "code": """func singleNumber(_ nums: [Int]) -> [Int] {
    var seen = Set<Int>()
    for x in nums {
        if seen.remove(x) == nil { seen.insert(x) }
    }
    return Array(seen)
}"""},
  {"title": "Sort, then scan pairs", "time": "O(n log n)", "space": "O(n)",
   "intuition": "after sorting, pairs sit next to each other; anything without an equal neighbour is a single.",
   "steps": ["Sort.", "Equal neighbour → skip 2; else collect and skip 1."],
   "note": "Sorting costs more than the answer needs.",
   "code": """func singleNumber(_ nums: [Int]) -> [Int] {
    let a = nums.sorted()
    var result: [Int] = []
    var i = 0
    while i < a.count {
        if i + 1 < a.count && a[i] == a[i + 1] {
            i += 2  // a pair
        } else {
            result.append(a[i])
            i += 1
        }
    }
    return result
}"""},
  {"title": "XOR, then split by the lowest differing bit", "time": "O(n)", "space": "O(1)",
   "intuition": "XOR of everything is <code>a ^ b</code>, which isn't 0 because a ≠ b. Any 1 bit in it is a bit where a and b differ. Split all values by that bit: a and b land in different groups, and every pair lands together and cancels.",
   "steps": ["<code>diff = a ^ b</code>.", "<code>low = 1 &lt;&lt; diff.trailingZeroBitCount</code>.", "XOR each group separately."],
   "note": "Two passes, two variables.",
   "code": """func singleNumber(_ nums: [Int]) -> [Int] {
    let diff = nums.reduce(0, ^)  // a ^ b, not 0
    let low = 1 << diff.trailingZeroBitCount  // a, b differ
    var a = 0, b = 0
    for x in nums {
        if x & low != 0 { a ^= x } else { b ^= x }
    }
    return [a, b]
}""",
   "why": "<b>Swift trap:</b> the usual <code>diff &amp; -diff</code> traps if diff is <code>Int.min</code>, because negating it overflows. <code>1 &lt;&lt; diff.trailingZeroBitCount</code> picks the same bit and can't trap."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 1, 3, 2, 5]</code> · approach 3",
  "headers": ["Step", "Computation", "Value"],
  "rows": [["1","diff = XOR of all = 3 ^ 5","0110"],["2","low = lowest set bit of diff","0010"],
           ["3","bit 1 set: 2, 3, 2 → 2 ^ 3 ^ 2","a = 3"],["4","bit 1 clear: 1, 1, 5 → 1 ^ 1 ^ 5","b = 5 → [3, 5] ✓"]],
  "hit": 3, "mono": [2], "note": "Both 2s go to the same group and cancel, as do both 1s."},
 "side": [["Set toggle", "O(n)", "O(n)", "Opening answer"],
          ["Sort + scan", "O(n log n)", "O(n)", "No hashing"],
          ["XOR split", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Two unknowns hidden among pairs → XOR gives <b>a ^ b</b>; its lowest set bit <b>splits</b> the input so each group has one unknown.",
 "edges": "Negative values · one of the answers is 0 · use <code>trailingZeroBitCount</code>, not <code>x &amp; -x</code>, in Swift.",
 "related": "#136 Single Number · #137 Single Number II · #645 Set Mismatch",
 "recall": "diff = XOR all; low = 1 << diff.trailingZeroBitCount; XOR values with that bit into a, others into b. O(n), O(1).",
},
# ───────────────────────── Sum of Two Integers
{
 "id": "sum-of-two-integers", "lc": 371, "title": "Sum of Two Integers", "diff": "Medium",
 "tags": ["Adder", "XOR + carry"], "tech": "XOR sums, AND carries",
 "problem": ["Return <code>a + b</code> <b>without using + or −</b>.",
             "Like adding on paper: write the digit sums without carrying, then add the carries shifted one column left, and repeat until there's nothing left to carry."],
 "bullets": ["−1000 ≤ a, b ≤ 1000."],
 "example": "Input:  a = 1, b = 2  → 3\nInput:  a = 2, b = 3  → 5\nInput:  a = -1, b = 1 → 0",
 "example_note": "Negative numbers must work too.",
 "approaches": [
  {"tier": "Simulation", "title": "Ripple-carry adder, bit by bit", "time": "O(64)", "space": "O(1)",
   "intuition": "do what a hardware adder does: at each bit, sum bit = x ^ y ^ carry, and carry out = at least two of the three are 1.",
   "steps": ["For each of 64 bits: read x, y.", "<code>s = x ^ y ^ carry</code>.", "New carry = majority of x, y, carry."],
   "note": "Makes the logic explicit; always 64 steps.",
   "code": """func getSum(_ a: Int, _ b: Int) -> Int {
    var result = 0, carry = 0
    for i in 0..<64 {
        let x = (a >> i) & 1, y = (b >> i) & 1
        let s = x ^ y ^ carry                        // sum bit
        carry = (x & y) | (x & carry) | (y & carry)  // carry out
        result |= s << i
    }
    return result
}"""},
  {"tier": "Optimal", "title": "XOR + carry loop", "time": "O(64)", "space": "O(1)",
   "intuition": "<code>a ^ b</code> adds every column without carrying. <code>(a &amp; b) &lt;&lt; 1</code> is the carries, moved one column left. Add those two the same way until the carry is 0.",
   "steps": ["<code>carry = (a &amp; b) &lt;&lt; 1</code>.", "<code>a = a ^ b</code>; <code>b = carry</code>.", "Stop when b == 0."],
   "note": "Ends after at most 64 rounds: the carry moves left each time.",
   "code": """func getSum(_ a: Int, _ b: Int) -> Int {
    var a = a, b = b
    while b != 0 {
        let carry = (a & b) << 1  // columns where both are 1
        a = a ^ b                 // sum without carries
        b = carry
    }
    return a
}""",
   "why": "<b>Why negatives just work in Swift:</b> Int is 64-bit two's complement and <code>&lt;&lt;</code> never traps, so a carry shifted past bit 63 simply disappears, as in hardware. Java and C++ code often masks to 32 bits; Python needs explicit masking because its ints never overflow."},
 ],
 "dry": {"intro": "a = 5 (0101), b = 3 (0011) · approach 2",
  "headers": ["Round", "a = a ^ b", "b = carry"],
  "rows": [["1","0110","0010"],["2","0100","0100"],["3","0000","1000"],["4","1000","0000 → a = 8 ✓"]],
  "hit": 3, "mono": [1, 2], "note": "The carry walks left one column per round until it lands in an empty column."},
 "side": [["Ripple-carry adder", "O(64)", "O(1)", "Explains the hardware"],
          ["XOR + carry loop", "O(64)", "O(1)", "Default answer"]],
 "trigger": "Arithmetic <b>without arithmetic operators</b> → XOR is addition without carry; AND then shift left gives the carry.",
 "edges": "Negative operands · a or b = 0 · sums that cross zero (−1 + 1) · in Swift, don't mask to 32 bits: 64-bit Int handles the range.",
 "related": "#2 Add Two Numbers · #67 Add Binary · #29 Divide Two Integers · #989 Add to Array-Form of Integer",
 "recall": "while b ≠ 0: carry = (a & b) << 1; a ^= b; b = carry. Return a. XOR adds, AND finds carries.",
},
]
