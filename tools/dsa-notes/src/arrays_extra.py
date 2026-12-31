# AM-600 additions to Topic 01 · Arrays.

def mini(vals, kinds, marks=None):
    marks = marks or {}
    out = []
    for i, (v, k) in enumerate(zip(vals, kinds)):
        out.append(f'<span class="cell"><i class="w">{marks.get(i, "")}</i><span class="c {k}">{v}</span><i class="r"></i></span>')
    return '<span class="mini tight">' + "".join(out) + "</span>"

S = "set"

NEW = [
# ───────────────────────── Max Consecutive Ones
{
 "id": "max-consecutive-ones", "lc": 485, "title": "Max Consecutive Ones", "diff": "Easy",
 "tags": ["Running count", "One pass"], "tech": "Running count, reset on 0",
 "problem": ["<code>nums</code> holds only 0s and 1s. Return the length of the <b>longest run of consecutive 1s</b>.",
             "Like counting your longest streak of workout days on a calendar: the streak grows on each 1 and breaks on a 0."],
 "bullets": ["1 ≤ n ≤ 10⁵; each value is 0 or 1."],
 "example": "Input:  [1, 1, 0, 1, 1, 1]\nOutput: 3\n\nInput:  [1, 0, 1, 1, 0, 1]\nOutput: 2",
 "example_note": "The last three 1s form the longest run.",
 "approaches": [
  {"title": "Measure a run from every index", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each index, walk right while the values are 1 and record the length.",
   "steps": ["For each start i.", "Walk j while <code>nums[j] == 1</code>.", "<code>best = max(best, j - i)</code>."],
   "note": "All 1s costs n²/2 steps.",
   "code": """func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        var j = i
        while j < nums.count && nums[j] == 1 { j += 1 }
        best = max(best, j - i)
    }
    return best
}"""},
  {"title": "Split on zeros", "time": "O(n)", "space": "O(n)",
   "intuition": "splitting on 0 leaves exactly the runs of 1s. The longest piece is the answer.",
   "steps": ["<code>split(separator: 0)</code>.", "Max of the piece lengths, or 0."],
   "note": "A neat one-liner; the split creates slices for every run.",
   "code": """func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    nums.split(separator: 0).map(\\.count).max() ?? 0
}"""},
  {"title": "Running count", "time": "O(n)", "space": "O(1)",
   "intuition": "keep the length of the current run: +1 on a 1, reset to 0 on a 0. Track the best seen.",
   "steps": ["<code>run = x == 1 ? run + 1 : 0</code>.", "<code>best = max(best, run)</code>."],
   "note": "One pass, two variables.",
   "code": """func findMaxConsecutiveOnes(_ nums: [Int]) -> Int {
    var run = 0, best = 0
    for x in nums {
        run = (x == 1) ? run + 1 : 0
        best = max(best, run)
    }
    return best
}""",
   "why": "<b>Swift detail:</b> <code>split</code> returns <code>ArraySlice</code> views, not copies of the numbers, but it still allocates an array of slices. The running count allocates nothing."},
 ],
 "dry": {"intro": "nums = <code>[1, 1, 0, 1, 1, 1]</code> · approach 3",
  "headers": ["i", "x", "run", "best"],
  "rows": [["0","1","1","1"],["1","1","2","2"],["2","0","0","2"],["3","1","1","2"],["4","1","2","2"],["5","1","3","3 ✓"]],
  "hit": 5, "note": "The 0 at index 2 resets the run; best keeps the earlier 2 until the run passes it."},
 "side": [["Run from every index", "O(n²)", "O(1)", "Opening answer only"],
          ["Split on zeros", "O(n)", "O(n)", "Quick Swift one-liner"],
          ["Running count", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Longest run of X\" → a <b>running counter</b> that resets when the run breaks.",
 "edges": "All zeros → 0 · all ones → n · a run at the very end must still update best (it does: best updates every step).",
 "related": "#487 Max Consecutive Ones II · #1004 Max Consecutive Ones III (sliding window) · #2348 Number of Zero-Filled Subarrays",
 "recall": "run = x == 1 ? run + 1 : 0; best = max(best, run). O(n), O(1).",
},
# ───────────────────────── Third Maximum Number
{
 "id": "third-maximum", "lc": 414, "title": "Third Maximum Number", "diff": "Easy",
 "tags": ["Top three", "Optionals"], "tech": "Three distinct maxima",
 "problem": ["Return the <b>third largest distinct</b> value. If there are fewer than three distinct values, return the <b>largest</b>.",
             "Like a podium: duplicates share a step, so two people with the same score don't take two places."],
 "bullets": ["1 ≤ n ≤ 10⁴; values span the full 32-bit range.", "Follow-up: O(n) time."],
 "example": "Input:  [3, 2, 1]\nOutput: 1\n\nInput:  [2, 2, 3, 1]\nOutput: 1\n\nInput:  [1, 2]\nOutput: 2",
 "example_note": "In the second case the two 2s count once, so 1 is third.",
 "approaches": [
  {"title": "Distinct, then sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "remove duplicates with a Set, sort descending, take index 2 or fall back to index 0.",
   "steps": ["<code>Set(nums)</code>, sorted descending.", "3 or more values → <code>d[2]</code>, else <code>d[0]</code>."],
   "note": "Sorts everything to read three values.",
   "code": """func thirdMax(_ nums: [Int]) -> Int {
    let d = Set(nums).sorted(by: >)
    return d.count >= 3 ? d[2] : d[0]
}"""},
  {"title": "A Set of at most three", "time": "O(n)", "space": "O(1)",
   "intuition": "keep a Set of the three largest distinct values. When it grows to four, drop the smallest.",
   "steps": ["Insert x.", "Size 4 → remove the min.", "Size 3 → min; else max."],
   "note": "The Set never holds more than 4 values, so each step is O(1).",
   "code": """func thirdMax(_ nums: [Int]) -> Int {
    var top = Set<Int>()
    for x in nums {
        top.insert(x)
        if top.count > 3 { top.remove(top.min()!) }
    }
    return top.count == 3 ? top.min()! : top.max()!
}"""},
  {"title": "Three optionals", "time": "O(n)", "space": "O(1)",
   "intuition": "track <code>first &gt; second &gt; third</code>. Skip duplicates; a new value shifts the lower ones down.",
   "steps": ["Equal to any of the three → skip.", "Bigger than first → shift all down.", "Else bigger than second, or third → shift from there."],
   "note": "<code>nil</code> means \"not found yet\".",
   "code": """func thirdMax(_ nums: [Int]) -> Int {
    var first: Int?, second: Int?, third: Int?
    for x in nums {
        if x == first || x == second || x == third { continue }
        if first == nil || x > first! {
            (first, second, third) = (x, first, second)
        } else if second == nil || x > second! {
            (second, third) = (x, second)
        } else if third == nil || x > third! {
            third = x
        }
    }
    return third ?? first!
}""",
   "why": "<b>Why optionals, not <code>Int.min</code>?</b> <code>Int.min</code> as \"empty\" breaks when the input really contains it (in Swift, <code>Int.min</code> is 64-bit, but a sentinel is still a bug waiting to happen). Optionals make \"not found yet\" explicit."},
 ],
 "dry": {"intro": "nums = <code>[2, 2, 3, 1]</code> · approach 3",
  "headers": ["x", "Branch", "first", "second", "third"],
  "rows": [["2","new first","2","nil","nil"],["2","duplicate → skip","2","nil","nil"],["3","new first (2 shifts down)","3","2","nil"],["1","new third","3","2","1 → return 1 ✓"]],
  "hit": 3, "mono": [2, 3, 4], "note": "The duplicate 2 is skipped, so it can't take two places."},
 "side": [["Distinct + sort", "O(n log n)", "O(n)", "Quick to write"],
          ["Set of three", "O(n)", "O(1)", "Easy and linear"],
          ["Three optionals", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"kth largest for a small fixed k\" → keep <b>k variables</b> (or a tiny Set or heap); larger k → a heap of size k.",
 "edges": "Duplicates count once · fewer than 3 distinct → the maximum · Int.min in the input · negative values.",
 "related": "#215 Kth Largest Element · #628 Maximum Product of Three Numbers · #1796 Second Largest Digit in a String",
 "recall": "first, second, third as optionals. Skip duplicates; shift down on a bigger value. Return third ?? first. O(n), O(1).",
},
# ───────────────────────── Shuffle the Array
{
 "id": "shuffle-the-array", "lc": 1470, "title": "Shuffle the Array", "diff": "Easy",
 "tags": ["Interleave", "Bit packing"], "tech": "Interleave halves",
 "problem": ["<code>nums</code> is <code>[x₁…xₙ, y₁…yₙ]</code>. Return <code>[x₁, y₁, x₂, y₂, …, xₙ, yₙ]</code>.",
             "Like riffle-shuffling a deck split exactly in half: one card from the left pile, one from the right."],
 "bullets": ["1 ≤ n ≤ 500; 1 ≤ nums[i] ≤ 10³.", "Values fit in 10 bits, which enables the in-place trick."],
 "example": "Input:  nums = [2, 5, 1, 3, 4, 7], n = 3\nOutput: [2, 3, 5, 4, 1, 7]",
 "example_note": "x = 2, 5, 1 and y = 3, 4, 7, interleaved.",
 "approaches": [
  {"tier": "Straightforward", "title": "Append pairs to a new array", "time": "O(n)", "space": "O(n)",
   "intuition": "for each i, append <code>nums[i]</code> then <code>nums[i + n]</code>.",
   "steps": ["Reserve 2n.", "Append x, then y, for each i."],
   "note": "What you'd write in production.",
   "code": """func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    var result: [Int] = []
    result.reserveCapacity(2 * n)
    for i in 0..<n {
        result.append(nums[i])
        result.append(nums[i + n])
    }
    return result
}"""},
  {"tier": "Swift one-liner", "title": "flatMap over the pairs", "time": "O(n)", "space": "O(n)",
   "intuition": "map each index to the pair <code>[x, y]</code> and flatten.",
   "steps": ["<code>(0..&lt;n).flatMap { [nums[$0], nums[$0 + n]] }</code>."],
   "note": "Short, but allocates a tiny array per pair.",
   "code": """func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    (0..<n).flatMap { [nums[$0], nums[$0 + n]] }
}"""},
  {"tier": "In place", "title": "Pack two values per slot", "time": "O(n)", "space": "O(1) extra",
   "intuition": "values are below 1024, so one Int can hold two of them. Store yᵢ in the high bits of slot i, then unpack from the back into slots 2i and 2i + 1.",
   "steps": ["<code>a[i] |= a[i + n] &lt;&lt; 10</code>.", "From i = n − 1 down: x = low 10 bits, y = high bits.", "<code>a[2i] = x</code>, <code>a[2i + 1] = y</code>."],
   "note": "Unpacking backwards never overwrites a slot that's still packed.",
   "code": """func shuffle(_ nums: [Int], _ n: Int) -> [Int] {
    var a = nums  // LeetCode passes nums by value
    for i in 0..<n {
        a[i] |= a[i + n] << 10  // y in high bits, x in low
    }
    for i in stride(from: n - 1, through: 0, by: -1) {
        let x = a[i] & 1023, y = a[i] >> 10
        a[2 * i] = x
        a[2 * i + 1] = y
    }
    return a
}""",
   "why": "<b>Why go backwards?</b> Slots 2i and 2i + 1 are at or after i, and every packed slot after i has already been unpacked. Going forwards would overwrite slot 1 (still packed) when writing yᵢ for i = 0."},
 ],
 "dry": {"intro": "nums = <code>[2, 5, 1, 3, 4, 7]</code>, n = 3 · approach 3 (packed value shown as x + y·1024)",
  "headers": ["Phase", "Action", "Array after"],
  "rows": [["Pack", "slots 0–2 take y in the high bits", "[2+3·1024, 5+4·1024, 1+7·1024, 3, 4, 7]"],
           ["i = 2", "a[4] = 1, a[5] = 7", "[…, …, 1+7·1024, 3, 1, 7]"],
           ["i = 1", "a[2] = 5, a[3] = 4", "[…, 5+4·1024, 5, 4, 1, 7]"],
           ["i = 0", "a[0] = 2, a[1] = 3", "[2, 3, 5, 4, 1, 7] ✓"]],
  "hit": 3, "mono": [2], "note": "Each unpack writes only slots whose packed value has already been read."},
 "side": [["Append pairs", "O(n)", "O(n)", "Default in real code"],
          ["flatMap", "O(n)", "O(n)", "Shortest Swift"],
          ["Bit packing", "O(n)", "O(1) extra", "The in-place follow-up"]],
 "trigger": "\"Rearrange in place\" with <b>small bounded values</b> → pack two values into one integer (also #1920).",
 "edges": "n = 1 · values must fit in 10 bits (≤ 1023) for this packing · LeetCode's nums isn't inout, so the in-place version works on a copy.",
 "related": "#1920 Build Array from Permutation (same packing trick) · #2149 Rearrange Array Elements by Sign · #1528 Shuffle String",
 "recall": "Result[2i] = nums[i], result[2i + 1] = nums[i + n]. In place: pack y into high bits, unpack from the back. O(n).",
},
# ───────────────────────── Remove Element
{
 "id": "remove-element", "lc": 27, "title": "Remove Element", "diff": "Easy",
 "tags": ["Read/write pointer", "Swap with end"], "tech": "Write pointer or swap with end",
 "problem": ["Remove every occurrence of <code>val</code> <b>in place</b> and return <b>k</b>, the number of values left. The first k slots must hold them; their order doesn't matter.",
             "Like clearing one colour of marbles out of a tray: either slide the keepers left, or drop a marble from the end into each gap."],
 "bullets": ["0 ≤ n ≤ 100; 0 ≤ nums[i], val ≤ 100.", "Order of the kept values may change."],
 "example": "Input:  nums = [3, 2, 2, 3], val = 3\nOutput: 2, nums = [2, 2, _, _]\n\nInput:  nums = [0,1,2,2,3,0,4,2], val = 2\nOutput: 5",
 "example_note": "Only the first k slots are checked.",
 "approaches": [
  {"title": "Filter, then copy back", "time": "O(n)", "space": "O(n)",
   "intuition": "build the kept values with <code>filter</code>, write them to the front, return their count.",
   "steps": ["<code>kept = nums.filter { $0 != val }</code>.", "Copy to the front."],
   "note": "Not in place.",
   "code": """func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    let kept = nums.filter { $0 != val }
    for (i, x) in kept.enumerated() { nums[i] = x }
    return kept.count
}"""},
  {"title": "Read/write pointer", "time": "O(n)", "space": "O(1)",
   "intuition": "copy every value that isn't <code>val</code> to <code>write</code>. Keeps the original order.",
   "steps": ["<code>nums[read] != val</code> → <code>nums[write] = nums[read]</code>.", "<code>write += 1</code>; return write."],
   "note": "Writes every kept value, even when val is rare.",
   "code": """func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    var write = 0
    for read in nums.indices where nums[read] != val {
        nums[write] = nums[read]
        write += 1
    }
    return write
}"""},
  {"title": "Swap with the end", "time": "O(n)", "space": "O(1)",
   "intuition": "when <code>nums[i] == val</code>, overwrite it with the last live value and shrink the array by one. Check index i again, because the value pulled in might also be <code>val</code>.",
   "steps": ["<code>nums[i] == val</code> → <code>nums[i] = nums[n - 1]</code>, n −= 1.", "Else i += 1.", "Return n."],
   "note": "Writes only as many times as val appears; order is not kept.",
   "code": """func removeElement(_ nums: inout [Int], _ val: Int) -> Int {
    var i = 0, n = nums.count
    while i < n {
        if nums[i] == val {
            nums[i] = nums[n - 1]  // pull in the last value
            n -= 1                 // re-check index i
        } else {
            i += 1
        }
    }
    return n
}""",
   "why": "<b>Swift detail:</b> <code>nums.removeAll { $0 == val }; return nums.count</code> also passes. It works in place in O(n), but it changes the array's count; mention that the judge only reads the first k slots."},
 ],
 "dry": {"intro": "nums = <code>[3, 2, 2, 3]</code>, val = 3 · approach 3",
  "headers": ["i", "nums[i]", "Action", "Live part", "n"],
  "rows": [["0","3","pull in last (3)","[3, 2, 2]","3"],["0","3","pull in last (2)","[2, 2]","2"],["0","2","keep → i = 1","[2, 2]","2"],["1","2","keep → i = 2 = n, stop","[2, 2]","2 ✓"]],
  "hit": 3, "mono": [3], "note": "Index 0 is checked twice in a row: the first pulled-in value was another 3."},
 "side": [["Filter + copy", "O(n)", "O(n)", "Opening answer only"],
          ["Read/write pointer", "O(n)", "O(1)", "Order must be kept"],
          ["Swap with end", "O(n)", "O(1)", "Order doesn't matter, val is rare"]],
 "trigger": "Remove items in place, <b>order kept</b> → read/write pointer. <b>Order free</b> → fill each gap from the end.",
 "edges": "Empty array → 0 · every value equals val → 0 · val not present → n · re-check index i after pulling in a value.",
 "related": "#26 Remove Duplicates from Sorted Array · #283 Move Zeroes · #80 Remove Duplicates II",
 "recall": "Ordered: copy non-val to write. Unordered: on val, nums[i] = nums[n − 1], n −= 1, re-check i. O(n), O(1).",
},
# ───────────────────────── Missing Ranges
{
 "id": "missing-ranges", "lc": 163, "title": "Missing Ranges", "diff": "Easy",
 "tags": ["Gaps", "Sentinels"], "tech": "Gaps with sentinels",
 "problem": ["<code>nums</code> is sorted, unique and inside <code>[lower, upper]</code>. Return the smallest sorted list of ranges <code>[a, b]</code> that covers every number in <code>[lower, upper]</code> missing from <code>nums</code>.",
             "Like listing the empty seats in a row: walk past the occupied seats and write down each block of empty ones between them."],
 "bullets": ["−10⁹ ≤ lower ≤ upper ≤ 10⁹; 0 ≤ n ≤ 100.", "LeetCode Premium. Older versions returned strings like \"4->49\"."],
 "example": "Input:  nums = [0, 1, 3, 50, 75], lower = 0, upper = 99\nOutput: [[2,2], [4,49], [51,74], [76,99]]\n\nInput:  nums = [-1], lower = -1, upper = -1\nOutput: []",
 "example_note": "Each gap between neighbours (and at the two ends) becomes one range.",
 "approaches": [
  {"title": "Walk every value", "time": "O(upper − lower)", "space": "O(n)",
   "intuition": "check every number from lower to upper against a Set, opening and closing ranges as you go.",
   "steps": ["Not present and no open range → open one.", "Present and a range is open → close it."],
   "note": "The range can hold 2 × 10⁹ numbers: far too slow.",
   "code": """func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    let present = Set(nums)
    var ranges: [[Int]] = []
    var start: Int?
    for v in lower...upper {
        if present.contains(v) {
            if let s = start { ranges.append([s, v - 1]) }
            start = nil
        } else if start == nil {
            start = v
        }
    }
    if let s = start { ranges.append([s, upper]) }
    return ranges
}"""},
  {"title": "Three cases: before, between, after", "time": "O(n)", "space": "O(1)",
   "intuition": "only the gaps matter: before the first value, between each pair of neighbours, and after the last value.",
   "steps": ["Empty nums → <code>[[lower, upper]]</code>.", "Gap of more than 1 between neighbours → one range.", "Check both ends separately."],
   "note": "Correct, but three places to get an off-by-one wrong.",
   "code": """func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    guard let first = nums.first, let last = nums.last else {
        return [[lower, upper]]
    }
    var ranges: [[Int]] = []
    if first > lower { ranges.append([lower, first - 1]) }
    for i in 1..<nums.count where nums[i] - nums[i - 1] > 1 {
        ranges.append([nums[i - 1] + 1, nums[i] - 1])
    }
    if last < upper { ranges.append([last + 1, upper]) }
    return ranges
}"""},
  {"title": "One loop with sentinels", "time": "O(n)", "space": "O(1)",
   "intuition": "pretend there is a value <code>lower − 1</code> before the array and <code>upper + 1</code> after it. Then every gap, including the ends, is a gap between neighbours.",
   "steps": ["<code>prev = lower - 1</code>.", "For each x, then <code>upper + 1</code>: <code>x - prev &gt; 1</code> → add <code>[prev + 1, x - 1]</code>.", "<code>prev = x</code>."],
   "note": "One rule handles all three cases.",
   "code": """func findMissingRanges(
    _ nums: [Int], _ lower: Int, _ upper: Int
) -> [[Int]] {
    var ranges: [[Int]] = []
    var prev = lower - 1  // sentinel before the range
    for i in 0...nums.count {
        let x = i < nums.count ? nums[i] : upper + 1  // after
        if x - prev > 1 { ranges.append([prev + 1, x - 1]) }
        prev = x
    }
    return ranges
}""",
   "why": "<b>Why is <code>upper + 1</code> safe?</b> Swift's Int is 64-bit, and upper ≤ 10⁹. In a language with 32-bit ints, <code>upper + 1</code> could overflow at 2³¹ − 1, which is a classic follow-up."},
 ],
 "dry": {"intro": "nums = <code>[0, 1, 3, 50, 75]</code>, lower = 0, upper = 99 · approach 3",
  "headers": ["x", "prev", "x − prev", "Range added"],
  "rows": [["0","−1","1","—"],["1","0","1","—"],["3","1","2","[2, 2]"],["50","3","47","[4, 49]"],["75","50","25","[51, 74]"],["100 (sentinel)","75","25","[76, 99] ✓"]],
  "hit": 5, "note": "The sentinel 100 = upper + 1 produces the last range with no special case."},
 "side": [["Walk every value", "O(upper − lower)", "O(n)", "Never: range can be 2 × 10⁹"],
          ["Three cases", "O(n)", "O(1)", "Explicit and fine"],
          ["Sentinels", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Gaps around a sorted list with <b>boundaries</b> → add <b>sentinels</b> so the ends behave like the middle.",
 "edges": "Empty nums → [[lower, upper]] · nums covers everything → [] · lower == upper · a gap of exactly one number ([2, 2]).",
 "related": "#228 Summary Ranges · #57 Insert Interval · #352 Data Stream as Disjoint Intervals",
 "recall": "prev = lower − 1; for each x then upper + 1: if x − prev > 1, add [prev + 1, x − 1]; prev = x. O(n), O(1).",
},
# ───────────────────────── Majority Element II
{
 "id": "majority-element-ii", "lc": 229, "title": "Majority Element II", "diff": "Medium",
 "tags": ["Boyer–Moore ×2", "Verify pass"], "tech": "Two-candidate voting",
 "problem": ["Return <b>every</b> value that appears <b>more than n / 3 times</b>. There can be at most two.",
             "Like an election where three different votes cancel each other out: anyone with over a third of the votes survives the cancelling."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; −10⁹ ≤ nums[i] ≤ 10⁹.", "Follow-up: O(n) time and O(1) space."],
 "example": "Input:  [3, 2, 3]\nOutput: [3]\n\nInput:  [1, 2]\nOutput: [1, 2]",
 "example_note": "n / 3 rounds down: with n = 2, appearing once is already more than 0.",
 "approaches": [
  {"title": "Count each distinct value", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each value not yet reported, count it with a full scan.",
   "steps": ["Skip values already in the result.", "Count; more than n / 3 → add."],
   "note": "Quadratic.",
   "code": """func majorityElement(_ nums: [Int]) -> [Int] {
    var result: [Int] = []
    for x in nums where !result.contains(x) {
        let count = nums.reduce(0) { $0 + ($1 == x ? 1 : 0) }
        if count > nums.count / 3 { result.append(x) }
    }
    return result
}"""},
  {"title": "Frequency map", "time": "O(n)", "space": "O(n)",
   "intuition": "count everything in a dictionary, then keep the keys above n / 3.",
   "steps": ["<code>freq[x, default: 0] += 1</code>.", "Filter counts &gt; n / 3."],
   "note": "Linear, but up to n distinct keys.",
   "code": """func majorityElement(_ nums: [Int]) -> [Int] {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.filter { $0.value > nums.count / 3 }
        .map(\\.key)
}"""},
  {"title": "Two candidates, then verify", "time": "O(n)", "space": "O(1)",
   "intuition": "keep two candidates with counts. A value different from both cancels one vote from each. Survivors are the only possible answers, so a second pass confirms them.",
   "steps": ["Matches a candidate → its count + 1.", "A count is 0 → adopt x there.", "Else → both counts − 1; then verify both."],
   "note": "Starting the candidates at different values (0 and 1) keeps them distinct.",
   "code": """func majorityElement(_ nums: [Int]) -> [Int] {
    var c1 = 0, c2 = 1, n1 = 0, n2 = 0  // c1 != c2
    for x in nums {
        if x == c1 { n1 += 1 }
        else if x == c2 { n2 += 1 }
        else if n1 == 0 { c1 = x; n1 = 1 }
        else if n2 == 0 { c2 = x; n2 = 1 }
        else { n1 -= 1; n2 -= 1 }  // cancel a triple
    }
    return [c1, c2].filter { c in
        nums.reduce(0) { $0 + ($1 == c ? 1 : 0) } > nums.count / 3
    }
}""",
   "why": "<b>Why verify?</b> The first pass only guarantees that a real answer survives as a candidate; a survivor can still be fake ([1, 2, 3] leaves two candidates, neither valid). Each cancel removes three different votes, and a value with over n / 3 votes can't lose them all."},
 ],
 "dry": {"intro": "nums = <code>[3, 2, 3]</code> · approach 3 (start: c1 = 0, c2 = 1)",
  "headers": ["x", "Branch", "c1 / n1", "c2 / n2"],
  "rows": [["3","adopt as c1","3 / 1","1 / 0"],["2","adopt as c2","3 / 1","2 / 1"],["3","x == c1","3 / 2","2 / 1"],["verify","3 appears 2 times &gt; 1; 2 appears 1 time","—","→ [3] ✓"]],
  "hit": 3, "mono": [2, 3], "note": "Candidate 2 survives the first pass but fails verification."},
 "side": [["Count each value", "O(n²)", "O(1)", "Opening answer only"],
          ["Frequency map", "O(n)", "O(n)", "Simple and linear"],
          ["Two-candidate voting", "O(n)", "O(1)", "The follow-up answer"]],
 "trigger": "\"More than n / k times\" → at most k − 1 answers; keep <b>k − 1 candidates</b> with counts, cancel k distinct votes at a time, then verify.",
 "edges": "n = 1 → that value · [1, 2] → both · all values equal · candidates must stay distinct (check <code>x == c2</code> before adopting into c1).",
 "related": "#169 Majority Element · #1150 Check If a Number Is Majority Element in a Sorted Array · #2404 Most Frequent Even Element",
 "recall": "Two candidates + counts. Match → +1; empty slot → adopt; else both −1. Then count both again and keep those above n / 3. O(n), O(1).",
},
# ───────────────────────── Remove Duplicates from Sorted Array II
{
 "id": "remove-duplicates-ii", "lc": 80, "title": "Remove Duplicates from Sorted Array II", "diff": "Medium",
 "tags": ["Read/write pointer", "At most k"], "tech": "Compare with nums[write − 2]",
 "problem": ["<code>nums</code> is sorted. Keep each value <b>at most twice</b>, in order, at the front, and return how many values were kept.",
             "Like a guest list that allows each family at most two tickets: copy a name only if the list doesn't already end with two of it."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; sorted non-decreasing.", "In place, O(1) extra space."],
 "example": "Input:  [1, 1, 1, 2, 2, 3]\nOutput: 5, nums = [1, 1, 2, 2, 3, _]\n\nInput:  [0,0,1,1,1,1,2,3,3]\nOutput: 7",
 "example_note": "The third 1 is dropped; everything else stays.",
 "approaches": [
  {"title": "Measure each run, rebuild", "time": "O(n)", "space": "O(n)",
   "intuition": "find each run of equal values and keep <code>min(2, run length)</code> copies in a new array.",
   "steps": ["Find the run <code>i..&lt;j</code>.", "Append min(2, j − i) copies.", "Copy back."],
   "note": "Clear, but not in place.",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    var kept: [Int] = []
    var i = 0
    while i < nums.count {
        var j = i
        while j < nums.count && nums[j] == nums[i] { j += 1 }
        kept += Array(repeating: nums[i], count: min(2, j - i))
        i = j
    }
    for (k, x) in kept.enumerated() { nums[k] = x }
    return kept.count
}"""},
  {"title": "Write pointer + run counter", "time": "O(n)", "space": "O(1)",
   "intuition": "track how long the current run is. Copy a value forward only while its run is at most 2.",
   "steps": ["Same as previous → run += 1; else run = 1.", "<code>run &lt;= 2</code> → write it."],
   "note": "Works, but needs the extra counter.",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 0, run = 0
    for read in nums.indices {
        let same = read > 0 && nums[read] == nums[read - 1]
        run = same ? run + 1 : 1
        if run <= 2 {
            nums[write] = nums[read]
            write += 1
        }
    }
    return write
}"""},
  {"title": "Compare with nums[write − 2]", "time": "O(n)", "space": "O(1)",
   "intuition": "the array is sorted, so if the new value equals the value two slots back in the kept part, there are already two copies. Otherwise keep it.",
   "steps": ["<code>write &lt; 2</code> → always keep.", "<code>nums[read] != nums[write - 2]</code> → keep.", "Return <code>write</code>."],
   "note": "Change the 2 to k for \"at most k copies\".",
   "code": """func removeDuplicates(_ nums: inout [Int]) -> Int {
    var write = 0
    for read in nums.indices
    where write < 2 || nums[read] != nums[write - 2] {
        nums[write] = nums[read]
        write += 1
    }
    return write
}""",
   "why": "<b>Swift trap:</b> writing <code>for x in nums</code> and assigning <code>nums[write] = x</code> inside the loop makes the loop hold its own reference to the buffer, so the first write triggers a <b>full copy-on-write</b>: O(n) extra memory. Loop over <code>nums.indices</code> instead."},
 ],
 "dry": {"intro": "nums = <code>[1, 1, 1, 2, 2, 3]</code> · approach 3",
  "headers": ["read", "nums[read]", "nums[write − 2]", "Action", "write after"],
  "rows": [["0","1","— (write &lt; 2)","keep","1"],["1","1","— (write &lt; 2)","keep","2"],["2","1","1","skip","2"],["3","2","1","keep → nums[2] = 2","3"],["4","2","1","keep → nums[3] = 2","4"],["5","3","2","keep → nums[4] = 3","5 ✓"]],
  "hit": 5, "note": "At read = 4, nums[write − 2] is nums[2], which was just overwritten with 2... wait, write is 3 there, so it compares with nums[1] = 1 and keeps the second 2."},
 "side": [["Measure runs, rebuild", "O(n)", "O(n)", "Opening answer"],
          ["Run counter", "O(n)", "O(1)", "Works for any k too"],
          ["Compare with write − 2", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Sorted + in place + <b>at most k copies</b> → compare with <code>nums[write - k]</code>.",
 "edges": "n ≤ 2 → n · all values equal → 2 · iterate <code>indices</code>, not values, to avoid a copy-on-write.",
 "related": "#26 Remove Duplicates from Sorted Array · #27 Remove Element · #283 Move Zeroes",
 "recall": "Keep nums[read] if write < 2 or it differs from nums[write − 2]; copy it to write. O(n), O(1). k copies → write − k.",
},
# ───────────────────────── Next Permutation
{
 "id": "next-permutation", "lc": 31, "title": "Next Permutation", "diff": "Medium",
 "tags": ["Pivot + reverse", "In place"], "tech": "Pivot, swap, reverse suffix",
 "problem": ["Rearrange <code>nums</code> into the <b>next larger</b> permutation in dictionary order. If it's already the largest, wrap around to the smallest (sorted ascending). Do it in place.",
             "Like a car's odometer: find the rightmost digit that can still go up, bump it to the next bigger digit on its right, and reset everything after it to the lowest order."],
 "bullets": ["1 ≤ n ≤ 100; 0 ≤ nums[i] ≤ 100.", "Duplicates allowed; O(1) extra space."],
 "example": "Input:  [1, 2, 3]  → [1, 3, 2]\nInput:  [3, 2, 1]  → [1, 2, 3]\nInput:  [1, 3, 5, 4, 2] → [1, 4, 2, 3, 5]",
 "example_note": "[3, 2, 1] is the largest order, so it wraps around.",
 "approaches": [
  {"title": "List every permutation", "time": "O(n!·n)", "space": "O(n!·n)",
   "intuition": "generate all distinct permutations, sort them, and take the one after the current.",
   "steps": ["Generate permutations.", "Deduplicate and sort.", "Take the next one, wrapping around."],
   "note": "10! is already 3.6 million arrays.",
   "code": """func nextPermutation(_ nums: inout [Int]) {
    var all = Set<[Int]>()
    func permute(_ cur: [Int], _ rest: [Int]) {
        if rest.isEmpty { all.insert(cur); return }
        for i in rest.indices {
            var r = rest
            let x = r.remove(at: i)
            permute(cur + [x], r)
        }
    }
    permute([], nums)
    let sorted = all.sorted { $0.lexicographicallyPrecedes($1) }
    let i = sorted.firstIndex(of: nums)!
    nums = sorted[(i + 1) % sorted.count]
}"""},
  {"title": "Pivot, swap, sort the suffix", "time": "O(n log n)", "space": "O(1)",
   "intuition": "find the rightmost <b>pivot</b> <code>nums[i] &lt; nums[i + 1]</code>. Swap it with the smallest larger value to its right, then make the suffix as small as possible by sorting it.",
   "steps": ["Scan from the right for the pivot.", "Swap with the rightmost value &gt; pivot.", "Sort <code>nums[(i + 1)...]</code>."],
   "note": "No pivot (i = −1) → the whole array is sorted.",
   "code": """func nextPermutation(_ nums: inout [Int]) {
    var i = nums.count - 2
    while i >= 0 && nums[i] >= nums[i + 1] { i -= 1 }
    if i >= 0 {
        var j = nums.count - 1
        while nums[j] <= nums[i] { j -= 1 }
        nums.swapAt(i, j)
    }
    nums[(i + 1)...].sort()
}"""},
  {"title": "Pivot, swap, reverse the suffix", "time": "O(n)", "space": "O(1)",
   "intuition": "the suffix after the pivot is non-increasing, and stays so after the swap. Reversing it is the same as sorting it, in O(n).",
   "steps": ["Pivot from the right.", "Swap with the rightmost value &gt; pivot.", "Reverse <code>nums[(i + 1)...]</code>."],
   "note": "Each step is one linear scan.",
   "code": """func nextPermutation(_ nums: inout [Int]) {
    var i = nums.count - 2
    while i >= 0 && nums[i] >= nums[i + 1] { i -= 1 }
    if i >= 0 {
        var j = nums.count - 1
        while nums[j] <= nums[i] { j -= 1 }
        nums.swapAt(i, j)
    }
    nums[(i + 1)...].reverse()  // descending → ascending
}""",
   "why": "<b>Why <code>&gt;=</code> and <code>&lt;=</code>?</b> They skip equal values, so duplicates work: [1, 1, 5] → [1, 5, 1]. Swapping with the <i>rightmost</i> larger value keeps the suffix non-increasing, which is what makes the reverse correct."},
 ],
 "dry": {"intro": "nums = <code>[1, 3, 5, 4, 2]</code> · approach 3 · amber = pivot, blue = swap partner, green = suffix",
  "headers": ["Step", "Action", "Array after"],
  "rows": [["1", "from the right: 4 ≥ 2, 5 ≥ 4, then 3 &lt; 5 → pivot i = 1", mini([1,3,5,4,2], ["","piv",S,S,S])],
           ["2", "rightmost value &gt; 3 is 4 (j = 3) → swap", mini([1,4,5,3,2], ["","piv",S,"cur",S])],
           ["3", "reverse the suffix [5, 3, 2] → [2, 3, 5]", mini([1,4,2,3,5], ["","",S,S,S]) + " ✓"]],
  "hit": 2, "legend": [("piv", "Pivot"), ("cur", "Swap partner"), ("set", "Suffix")], "mono": [9], "note": "Bumping 3 to 4 makes the number bigger; the smallest suffix after it gives the very next permutation."},
 "side": [["All permutations", "O(n!·n)", "O(n!·n)", "Never"],
          ["Pivot + sort suffix", "O(n log n)", "O(1)", "If you forget the reverse trick"],
          ["Pivot + reverse suffix", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Next larger arrangement / number with the same digits\" → <b>pivot from the right, swap with the next bigger, reverse the tail</b>.",
 "edges": "Largest permutation → wraps to sorted (pivot i = −1) · duplicates need ≥ and ≤ · n = 1 → unchanged.",
 "related": "#46 Permutations · #556 Next Greater Element III · #60 Permutation Sequence · #47 Permutations II",
 "recall": "Pivot: rightmost i with nums[i] < nums[i + 1]. Swap with the rightmost larger value. Reverse everything after i. O(n), O(1).",
},
]
