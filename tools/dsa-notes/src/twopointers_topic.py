# Topic 04 · Two Pointers (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# Reuses tested problems from the earlier Two Pointers / Strings / Arrays modules.
import twopointers, strings, arrays

import arrays_extra, strings_extra
_BY_ID = {p["id"]: p for p in arrays_extra.NEW + strings_extra.NEW}
_BY_ID.update({p["id"]: p for m in (twopointers, strings, arrays) for p in m.PROBLEMS})

VALID_TRIANGLE = {
 "id": "valid-triangle-number", "lc": 611, "title": "Valid Triangle Number", "diff": "Medium",
 "tags": ["Sort + two pointers", "Count in bulk"], "tech": "Fix the longest side, count pairs",
 "problem": ["Count the triplets in <code>nums</code> that can be the side lengths of a triangle (the same value at different indices counts separately).",
             "Three sticks make a triangle when the two shorter ones together are longer than the longest. Sort the sticks, pick the longest, then count short pairs in bulk."],
 "bullets": ["1 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 1000.", "Once sorted, a ≤ b ≤ c only needs a + b &gt; c."],
 "example": "Input:  [2, 2, 3, 4]\nOutput: 3   (2,3,4) (2,3,4) (2,2,3)\n\nInput:  [4, 2, 3, 4]\nOutput: 4",
 "example_note": "The two 2s make two different (2, 3, 4) triangles.",
 "approaches": [
  {"title": "Check every triple", "time": "O(n³)", "space": "O(1)",
   "intuition": "sort, then test a[i] + a[j] &gt; a[k] for every i &lt; j &lt; k. Sorting makes the other two inequalities automatic.",
   "steps": ["Sort.", "Three loops; count when a[i] + a[j] &gt; a[k]."],
   "note": "1.7 × 10⁸ triples at n = 1000.",
   "code": """func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted(), n = a.count
    var count = 0
    for i in 0..<n {
        for j in (i + 1)..<n {
            for k in (j + 1)..<n where a[i] + a[j] > a[k] {
                count += 1
            }
        }
    }
    return count
}"""},
  {"title": "Fix two sides, binary search the third", "time": "O(n² log n)", "space": "O(1)",
   "intuition": "for a pair (i, j), every k after j with a[k] &lt; a[i] + a[j] works, and those form a prefix. Binary search where that prefix ends.",
   "steps": ["Find the first k &gt; j with a[k] ≥ a[i] + a[j].", "Add k − (j + 1)."],
   "note": "Counts many triangles per search.",
   "code": """func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted(), n = a.count
    var count = 0
    for i in 0..<n {
        for j in (i + 1)..<n {
            var lo = j + 1, hi = n  // first a[k] >= a[i] + a[j]
            while lo < hi {
                let mid = (lo + hi) / 2
                if a[mid] < a[i] + a[j] { lo = mid + 1 }
                else { hi = mid }
            }
            count += lo - (j + 1)
        }
    }
    return count
}"""},
  {"title": "Fix the longest side, two pointers", "time": "O(n²)", "space": "O(1)",
   "intuition": "fix k as the longest side. With l = 0 and r = k − 1: if a[l] + a[r] &gt; a[k], then every l' between l and r also works with r, so add r − l at once and move r. Otherwise l is too short: move it.",
   "steps": ["For k from the end down to 2.", "a[l] + a[r] &gt; a[k] → count += r − l; r −= 1.", "Else l += 1."],
   "note": "Each k costs one linear sweep.",
   "code": """func triangleNumber(_ nums: [Int]) -> Int {
    let a = nums.sorted()
    var count = 0
    for k in stride(from: a.count - 1, through: 2, by: -1) {
        var l = 0, r = k - 1
        while l < r {
            if a[l] + a[r] > a[k] {
                count += r - l  // every l...r-1 pairs with r
                r -= 1
            } else {
                l += 1
            }
        }
    }
    return count
}""",
   "why": "<b>Why fix the largest, not the smallest?</b> With the largest fixed, a + b &gt; c is the only condition, and moving l up or r down changes the sum in one direction only. That's what makes the bulk count r − l correct."},
 ],
 "dry": {"intro": "sorted a = <code>[2, 2, 3, 4]</code> · approach 3",
  "headers": ["k (a[k])", "l, r", "a[l] + a[r]", "Added", "Total"],
  "rows": [["3 (4)","0, 2","2 + 3 = 5 &gt; 4","r − l = 2","2"],["3 (4)","0, 1","2 + 2 = 4, not &gt; 4","0 → l += 1","2"],["2 (3)","0, 1","2 + 2 = 4 &gt; 3","1","3 ✓"]],
  "hit": 2, "note": "The first row counts both (2, 3, 4) triangles at once."},
 "side": [["Every triple", "O(n³)", "O(1)", "Opening answer"],
          ["Binary search third", "O(n² log n)", "O(1)", "Bridge"],
          ["Two pointers", "O(n²)", "O(1)", "Default answer"]],
 "trigger": "Count triplets with an <b>inequality</b> on sorted data → fix the largest, two pointers below it, add <b>r − l</b> in bulk.",
 "edges": "Zeros (never part of a triangle) · fewer than 3 values → 0 · duplicates count separately · a + b = c is not a triangle.",
 "related": "#15 3Sum · #259 3Sum Smaller · #16 3Sum Closest",
 "recall": "Sort; for each k from the end: l = 0, r = k − 1; if a[l] + a[r] > a[k] add r − l and r−−, else l++. O(n²).",
}

