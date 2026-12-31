# Content for Topic 01 · Arrays (AlgoMaster AM-300). HTML allowed in text fields; code is plain Swift.

TOPIC = {
    "num": "01",
    "name": "Arrays",
    "slug": "arrays",
    "lead": "In-place work, one pass, O(1) extra space. Five moves cover all ten problems: a read/write pointer, a voting counter, prefix and suffix passes, the reverse trick, and using indices as a hash.",
}


def mini(vals, kinds, w=None, r=None):
    out = []
    for i, (v, k) in enumerate(zip(vals, kinds)):
        top = "write" if i == w else ""
        bot = "read" if i == r else ""
        out.append(f'<span class="cell"><i class="w">{top}</i><span class="c {k}">{v}</span><i class="r">{bot}</i></span>')
    return '<span class="mini">' + "".join(out) + "</span>"


def act(main, sub):
    return f'<span class="mono">{main}</span><br><span class="sub">{sub}</span>'


PROBLEMS = [
# ───────────────────────── 1 · Move Zeroes
{
 "id": "move-zeroes", "lc": 283, "title": "Move Zeroes", "diff": "Easy",
 "tags": ["Read/write pointer", "In place"], "tech": "Read/write pointer",
 "problem": ["Move every <code>0</code> to the <b>end</b> of <code>nums</code>. Keep the non-zero values in their <b>original order</b>, and do it <b>in place</b>, without copying the array.",
             "Like a queue where everyone holding a zero ticket steps to the back, and everyone else keeps their place in line."],
 "bullets": ["1 ≤ n ≤ 10⁴; values fit in a 32-bit Int.", "Follow-up: keep the number of operations small."],
 "example": "Input:  nums = [0, 1, 0, 3, 12]\nOutput: [1, 3, 12, 0, 0]\n\nInput:  nums = [0]\nOutput: [0]",
 "example_vis": '<span class="c z">0</span><span class="c nz">1</span><span class="c z">0</span><span class="c nz">3</span><span class="c nz">12</span><span class="arrow">→</span><span class="c nz">1</span><span class="c nz">3</span><span class="c nz">12</span><span class="c z">0</span><span class="c z">0</span>',
 "example_note": "1, 3, 12 keep their order; only the zeros move.",
 "approaches": [
  {"title": "Copy into a new array", "time": "O(n)", "space": "O(n)",
   "intuition": "collect the non-zero values in a new array, pad it with zeros, then copy it back.",
   "steps": ["Append each non-zero to <code>result</code>.", "Fill the rest with zeros.", "<code>nums = result</code>."],
   "note": "Correct, but it breaks the in-place rule.",
   "code": """func moveZeroes(_ nums: inout [Int]) {
    var result: [Int] = []
    result.reserveCapacity(nums.count)
    for num in nums where num != 0 {
        result.append(num)
    }
    let zeros = nums.count - result.count
    result += Array(repeating: 0, count: zeros)
    nums = result
}"""},
  {"title": "Swap into the write slot", "time": "O(n)", "space": "O(1)",
   "intuition": "<code>write</code> marks the next slot for a non-zero; <code>read</code> scans everything. Each non-zero is swapped into <code>write</code>, so zeros drift back on their own.",
   "steps": ["On a non-zero → <code>swapAt(write, read)</code>.", "<code>write += 1</code>."],
   "note": "<b>Invariant:</b> <code>nums[0..&lt;write]</code> holds the non-zeros in order; <code>nums[write..&lt;read]</code> holds only zeros.",
   "code": """func moveZeroes(_ nums: inout [Int]) {
    var write = 0  // next slot for a non-zero
    for read in nums.indices where nums[read] != 0 {
        nums.swapAt(write, read)
        write += 1
    }
}"""},
  {"title": "Swap only when needed", "time": "O(n)", "space": "O(1)",
   "intuition": "same scan, but skip the swap when <code>read == write</code>. Leading non-zeros are already in place, so no memory writes are wasted on them.",
   "steps": ["Non-zero and <code>read != write</code> → swap.", "Non-zero → <code>write += 1</code>."],
   "note": "An array with no zeros gets zero writes.",
   "code": """func moveZeroes(_ nums: inout [Int]) {
    var write = 0
    for read in nums.indices where nums[read] != 0 {
        if read != write {
            nums.swapAt(write, read)  // skip no-op swaps
        }
        write += 1
    }
}""",
   "why": "<b>Staff-level point:</b> Swift's <code>swapAt</code> already returns early when both indices are equal, so in Swift Approaches 2 and 3 do the same number of writes. Say this in an interview; the explicit check still documents intent and matters in languages whose swap has no guard."},
 ],
 "dry": {"intro": "nums = <code>[0, 1, 0, 3, 12]</code> · each row shows the array before that step's action.",
  "headers": ["Step", "read", "write", "Array and pointers", "Action"],
  "rows": [
   ["<b>Step 1</b>", "0", "0", mini([0,1,0,3,12], ["cur","","","",""], 0, 0), act("nums[0] = 0 → skip", "write stays 0")],
   ["<b>Step 2</b>", "1", "0", mini([0,1,0,3,12], ["z","cur","","",""], 0, 1), act("swapAt(0, 1)", "write 0 → 1")],
   ["<b>Step 3</b>", "2", "1", mini([1,0,0,3,12], ["set","z","cur","",""], 1, 2), act("nums[2] = 0 → skip", "write stays 1")],
   ["<b>Step 4</b>", "3", "1", mini([1,0,0,3,12], ["set","z","z","cur",""], 1, 3), act("swapAt(1, 3)", "write 1 → 2")],
   ["<b>Step 5</b>", "4", "2", mini([1,3,0,0,12], ["set","set","z","z","cur"], 2, 4), act("swapAt(2, 4)", "write 2 → 3")],
   ["<b>Done</b>", "5", "3", mini([1,3,12,0,0], ["set","set","set","z","z"], 3, None), act("[1, 3, 12, 0, 0] ✓", "read ran past the end")]],
  "hit": 5, "legend": True,
  "note": "Everything left of <code>write</code> (index 3) is non-zero and in order; everything from <code>write</code> on is zero."},
 "side_headers": ["Approach", "Time", "Space", "Writes", "Use when"],
 "side": [["Extra array", "O(n)", "O(n)", "Always n", "Opening answer only"],
          ["Swap into write slot", "O(n)", "O(1)", "2 per non-zero (unguarded swap)", "Clear in-place answer"],
          ["Swap only when needed", "O(n)", "O(1)", "2 per non-zero that sits after a zero", "Default answer"]],
 "trigger": "\"In place\" + \"keep relative order\" + \"split into two groups\" → a <b>slow write pointer</b> and a <b>fast read pointer</b>.",
 "edges": "All zeros → no swaps · no zeros → no writes in Approach 3 · one element → unchanged · negatives are non-zero (check <code>!= 0</code>) · <code>nums.filter</code> + zeros allocates a new array: Approach 1 in disguise.",
 "related": "#27 Remove Element · #26 Remove Duplicates from Sorted Array · #75 Sort Colors · #905 Sort Array By Parity",
 "recall": "Slow <code>write</code> pointer for the next non-zero slot, fast <code>read</code> pointer scans. On a non-zero, swap into <code>write</code> (skip if same index) and advance. O(n) time, O(1) space, order kept.",
},
# ───────────────────────── 2 · Majority Element
{
 "id": "majority-element", "lc": 169, "title": "Majority Element", "diff": "Easy",
 "tags": ["Boyer–Moore voting", "Counting"], "tech": "Boyer–Moore voting",
 "problem": ["Return the value that appears <b>more than n / 2 times</b>. The input always has one.",
             "Like an election where every vote for someone else cancels one vote for the leader: the majority candidate has too many votes to be wiped out."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; −10⁹ ≤ nums[i] ≤ 10⁹.", "Follow-up: O(n) time and O(1) space."],
 "example": "Input:  nums = [3, 2, 3]\nOutput: 3\n\nInput:  nums = [2, 2, 1, 1, 1, 2, 2]\nOutput: 2",
 "example_note": "In the second case 2 appears 4 times out of 7, more than 7 / 2 = 3.",
 "approaches": [
  {"title": "Count every value", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each value, count how often it appears with a second scan. Stop at the first one above n / 2.",
   "steps": ["For each x.", "Count matches in the whole array.", "count > n / 2 → return x."],
   "note": "5 × 10⁴ elements → up to 2.5 × 10⁹ comparisons.",
   "code": """func majorityElement(_ nums: [Int]) -> Int {
    for x in nums {
        var count = 0
        for y in nums where y == x { count += 1 }
        if count > nums.count / 2 { return x }
    }
    return -1  // unreachable: a majority always exists
}"""},
  {"title": "Frequency map", "time": "O(n)", "space": "O(n)",
   "intuition": "one pass with a dictionary of counts. Return as soon as a count passes n / 2.",
   "steps": ["<code>freq[x, default: 0] += 1</code>.", "<code>freq[x]! &gt; n / 2</code> → return x."],
   "note": "Sorting and taking <code>nums[n / 2]</code> also works: O(n log n), no map.",
   "code": """func majorityElement(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums {
        freq[x, default: 0] += 1
        if freq[x]! > nums.count / 2 { return x }
    }
    return -1
}"""},
  {"title": "Boyer–Moore voting", "time": "O(n)", "space": "O(1)",
   "intuition": "keep one <code>candidate</code> and a <code>count</code>. Same value → +1, different → −1. When the count hits 0, the next value becomes the candidate.",
   "steps": ["<code>count == 0</code> → <code>candidate = x</code>.", "<code>count += (x == candidate) ? 1 : -1</code>."],
   "note": "The survivor is the majority.",
   "code": """func majorityElement(_ nums: [Int]) -> Int {
    var candidate = 0, count = 0
    for x in nums {
        if count == 0 { candidate = x }
        count += (x == candidate) ? 1 : -1
    }
    return candidate
}""",
   "why": "<b>Why it works:</b> every −1 pairs one majority vote with one other vote. The majority has more than half the votes, so it can't be fully cancelled. Without the guarantee, add a second pass to confirm the candidate."},
 ],
 "dry": {"intro": "nums = <code>[2, 2, 1, 1, 1, 2, 2]</code>",
  "headers": ["i", "x", "count before", "candidate", "count after"],
  "rows": [["0","2","0 → reset","2","1"],["1","2","1","2","2"],["2","1","2","2","1"],["3","1","1","2","0"],
           ["4","1","0 → reset","1","1"],["5","2","1","1","0"],["6","2","0 → reset","2","1 → return 2 ✓"]],
  "hit": 6, "note": "The candidate flips twice, yet 2 is the one left standing at the end."},
 "side": [["Count every value", "O(n²)", "O(1)", "Opening answer only"],
          ["Frequency map", "O(n)", "O(n)", "Also gives every frequency"],
          ["Boyer–Moore voting", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Appears more than n / 2 times\" → <b>cancel pairs</b> with a voting counter; more than n / 3 → two candidates.",
 "edges": "n = 1 → that value · all values the same · negatives work the same way · no guaranteed majority → verify the candidate with a second pass.",
 "related": "#229 Majority Element II · #1150 Check If a Number Is Majority Element in a Sorted Array · #2404 Most Frequent Even Element",
 "recall": "Candidate + count. Count 0 → adopt x. Same → +1, different → −1. The majority survives because it outnumbers everyone else combined. O(n), O(1).",
},
# ───────────────────────── 3 · Remove Duplicates from Sorted Array
{
 "id": "remove-duplicates", "lc": 26, "title": "Remove Duplicates from Sorted Array", "diff": "Easy",
 "tags": ["Read/write pointer", "Sorted input"], "tech": "Read/write pointer",
 "problem": ["<code>nums</code> is <b>sorted</b>. Keep one copy of each value at the front, in order, and return <b>k</b>, the number of unique values. What sits after index k − 1 doesn't matter.",
             "Like copying a guest list: you write a name only when it differs from the last name you wrote."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; −100 ≤ nums[i] ≤ 100.", "Sorted in non-decreasing order; do it in place."],
 "example": "Input:  nums = [1, 1, 2]\nOutput: 2, nums = [1, 2, _]\n\nInput:  nums = [0,0,1,1,1,2,2,3,3,4]\nOutput: 5, nums = [0,1,2,3,4, _...]",
 "example_note": "Only the first k slots are checked.",
 "approaches": [
  {"title": "Set, then sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "a Set drops duplicates; sorting restores the order. Copy the result back to the front.",
   "steps": ["<code>Set(nums).sorted()</code>.", "Write it into the first slots.", "Return its count."],
   "note": "Ignores that the input is already sorted.",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    let unique = Set(nums).sorted()
    for (i, x) in unique.enumerated() { nums[i] = x }
    return unique.count
}"""},
  {"title": "Build a new array", "time": "O(n)", "space": "O(n)",
   "intuition": "because the input is sorted, a value is new exactly when it differs from the last one kept.",
   "steps": ["Append x when <code>result.last != x</code>.", "Copy <code>result</code> to the front."],
   "note": "Linear, but uses a second array.",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    var result: [Int] = []
    for x in nums where result.last != x { result.append(x) }
    for (i, x) in result.enumerated() { nums[i] = x }
    return result.count
}"""},
  {"title": "Write pointer, compare with last kept", "time": "O(n)", "space": "O(1)",
   "intuition": "<code>write</code> is the next free slot; <code>nums[write - 1]</code> is the last value kept. Copy <code>nums[read]</code> forward only when it differs.",
   "steps": ["<code>nums[read] != nums[write - 1]</code> → <code>nums[write] = nums[read]</code>.", "<code>write += 1</code>.", "Return <code>write</code>."],
   "note": "Index 0 is always kept, so both pointers start at 1.",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 1  // nums[0] is always kept
    for read in 1..<nums.count where nums[read] != nums[write - 1] {
        nums[write] = nums[read]
        write += 1
    }
    return write
}""",
   "why": "<b>Why compare with <code>nums[write - 1]</code>?</b> It generalises: to allow at most k copies (#80), compare with <code>nums[write - k]</code> and start both pointers at k."},
 ],
 "dry": {"intro": "nums = <code>[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]</code> · write starts at 1",
  "headers": ["read", "nums[read]", "last kept", "Action", "write after"],
  "rows": [["1","0","0","skip","1"],["2","1","0","nums[1] = 1","2"],["3","1","1","skip","2"],["4","1","1","skip","2"],
           ["5","2","1","nums[2] = 2","3"],["6","2","2","skip","3"],["7","3","2","nums[3] = 3","4"],["8","3","3","skip","4"],
           ["9","4","3","nums[4] = 4","5 → return 5 ✓"]],
  "hit": 8, "note": "Front of the array: [0, 1, 2, 3, 4]."},
 "side": [["Set, then sort", "O(n log n)", "O(n)", "Unsorted input"],
          ["Build a new array", "O(n)", "O(n)", "Explaining the idea"],
          ["Write pointer", "O(n)", "O(1)", "Default answer"]],
 "trigger": "<b>Sorted</b> + in place + keep unique → compare each value with the <b>last value kept</b>, not with every earlier value.",
 "edges": "n = 1 → 1 · all values equal → 1 · all unique → n (each step copies a value onto itself) · negatives are fine.",
 "related": "#80 Remove Duplicates from Sorted Array II · #27 Remove Element · #283 Move Zeroes",
 "recall": "write = 1. For each read from 1: if nums[read] differs from nums[write − 1], copy it to nums[write] and advance. Return write. O(n), O(1).",
},
# ───────────────────────── 4 · Best Time to Buy and Sell Stock
{
 "id": "stock-1", "lc": 121, "title": "Best Time to Buy and Sell Stock", "diff": "Easy",
 "tags": ["Min so far", "One pass"], "tech": "Running minimum",
 "problem": ["<code>prices[i]</code> is the price on day i. Make <b>exactly one trade</b>: buy on one day and sell on a <b>later</b> day. Return the biggest profit, or <b>0</b> if every trade loses money.",
             "Looking back at a price chart: what was the biggest climb from a low point to a later high point?"],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ prices[i] ≤ 10⁴.", "You must buy before you sell."],
 "example": "Input:  prices = [7, 1, 5, 3, 6, 4]\nOutput: 5\n\nInput:  prices = [7, 6, 4, 3, 1]\nOutput: 0",
 "example_note": "Buy at 1 (day 1), sell at 6 (day 4). Selling at 7 isn't allowed: day 0 comes before the buy.",
 "approaches": [
  {"title": "Try every buy/sell pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each buy day i, check every later sell day j and keep the best difference.",
   "steps": ["Outer loop: buy day i.", "Inner loop: sell day j &gt; i.", "<code>best = max(best, prices[j] - prices[i])</code>."],
   "note": "10⁵ days → about 5 × 10⁹ pairs: time limit exceeded.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var best = 0
    for i in 0..<prices.count {
        for j in (i + 1)..<prices.count {
            best = max(best, prices[j] - prices[i])
        }
    }
    return best
}"""},
  {"title": "Prefix-minimum array", "time": "O(n)", "space": "O(n)",
   "intuition": "if you sell on day i, the best buy is the cheapest price on or before day i. Precompute it for every day, then check each sell day once.",
   "steps": ["<code>minLeft[i] = min(minLeft[i - 1], prices[i])</code>.", "<code>best = max(prices[i] - minLeft[i])</code>."],
   "note": "Two passes and an extra array.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var minLeft = prices  // cheapest price up to day i
    for i in 1..<prices.count {
        minLeft[i] = min(minLeft[i - 1], prices[i])
    }
    var best = 0
    for i in prices.indices {
        best = max(best, prices[i] - minLeft[i])
    }
    return best
}"""},
  {"title": "Track the cheapest price so far", "time": "O(n)", "space": "O(1)",
   "intuition": "the prefix-minimum array is only ever read at the current day, so one variable is enough. Update the cheapest buy, then ask \"what if I sold today?\"",
   "steps": ["<code>minPrice = min(minPrice, p)</code>.", "<code>best = max(best, p - minPrice)</code>."],
   "note": "Updating the minimum first means a same-day buy and sell gives 0, never a negative.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var minPrice = Int.max, best = 0
    for p in prices {
        minPrice = min(minPrice, p)     // best day to have bought
        best = max(best, p - minPrice)  // sell today?
    }
    return best
}"""},
 ],
 "dry": {"intro": "prices = <code>[7, 1, 5, 3, 6, 4]</code>",
  "headers": ["day", "p", "minPrice", "p − minPrice", "best"],
  "rows": [["0","7","7","0","0"],["1","1","1","0","0"],["2","5","1","4","4"],["3","3","1","2","4"],["4","6","1","5","5"],["5","4","1","3","5 ✓"]],
  "hit": 4, "note": "The best trade is found on day 4; day 5 can't beat it."},
 "side": [["All pairs", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix-min array", "O(n)", "O(n)", "Explains the idea step by step"],
          ["Running minimum", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Best pair with i &lt; j\" → for each j, keep the <b>best value seen before j</b> in one variable.",
 "edges": "One day → 0 · prices only fall → 0 · lowest price on the last day → it can't be used as a buy.",
 "related": "#122 Stock II (unlimited trades) · #123 Stock III · #53 Maximum Subarray (Kadane, same running idea)",
 "recall": "minPrice = min(minPrice, p); best = max(best, p − minPrice). One pass, O(1). Update the minimum before computing the profit.",
},
# ───────────────────────── 5 · Rotate Array
{
 "id": "rotate-array", "lc": 189, "title": "Rotate Array", "diff": "Medium",
 "tags": ["Reverse three times", "In place"], "tech": "Reverse three times",
 "problem": ["Rotate <code>nums</code> to the <b>right by k</b> steps, in place: each value moves k slots right, wrapping around the end.",
             "Like a train where the last k carriages are unhooked and moved to the front, in the same order."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ k ≤ 10⁵ (k can be larger than n).", "Follow-up: O(1) extra space."],
 "example": "Input:  nums = [1,2,3,4,5,6,7], k = 3\nOutput: [5,6,7,1,2,3,4]\n\nInput:  nums = [-1,-100,3,99], k = 2\nOutput: [3,99,-1,-100]",
 "example_note": "The last k values, 5, 6, 7, move to the front in the same order.",
 "approaches": [
  {"title": "Rotate by one, k times", "time": "O(n·k)", "space": "O(1)",
   "intuition": "save the last value, shift everything one slot right, put the saved value at the front. Repeat k % n times.",
   "steps": ["<code>last = nums[n - 1]</code>.", "Shift right by one.", "<code>nums[0] = last</code>; repeat."],
   "note": "n = k = 10⁵ → 10¹⁰ moves: too slow.",
   "code": """func rotate(_ nums: inout [Int], _ k: Int) {
    let n = nums.count
    for _ in 0..<(k % n) {
        let last = nums[n - 1]
        for i in stride(from: n - 1, to: 0, by: -1) {
            nums[i] = nums[i - 1]
        }
        nums[0] = last
    }
}"""},
  {"title": "Copy to the target index", "time": "O(n)", "space": "O(n)",
   "intuition": "value at index i ends at <code>(i + k) % n</code>. Write each one there in a second array.",
   "steps": ["<code>result[(i + k) % n] = nums[i]</code>.", "<code>nums = result</code>."],
   "note": "Simple and linear, but not in place.",
   "code": """func rotate(_ nums: inout [Int], _ k: Int) {
    let n = nums.count
    var result = nums
    for i in 0..<n {
        result[(i + k) % n] = nums[i]
    }
    nums = result
}"""},
  {"title": "Reverse all, then each part", "time": "O(n)", "space": "O(1)",
   "intuition": "reversing the whole array brings the last k values to the front, but backwards. Reversing each block fixes the order inside it.",
   "steps": ["<code>shift = k % n</code>.", "Reverse all.", "Reverse <code>[..&lt;shift]</code>, then <code>[shift...]</code>."],
   "note": "Each element moves at most twice.",
   "code": """func rotate(_ nums: inout [Int], _ k: Int) {
    let shift = k % nums.count
    nums.reverse()
    nums[..<shift].reverse()
    nums[shift...].reverse()
}""",
   "why": "<b>Swift detail:</b> <code>nums[..&lt;shift].reverse()</code> mutates the array in place through the subscript's modify accessor, with no copy. In an interview you can also show a hand-written <code>reverse(l, r)</code> with <code>swapAt</code>."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 4, 5, 6, 7]</code>, k = 3 → shift = 3",
  "headers": ["Step", "Operation", "Array after"],
  "rows": [["0","start","[1, 2, 3, 4, 5, 6, 7]"],["1","reverse all","[7, 6, 5, 4, 3, 2, 1]"],
           ["2","reverse [0..&lt;3]","[5, 6, 7, 4, 3, 2, 1]"],["3","reverse [3...]","[5, 6, 7, 1, 2, 3, 4] ✓"]],
  "hit": 3, "mono": [2], "note": "Step 1 puts 7, 6, 5 at the front; step 2 turns them back into 5, 6, 7."},
 "side": [["Rotate by one", "O(n·k)", "O(1)", "Opening answer only"],
          ["Copy to target", "O(n)", "O(n)", "Clear and safe"],
          ["Three reversals", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Rotate / shift by k in place\" → <b>reverse all, then reverse each part</b>.",
 "edges": "k ≥ n → use k % n · k = 0 or k = n → unchanged · n = 1 · negative values are fine.",
 "related": "#61 Rotate List · #151 Reverse Words in a String · #796 Rotate String",
 "recall": "shift = k % n. Reverse all, reverse the first shift, reverse the rest. O(n), O(1).",
},
# ───────────────────────── 6 · Product of Array Except Self
{
 "id": "product-except-self", "lc": 238, "title": "Product of Array Except Self", "diff": "Medium",
 "tags": ["Prefix & suffix", "No division"], "tech": "Prefix and suffix products",
 "problem": ["Return <code>answer</code> where <code>answer[i]</code> is the <b>product of every value except nums[i]</b>. O(n) time and <b>no division</b>.",
             "For each seat in a row, multiply everything to its left by everything to its right."],
 "bullets": ["2 ≤ n ≤ 10⁵; −30 ≤ nums[i] ≤ 30.", "Every product fits in a 32-bit Int.", "Follow-up: O(1) extra space (the output doesn't count)."],
 "example": "Input:  nums = [1, 2, 3, 4]\nOutput: [24, 12, 8, 6]\n\nInput:  nums = [-1, 1, 0, -3, 3]\nOutput: [0, 0, 9, 0, 0]",
 "example_note": "answer[2] = 1 × 2 (left) × 4 (right) = 8.",
 "approaches": [
  {"title": "Multiply all the others", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each index, multiply every other value.",
   "steps": ["For each i.", "Multiply <code>nums[j]</code> for all j ≠ i."],
   "note": "10⁵ values → 10¹⁰ multiplications.",
   "code": """func productExceptSelf(_ nums: [Int]) -> [Int] {
    var answer = [Int](repeating: 1, count: nums.count)
    for i in nums.indices {
        for j in nums.indices where j != i {
            answer[i] *= nums[j]
        }
    }
    return answer
}"""},
  {"title": "Prefix and suffix arrays", "time": "O(n)", "space": "O(n)",
   "intuition": "<code>prefix[i]</code> = product of everything left of i; <code>suffix[i]</code> = product of everything right of i. The answer is their product.",
   "steps": ["Fill <code>prefix</code> left to right.", "Fill <code>suffix</code> right to left.", "<code>answer[i] = prefix[i] * suffix[i]</code>."],
   "note": "Two helper arrays.",
   "code": """func productExceptSelf(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var prefix = [Int](repeating: 1, count: n)
    var suffix = [Int](repeating: 1, count: n)
    for i in 1..<n {
        prefix[i] = prefix[i - 1] * nums[i - 1]
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        suffix[i] = suffix[i + 1] * nums[i + 1]
    }
    return (0..<n).map { prefix[$0] * suffix[$0] }
}"""},
  {"title": "Output as prefix, running suffix", "time": "O(n)", "space": "O(1)",
   "intuition": "store the left products in <code>answer</code> itself. Then walk right to left with one variable, <code>right</code>, and multiply it in.",
   "steps": ["Pass 1: <code>answer[i] = answer[i - 1] * nums[i - 1]</code>.", "Pass 2: <code>answer[i] *= right</code>; <code>right *= nums[i]</code>."],
   "note": "O(1) extra: the output array doesn't count.",
   "code": """func productExceptSelf(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var answer = [Int](repeating: 1, count: n)
    for i in 1..<n {
        answer[i] = answer[i - 1] * nums[i - 1]  // left products
    }
    var right = 1
    for i in stride(from: n - 1, through: 0, by: -1) {
        answer[i] *= right                         // times right products
        right *= nums[i]
    }
    return answer
}""",
   "why": "<b>Why not divide?</b> It's banned, and it breaks on zeros: one zero means only its index is non-zero; two zeros make every answer 0."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 4]</code> · after pass 1, answer = <code>[1, 1, 2, 6]</code> (left products)",
  "headers": ["i (pass 2)", "left product", "right before", "answer[i]", "right after"],
  "rows": [["3","6","1","6","4"],["2","2","4","8","12"],["1","1","12","12","24"],["0","1","24","24","24"]],
  "hit": 3, "note": "Result: [24, 12, 8, 6]."},
 "side": [["Multiply the others", "O(n²)", "O(1)", "Opening answer only"],
          ["Prefix + suffix arrays", "O(n)", "O(n)", "Explaining the idea"],
          ["Output + running suffix", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Everything except i\" → <b>left part × right part</b>, built with a prefix pass and a suffix pass.",
 "edges": "One zero → only that index is non-zero · two zeros → all zeros · negatives flip signs · n = 2 → the two values swap.",
 "related": "#42 Trapping Rain Water (left/right max) · #152 Maximum Product Subarray · #303 Range Sum Query",
 "recall": "Pass 1 left to right: answer holds left products. Pass 2 right to left: multiply in a running right product. O(n), O(1) extra, no division.",
},
# ───────────────────────── 7 · Best Time to Buy and Sell Stock II
{
 "id": "stock-2", "lc": 122, "title": "Best Time to Buy and Sell Stock II", "diff": "Medium",
 "tags": ["Greedy", "State machine DP"], "tech": "Greedy: add every rise",
 "problem": ["Same prices, but you may trade <b>as many times as you like</b>, holding at most one share at a time. Return the maximum profit.",
             "Walking over hills: collect every uphill step and skip every downhill one."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; 0 ≤ prices[i] ≤ 10⁴.", "You can sell and buy again on the same day."],
 "example": "Input:  prices = [7, 1, 5, 3, 6, 4]\nOutput: 7\n\nInput:  prices = [1, 2, 3, 4, 5]\nOutput: 4",
 "example_note": "Buy 1 → sell 5 (+4), buy 3 → sell 6 (+3). In the second case, 1 → 5 equals the sum of the daily rises.",
 "approaches": [
  {"title": "Try every choice (recursion)", "time": "O(2ⁿ)", "space": "O(n)",
   "intuition": "on each day either do nothing or act: buy if free, sell if holding. Take the better branch.",
   "steps": ["<code>skip = best(day + 1, holding)</code>.", "<code>act</code> = sell or buy, then recurse.", "Return <code>max(skip, act)</code>."],
   "note": "Two branches per day. Memoising (day, holding) leads to Approach 2.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    func best(_ day: Int, _ holding: Bool) -> Int {
        if day == prices.count { return 0 }
        let skip = best(day + 1, holding)
        let act = holding
            ? prices[day] + best(day + 1, false)   // sell
            : -prices[day] + best(day + 1, true)   // buy
        return max(skip, act)
    }
    return best(0, false)
}"""},
  {"title": "Two-state DP: free / hold", "time": "O(n)", "space": "O(1)",
   "intuition": "track the best cash when <b>free</b> (no share) and when <b>holding</b> one. Each day: free = rest or sell; hold = rest or buy.",
   "steps": ["<code>newFree = max(free, hold + p)</code>.", "<code>newHold = max(hold, free - p)</code>.", "Return <code>free</code>."],
   "note": "Extends directly to fees (#714) and cooldowns (#309).",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var free = 0, hold = Int.min / 2  // best cash without / with a share
    for p in prices {
        let newFree = max(free, hold + p)  // rest or sell
        let newHold = max(hold, free - p)  // rest or buy
        free = newFree
        hold = newHold
    }
    return free
}"""},
  {"title": "Greedy: add every rise", "time": "O(n)", "space": "O(1)",
   "intuition": "any climb from a to b over several days equals the sum of its daily rises. So adding every positive day-to-day difference gives the best possible total.",
   "steps": ["For each day i ≥ 1.", "<code>prices[i] &gt; prices[i - 1]</code> → add the difference."],
   "note": "Shortest code; only valid with no fee or cooldown.",
   "code": """func maxProfit(_ prices: [Int]) -> Int {
    var profit = 0
    for i in 1..<prices.count where prices[i] > prices[i - 1] {
        profit += prices[i] - prices[i - 1]
    }
    return profit
}""",
   "why": "<b>Why <code>Int.min / 2</code>?</b> <code>hold + p</code> on day 0 would overflow <code>Int.min</code>, which traps in Swift. Halving leaves room for the addition."},
 ],
 "dry": {"intro": "prices = <code>[7, 1, 5, 3, 6, 4]</code> · greedy",
  "headers": ["i", "prices[i − 1] → prices[i]", "difference", "added?", "profit"],
  "rows": [["1","7 → 1","−6","No","0"],["2","1 → 5","+4","Yes","4"],["3","5 → 3","−2","No","4"],["4","3 → 6","+3","Yes","7"],["5","6 → 4","−2","No","7 ✓"]],
  "hit": 4, "note": "The two rises match the two trades: 1 → 5 and 3 → 6."},
 "side": [["Recursion", "O(2ⁿ)", "O(n)", "Shows the choices"],
          ["Free / hold DP", "O(n)", "O(1)", "Fees, cooldowns, k trades"],
          ["Add every rise", "O(n)", "O(1)", "Default for this exact problem"]],
 "trigger": "Unlimited trades, no fee → <b>sum of positive differences</b>. Any extra rule (fee, cooldown, k trades) → <b>state-machine DP</b>.",
 "edges": "n = 1 → 0 · prices only fall → 0 · flat prices → 0 · same-day sell and buy is allowed.",
 "related": "#121 Stock I · #714 Stock with Transaction Fee · #309 Stock with Cooldown · #188 Stock IV",
 "recall": "Add prices[i] − prices[i − 1] whenever it's positive. For fees or cooldowns, switch to free/hold DP. O(n), O(1).",
},
# ───────────────────────── 8 · Number of Zero-Filled Subarrays
{
 "id": "zero-filled-subarrays", "lc": 2348, "title": "Number of Zero-Filled Subarrays", "diff": "Medium",
 "tags": ["Count runs", "Ending here"], "tech": "Count run lengths",
 "problem": ["Count the contiguous subarrays made <b>only of zeros</b>.",
             "Each new zero in a run starts as many new all-zero subarrays as the run is long so far: one for itself, plus one for each zero just before it."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹.", "The answer can pass 2³¹: Swift's 64-bit Int is fine."],
 "example": "Input:  nums = [1, 3, 0, 0, 2, 0, 0, 4]\nOutput: 6\n\nInput:  nums = [0, 0, 0, 2, 0, 0]\nOutput: 9",
 "example_note": "Each run of 2 zeros gives [0], [0], [0, 0] → 3; two runs → 6.",
 "approaches": [
  {"title": "Extend from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each index, walk right while the values are zero; each step is one more subarray.",
   "steps": ["For each start i.", "While <code>nums[j] == 0</code>: count += 1, j += 1."],
   "note": "An array of all zeros costs n²/2 steps.",
   "code": """func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var count = 0
    for i in nums.indices {
        var j = i
        while j < nums.count && nums[j] == 0 {
            count += 1
            j += 1
        }
    }
    return count
}"""},
  {"title": "Run lengths with L(L+1)/2", "time": "O(n)", "space": "O(1)",
   "intuition": "a run of L zeros holds 1 + 2 + … + L = L(L + 1)/2 subarrays. Add that when each run ends.",
   "steps": ["Zero → <code>run += 1</code>.", "Non-zero → add <code>run * (run + 1) / 2</code>, reset.", "Close the last run after the loop."],
   "note": "Easy to forget the final run.",
   "code": """func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var total = 0, run = 0
    for x in nums {
        if x == 0 {
            run += 1
        } else {
            total += run * (run + 1) / 2
            run = 0
        }
    }
    return total + run * (run + 1) / 2  // close the last run
}"""},
  {"title": "Add the run length every step", "time": "O(n)", "space": "O(1)",
   "intuition": "the zero that makes the run <code>run</code> long ends exactly <code>run</code> all-zero subarrays. Add it on every step.",
   "steps": ["<code>run = (x == 0) ? run + 1 : 0</code>.", "<code>total += run</code>."],
   "note": "Same maths as Approach 2, with no end-of-array special case.",
   "code": """func zeroFilledSubarray(_ nums: [Int]) -> Int {
    var total = 0, run = 0
    for x in nums {
        run = (x == 0) ? run + 1 : 0
        total += run  // all-zero subarrays ending here
    }
    return total
}"""},
 ],
 "dry": {"intro": "nums = <code>[1, 3, 0, 0, 2, 0, 0, 4]</code>",
  "headers": ["i", "x", "run", "total"],
  "rows": [["0","1","0","0"],["1","3","0","0"],["2","0","1","1"],["3","0","2","3"],["4","2","0","3"],["5","0","1","4"],["6","0","2","6"],["7","4","0","6 ✓"]],
  "hit": 7, "note": "Each run adds 1 + 2 = 3."},
 "side": [["Extend from each start", "O(n²)", "O(1)", "Opening answer only"],
          ["Run length formula", "O(n)", "O(1)", "Shows the maths"],
          ["Add run every step", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Count subarrays where every element meets X\" → subarrays <b>ending at i</b> = current run length; sum them.",
 "edges": "No zeros → 0 · all zeros → n(n + 1)/2, about 5 × 10⁹ for n = 10⁵ · negatives aren't zero · run at the very end (Approach 2).",
 "related": "#1513 Number of Substrings With Only 1s · #413 Arithmetic Slices · #2110 Number of Smooth Descent Periods",
 "recall": "run = zero ? run + 1 : 0; total += run. Each zero ends run new subarrays. O(n), O(1).",
},
# ───────────────────────── 9 · Increasing Triplet Subsequence
{
 "id": "increasing-triplet", "lc": 334, "title": "Increasing Triplet Subsequence", "diff": "Medium",
 "tags": ["Greedy", "Two smallest so far"], "tech": "Two smallest-so-far",
 "problem": ["Return <code>true</code> if there are indices <b>i &lt; j &lt; k</b> with <b>nums[i] &lt; nums[j] &lt; nums[k]</b>. They don't have to be next to each other.",
             "Building a staircase: keep the lowest possible first step and the lowest possible second step. Anything above the second step completes the stairs."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁵; values fit in a 32-bit Int.", "Follow-up: O(n) time and O(1) space."],
 "example": "Input:  nums = [1, 2, 3, 4, 5]\nOutput: true\n\nInput:  nums = [2, 1, 5, 0, 4, 6]\nOutput: true",
 "example_note": "Second case: 0, 4, 6 at indices 3, 4, 5.",
 "approaches": [
  {"title": "Check every triple", "time": "O(n³)", "space": "O(1)",
   "intuition": "try every i &lt; j &lt; k, pruning when a pair isn't increasing.",
   "steps": ["i, then j &gt; i with a bigger value.", "k &gt; j with a bigger value → true."],
   "note": "Hopeless at n = 5 × 10⁵.",
   "code": """func increasingTriplet(_ nums: [Int]) -> Bool {
    let n = nums.count
    for i in 0..<n {
        for j in (i + 1)..<n where nums[j] > nums[i] {
            for k in (j + 1)..<n where nums[k] > nums[j] {
                return true
            }
        }
    }
    return false
}"""},
  {"title": "Smaller on the left, bigger on the right", "time": "O(n)", "space": "O(n)",
   "intuition": "j can be the middle if something smaller sits to its left and something bigger to its right. Precompute the left minimum and right maximum.",
   "steps": ["<code>leftMin</code>, left to right.", "<code>rightMax</code>, right to left.", "Any j with <code>leftMin[j - 1] &lt; nums[j] &lt; rightMax[j + 1]</code>."],
   "note": "Clear and linear, but two extra arrays.",
   "code": """func increasingTriplet(_ nums: [Int]) -> Bool {
    let n = nums.count
    guard n >= 3 else { return false }
    var leftMin = nums, rightMax = nums
    for i in 1..<n {
        leftMin[i] = min(leftMin[i - 1], nums[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        rightMax[i] = max(rightMax[i + 1], nums[i])
    }
    for j in 1..<(n - 1) where leftMin[j - 1] < nums[j] && nums[j] < rightMax[j + 1] {
        return true
    }
    return false
}"""},
  {"title": "Keep first and second", "time": "O(n)", "space": "O(1)",
   "intuition": "<code>first</code> = smallest value so far; <code>second</code> = smallest value that has something smaller before it. A value above both completes a triplet.",
   "steps": ["<code>x &lt;= first</code> → first = x.", "<code>x &lt;= second</code> → second = x.", "Else → true."],
   "note": "<code>&lt;=</code> stops equal values counting as increasing.",
   "code": """func increasingTriplet(_ nums: [Int]) -> Bool {
    var first = Int.max, second = Int.max
    for x in nums {
        if x <= first {
            first = x   // new smallest
        } else if x <= second {
            second = x  // has a smaller value before it
        } else {
            return true // bigger than both
        }
    }
    return false
}""",
   "why": "<b>Why can <code>first</code> move past <code>second</code>?</b> After <code>first</code> drops to a later, smaller value, <code>second</code> still proves an earlier smaller value existed. Any x &gt; second still completes a real triplet."},
 ],
 "dry": {"intro": "nums = <code>[2, 1, 5, 0, 4, 6]</code>",
  "headers": ["x", "branch", "first", "second"],
  "rows": [["2","x ≤ first","2","∞"],["1","x ≤ first","1","∞"],["5","x ≤ second","1","5"],["0","x ≤ first","0","5"],["4","x ≤ second","0","4"],["6","above both","0","4 → true ✓"]],
  "hit": 5, "note": "At x = 0, first sits after second, yet second = 4 later still backs a real triplet."},
 "side": [["Every triple", "O(n³)", "O(1)", "Opening answer only"],
          ["Left min / right max", "O(n)", "O(n)", "Easy to prove"],
          ["first and second", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Increasing subsequence of length 3 (or k)\" → keep the <b>smallest tail for each length</b>; the same idea drives O(n log n) LIS.",
 "edges": "n &lt; 3 → false · duplicates [1, 1, 1] → false (use &lt;=) · first updated after second is fine · negatives work the same.",
 "related": "#300 Longest Increasing Subsequence · #456 132 Pattern · #2367 Number of Arithmetic Triplets",
 "recall": "first = second = ∞. x ≤ first → first; x ≤ second → second; else true. O(n), O(1).",
},
# ───────────────────────── 10 · First Missing Positive
{
 "id": "first-missing-positive", "lc": 41, "title": "First Missing Positive", "diff": "Hard",
 "tags": ["Index as hash", "Cyclic placement"], "tech": "Index as hash",
 "problem": ["Return the <b>smallest positive integer not in</b> <code>nums</code>, in O(n) time and O(1) extra space.",
             "n chairs numbered 1 to n: seat each value v on chair v. The first chair without its own number is the answer."],
 "bullets": ["1 ≤ n ≤ 10⁵; values fit in a 32-bit Int.", "Key fact: the answer is always in 1…n + 1."],
 "example": "Input:  nums = [3, 4, -1, 1]\nOutput: 2\n\nInput:  nums = [7, 8, 9, 11, 12]\nOutput: 1",
 "example_note": "With n values, at best 1…n are all present, so the answer is n + 1 at most.",
 "approaches": [
  {"title": "Try 1, 2, 3, … with a search", "time": "O(n²)", "space": "O(1)",
   "intuition": "start at 1 and keep going while the array contains the candidate.",
   "steps": ["<code>candidate = 1</code>.", "While <code>nums.contains(candidate)</code>: candidate += 1."],
   "note": "Up to n + 1 searches of n elements.",
   "code": """func firstMissingPositive(_ nums: [Int]) -> Int {
    var candidate = 1
    while nums.contains(candidate) { candidate += 1 }
    return candidate
}"""},
  {"title": "Set lookup", "time": "O(n)", "space": "O(n)",
   "intuition": "put everything in a Set, then check 1…n + 1 in order.",
   "steps": ["<code>seen = Set(nums)</code>.", "First v in 1…n + 1 not in seen."],
   "note": "Linear, but breaks the O(1) space rule.",
   "code": """func firstMissingPositive(_ nums: [Int]) -> Int {
    let seen = Set(nums)
    for v in 1...(nums.count + 1) where !seen.contains(v) {
        return v
    }
    return nums.count + 1
}"""},
  {"title": "Place each value at its home index", "time": "O(n)", "space": "O(1)",
   "intuition": "value v belongs at index v − 1. Swap values home until every in-range value sits there; the first index i holding the wrong value means i + 1 is missing.",
   "steps": ["While <code>1 ≤ nums[i] ≤ n</code> and not home → swap it home.", "Scan: first <code>nums[i] != i + 1</code> → return i + 1.", "All placed → n + 1."],
   "note": "Each swap seats one value for good, so there are at most n swaps in total.",
   "code": """func firstMissingPositive(_ nums: [Int]) -> Int {
    var nums = nums  // LeetCode passes nums by value
    let n = nums.count
    for i in 0..<n {
        // value v lives at index v - 1
        while nums[i] > 0 && nums[i] <= n && nums[nums[i] - 1] != nums[i] {
            let home = nums[i] - 1
            nums.swapAt(i, home)
        }
    }
    for i in 0..<n where nums[i] != i + 1 {
        return i + 1
    }
    return n + 1
}""",
   "why": "<b>Why check <code>nums[home] != nums[i]</code>?</b> With duplicates like [1, 1], the value is already home, and swapping equal values would loop forever. Note: <code>var nums = nums</code> copies the input once, because LeetCode's Swift signature isn't <code>inout</code>."},
 ],
 "dry": {"intro": "nums = <code>[3, 4, -1, 1]</code>, n = 4",
  "headers": ["i", "Action", "Array after"],
  "rows": [["0","3 → home 2: swapAt(0, 2)","[-1, 4, 3, 1]"],["0","−1 out of range → next","[-1, 4, 3, 1]"],
           ["1","4 → home 3: swapAt(1, 3)","[-1, 1, 3, 4]"],["1","1 → home 0: swapAt(1, 0)","[1, -1, 3, 4]"],
           ["2, 3","3 and 4 already home","[1, -1, 3, 4]"],["scan","index 1 holds −1, not 2","return 2 ✓"]],
  "hit": 5, "mono": [1, 2], "note": "Index 1 should hold 2; it doesn't, so 2 is the first missing positive."},
 "side": [["Try 1, 2, 3, …", "O(n²)", "O(1)", "Opening answer only"],
          ["Set lookup", "O(n)", "O(n)", "When space is free"],
          ["Cyclic placement", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Values meant to be <b>1…n</b> + O(1) space → <b>use the index as the hash</b>: cyclic sort, or mark presence by negating.",
 "edges": "All negative → 1 · [1…n] complete → n + 1 · duplicates [1, 1] → 2 · huge values are ignored · 0 isn't positive.",
 "related": "#448 Find All Numbers Disappeared in an Array · #287 Find the Duplicate Number · #268 Missing Number · #442 Find All Duplicates",
 "recall": "Answer is in 1…n + 1. Swap each in-range value v to index v − 1 (skip if already there). First index i with nums[i] ≠ i + 1 → i + 1; else n + 1. O(n), O(1).",
},
]