SORT_COLORS = {
 "id": "sort-colors", "lc": 75, "title": "Sort Colors", "diff": "Medium",
 "tags": ["Dutch national flag", "Three pointers"], "tech": "low / mid / high partition",
 "problem": ["<code>nums</code> holds only 0, 1 and 2 (red, white, blue). Sort it <b>in place</b>, without the library sort, ideally in one pass.",
             "Like sorting a queue of red, white and blue cards: reds go to the front, blues to the back, and whites end up in the middle by themselves."],
 "bullets": ["1 ≤ n ≤ 300; nums[i] ∈ {0, 1, 2}.", "Follow-up: one pass, O(1) extra space."],
 "example": "Input:  [2, 0, 2, 1, 1, 0]\nOutput: [0, 0, 1, 1, 2, 2]\n\nInput:  [2, 0, 1]\nOutput: [0, 1, 2]",
 "example_note": "Only three distinct values, so counting or partitioning beats comparison sorting.",
 "approaches": [
  {"title": "Library sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "just sort. It works, but it's exactly what the problem asks you not to do.",
   "steps": ["<code>nums.sort()</code>."],
   "note": "Ignores that there are only three values.",
   "code": """func sortColors(_ nums: inout [Int]) {
    nums.sort()
}"""},
  {"title": "Count, then overwrite", "time": "O(n)", "space": "O(1)",
   "intuition": "count the 0s, 1s and 2s in one pass, then write that many of each in a second pass.",
   "steps": ["count[v] += 1.", "Rewrite the array: count[0] zeros, then ones, then twos."],
   "note": "Two passes; fine unless one pass is required.",
   "code": """func sortColors(_ nums: inout [Int]) {
    var count = [0, 0, 0]
    for x in nums { count[x] += 1 }
    var i = 0
    for v in 0...2 {
        for _ in 0..<count[v] {
            nums[i] = v
            i += 1
        }
    }
}"""},
  {"title": "Dutch national flag: low, mid, high", "time": "O(n)", "space": "O(1)",
   "intuition": "keep three regions: [0, low) are 0s, [low, mid) are 1s, (high, end] are 2s, and [mid, high] is unknown. Look at nums[mid]: a 0 swaps to low, a 2 swaps to high, a 1 stays.",
   "steps": ["0 → swap with low; low += 1, mid += 1.", "1 → mid += 1.", "2 → swap with high; high −= 1 (don't move mid)."],
   "note": "One pass, every element looked at once or twice.",
   "code": """func sortColors(_ nums: inout [Int]) {
    var low = 0, mid = 0, high = nums.count - 1
    while mid <= high {
        switch nums[mid] {
        case 0:
            nums.swapAt(low, mid)
            low += 1; mid += 1
        case 1:
            mid += 1
        default:  // 2
            nums.swapAt(mid, high)
            high -= 1  // the swapped-in value is unchecked
        }
    }
}""",
   "why": "<b>Why mid stays after swapping a 2?</b> The value that came from high hasn't been looked at yet. After swapping a 0, the value from low is already known to be a 1 (or it's mid itself), so mid can move on."},
 ],
 "dry": {"intro": "nums = <code>[2, 0, 2, 1, 1, 0]</code> · approach 3",
  "headers": ["low, mid, high", "nums[mid]", "Action", "nums after"],
  "rows": [["0, 0, 5","2","swap mid ↔ high; high = 4","[0, 0, 2, 1, 1, 2]"],["0, 0, 4","0","swap low ↔ mid; both + 1","[0, 0, 2, 1, 1, 2]"],["1, 1, 4","0","swap; both + 1","[0, 0, 2, 1, 1, 2]"],["2, 2, 4","2","swap mid ↔ high; high = 3","[0, 0, 1, 1, 2, 2]"],["2, 2, 3","1","mid = 3","same"],["2, 3, 3","1","mid = 4 &gt; high → done","[0, 0, 1, 1, 2, 2] ✓"]],
  "hit": 5, "mono": [0, 3], "note": "Row 1 shows why mid stays: the 0 swapped in from the end is checked on the next step."},
 "side": [["Library sort", "O(n log n)", "O(n)", "Not allowed here"],
          ["Count + overwrite", "O(n)", "O(1)", "Two passes are fine"],
          ["Dutch national flag", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Partition into <b>three groups</b> in one pass → low / mid / high pointers (Dijkstra's Dutch national flag).",
 "edges": "All one colour · already sorted · reversed · n = 1 · don't advance mid after swapping with high.",
 "related": "#283 Move Zeroes · #905 Sort Array By Parity · #2161 Partition Array According to Given Pivot",
 "recall": "low = mid = 0, high = n − 1. While mid ≤ high: 0 → swap low, both ++; 1 → mid++; 2 → swap high, high−−.",
}
_BY_ID.update({p["id"]: p for p in (VALID_TRIANGLE, SORT_COLORS)})

TOPIC = {
    "num": "04",
    "name": "Two Pointers",
    "slug": "twopointers",  # keeps the old Two Pointers checkbox progress
    "lead": "Two indices walk the data so each step rules out many candidates at once, turning O(n²) pair checks into O(n) scans. For every move, be ready to say why it can't skip the answer.",
    "subtopics": [
        {"name": "Converging (Opposite Ends)",
         "spot": "sorted (or sortable) input, pairs or triplets against a target, or two ends that bound the answer.",
         "move": "l at the start, r at the end; each step drops one end because it can't be part of a better answer.",
         "template": """var l = 0, r = a.count - 1
while l < r {
    let sum = a[l] + a[r]
    if sum == target { return [l, r] }
    if sum < target { l += 1 } else { r -= 1 }
}""",
         "ids": ["reverse-string", "valid-palindrome", "valid-palindrome-ii", "squares-sorted", "two-sum-ii",
                 "container-most-water", "3sum", "4sum", "boats-save-people", "valid-triangle-number",
                 "trapping-rain-water"]},
        {"name": "Read/Write (In-place Partitioning)",
         "spot": "compact, filter or partition an array in place.",
         "move": "read scans everything; write marks where the next kept element goes. Everything before write is final.",
         "template": """var write = 0
for read in a.indices where keep(a[read]) {
    a[write] = a[read]
    write += 1
}
return write  // new length""",
         "ids": ["move-zeroes", "remove-element", "remove-duplicates", "remove-duplicates-ii",
                 "string-compression", "sort-colors"]},
        {"name": "Two Sequences (Parallel Pointers)",
         "spot": "two arrays or strings walked together: merging, matching, comparing.",
         "move": "one index per sequence; advance the one the comparison says, then handle what's left over.",
         "template": """var i = 0, j = 0
while i < a.count && j < b.count {
    if a[i] == b[j] { i += 1 }  // matched
    j += 1
}
return i == a.count  // a is in b, in order""",
         "ids": ["merge-sorted-array", "merge-strings-alternately", "is-subsequence",
                 "valid-word-abbreviation", "backspace-compare"]},
        {"name": "Expand from Center",
         "spot": "palindromes, or any span that's symmetric around a middle.",
         "move": "from each of the 2n − 1 centers, move l left and r right while the ends match.",
         "template": """var l = c, r = c  // or c, c + 1
while l >= 0 && r < n && s[l] == s[r] {
    l -= 1; r += 1
}
// the palindrome is l + 1 ..< r""",
         "ids": ["longest-palindromic-substring"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
