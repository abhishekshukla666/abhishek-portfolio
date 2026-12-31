# Topic 20 · Intervals (AlgoMaster AM-600, sub-topic layout). 15 problems.
# Tested in /home/claude/tests/iv_ports.py. Heap<T> is the struct from topic 19.

SUMMARY_RANGES = {
 "id": "summary-ranges", "lc": 228, "title": "Summary Ranges", "diff": "Easy",
 "tags": ["Runs", "Two pointers"], "tech": "A run ends where the next number isn't +1",
 "problem": ["nums is sorted and has no duplicates. Return the smallest list of ranges that covers every number exactly: \"a->b\" for a run a…b, or \"a\" for a single number.",
             "Walk the numbers and break wherever the next one isn't exactly one more. Each piece between breaks becomes one range."],
 "bullets": ["0 ≤ n ≤ 20; values fit in 32 bits (Swift's Int is 64-bit, so + 1 can't overflow)."],
 "example": "[0, 1, 2, 4, 5, 7]\n→ [\"0->2\", \"4->5\", \"7\"]\n[0, 2, 3, 4, 6, 8, 9]\n→ [\"0\", \"2->4\", \"6\", \"8->9\"]",
 "example_note": "An empty array gives an empty list.",
 "approaches": [
  {"title": "Extend the last run or start a new one", "time": "O(n)", "space": "O(n)",
   "intuition": "keep runs as (start, end). If x continues the last run, extend it; otherwise open a new run. Format at the end.",
   "steps": ["last.end + 1 == x → last.end = x.", "Else append (x, x).", "Map: start == end ? \"a\" : \"a->b\"."],
   "note": "Separates finding the runs from formatting them.",
   "code": """func summaryRanges(_ nums: [Int]) -> [String] {
    var runs: [(start: Int, end: Int)] = []
    for x in nums {
        if let last = runs.last, last.end + 1 == x {
            runs[runs.count - 1].end = x  // extend the run
        } else {
            runs.append((x, x))
        }
    }
    return runs.map {
        $0.start == $0.end ? "\\($0.start)" : "\\($0.start)->\\($0.end)"
    }
}"""},
  {"title": "Two pointers over each run", "time": "O(n)", "space": "O(1) extra",
   "intuition": "i marks a run's start; move j while the next number is nums[j] + 1. Emit, then jump i past the run.",
   "steps": ["j = i; while nums[j + 1] == nums[j] + 1: j += 1.", "Emit nums[i] or nums[i]->nums[j].", "i = j + 1."],
   "note": "The same work, written as a scan; no tuple array.",
   "code": """func summaryRanges(_ nums: [Int]) -> [String] {
    var out: [String] = [], i = 0
    while i < nums.count {
        var j = i
        while j + 1 < nums.count && nums[j + 1] == nums[j] + 1 {
            j += 1
        }
        out.append(i == j ? "\\(nums[i])" : "\\(nums[i])->\\(nums[j])")
        i = j + 1
    }
    return out
}"""},
 ],
 "dry": {"intro": "[0, 1, 2, 4, 5, 7] · approach 2",
  "headers": ["i", "j stops at", "Emit"],
  "rows": [["0","2","0->2"],["3","4","4->5"],["5","5","7 ✓"]],
  "hit": 2, "mono": [2]},
 "side": [["Runs as tuples", "O(n)", "O(n)", "Easy to extend"],
          ["Two pointers", "O(n)", "O(1) extra", "Default answer"]],
 "trigger": "Compress a sorted list into consecutive blocks → scan for <b>breaks</b> (next ≠ current + 1).",
 "edges": "Empty input · one number · negative numbers · Int32 extremes.",
 "related": "#163 Missing Ranges · #352 Data Stream as Disjoint Intervals · #56 Merge Intervals",
 "recall": "i = start; j runs while next = +1; emit \"a\" or \"a->b\"; i = j + 1.",
}

MEETING_ROOMS = {
 "id": "meeting-rooms", "lc": 252, "title": "Meeting Rooms", "diff": "Easy",
 "tags": ["Sorting", "Overlap check", "Premium"], "tech": "Sorted by start, only neighbours can clash",
 "problem": ["Given meeting times [start, end), can one person attend all of them? A meeting ending at 10 and another starting at 10 don't clash.",
             "Once meetings are sorted by start time, if any two overlap then some meeting overlaps the one just before it. So one pass over neighbours is enough."],
 "bullets": ["0 ≤ n ≤ 10⁴; 0 ≤ start &lt; end ≤ 10⁶.", "LeetCode Premium problem."],
 "example": "[[0, 30], [5, 10], [15, 20]] → false\n[[7, 10], [2, 4]] → true",
 "example_note": "[5, 10] starts before [0, 30] ends.",
 "approaches": [
  {"title": "Check every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "two meetings overlap when each starts before the other ends.",
   "steps": ["For every pair a, b: a.start &lt; b.end and b.start &lt; a.end → false.", "No clash → true."],
   "note": "The overlap test itself is worth memorising.",
   "code": """func canAttendMeetings(_ intervals: [[Int]]) -> Bool {
    for i in intervals.indices {
        for j in intervals.indices where j > i {
            let a = intervals[i], b = intervals[j]
            if a[0] < b[1] && b[0] < a[1] { return false }  // overlap
        }
    }
    return true
}"""},
  {"title": "Sort by start, compare neighbours", "time": "O(n log n)", "space": "O(n)",
   "intuition": "after sorting, a clash means some meeting starts before the previous one ends.",
   "steps": ["Sort by start.", "Any s[i].start &lt; s[i − 1].end → false.", "Else true."],
   "note": "Space is for the sorted copy.",
   "code": """func canAttendMeetings(_ intervals: [[Int]]) -> Bool {
    let s = intervals.sorted { $0[0] < $1[0] }
    for i in s.indices.dropFirst() where s[i][0] < s[i - 1][1] {
        return false  // starts before the previous one ends
    }
    return true
}"""},
 ],
 "dry": {"intro": "[[0, 30], [5, 10], [15, 20]] · approach 2",
  "headers": ["i", "s[i]", "Previous end", "Clash?"],
  "rows": [["1","[5, 10]","30","5 &lt; 30 → false ✓"]],
  "hit": 0, "note": "Sorted order is [0, 30], [5, 10], [15, 20]; the first comparison already fails."},
 "side": [["All pairs", "O(n²)", "O(1)", "Tiny inputs"],
          ["Sort + neighbours", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "\"Does anything overlap?\" → <b>sort by start</b> and compare each interval with the previous one.",
 "edges": "Empty list → true · touching meetings are fine · one meeting.",
 "related": "#253 Meeting Rooms II · #56 Merge Intervals · #435 Non-overlapping Intervals",
 "recall": "sort by start; any start &lt; previous end → false.",
}

MERGE_INTERVALS = {
 "id": "merge-intervals", "lc": 56, "title": "Merge Intervals", "diff": "Medium",
 "tags": ["Sorting", "Sweep"], "tech": "Sort by start; extend the last block or start a new one",
 "problem": ["Merge all overlapping intervals and return the non-overlapping intervals that cover the same points. Touching intervals like [1, 4] and [4, 5] merge.",
             "Sorted by start, an interval either overlaps the block you're building (its start ≤ the block's end) or begins a new block. Nothing later can reach back into a closed block."],
 "bullets": ["1 ≤ n ≤ 10⁴; 0 ≤ start ≤ end ≤ 10⁴."],
 "example": "[[1, 3], [2, 6], [8, 10], [15, 18]]\n→ [[1, 6], [8, 10], [15, 18]]\n[[1, 4], [4, 5]] → [[1, 5]]",
 "example_note": "[1, 3] and [2, 6] overlap, so they become [1, 6].",
 "approaches": [
  {"title": "Absorb overlapping blocks as you go", "time": "O(n²)", "space": "O(n)",
   "intuition": "keep a list of disjoint blocks. Each new interval swallows every block it overlaps, growing as it goes, and is then added.",
   "steps": ["cur = interval.", "For each block: overlap → cur = union; drop the block.", "Append cur; sort at the end."],
   "note": "One pass suffices: a union of overlapping intervals is a single interval.",
   "code": """func merge(_ intervals: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in intervals {
        var cur = iv
        out = out.filter { o in  // absorb every block it touches
            guard o[0] <= cur[1] && cur[0] <= o[1] else { return true }
            cur = [min(cur[0], o[0]), max(cur[1], o[1])]
            return false
        }
        out.append(cur)
    }
    return out.sorted { $0[0] < $1[0] }
}"""},
  {"title": "Sort by start, then sweep", "time": "O(n log n)", "space": "O(n)",
   "intuition": "after sorting, compare each interval with the last block: start ≤ last end → extend the end; otherwise it starts a new block.",
   "steps": ["Sort by start.", "Overlap → last.end = max(last.end, end).", "Else append."],
   "note": "max matters: [1, 10] then [2, 3] must stay [1, 10].",
   "code": """func merge(_ intervals: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in intervals.sorted(by: { $0[0] < $1[0] }) {
        if let last = out.last, iv[0] <= last[1] {
            out[out.count - 1][1] = max(last[1], iv[1])  // extend
        } else {
            out.append(iv)
        }
    }
    return out
}"""},
  {"title": "Sort starts and ends separately", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort all starts and all ends on their own. A block closes at ends[i] exactly when the next start is beyond it, because every start up to i has a matching end by then.",
   "steps": ["starts and ends, each sorted.", "i is last, or starts[i + 1] &gt; ends[i] → emit [starts[begin], ends[i]].", "begin = i + 1."],
   "note": "No tuples to compare; it works because only the counts of starts and ends matter.",
   "code": """func merge(_ intervals: [[Int]]) -> [[Int]] {
    let starts = intervals.map { $0[0] }.sorted()
    let ends = intervals.map { $0[1] }.sorted()
    var out: [[Int]] = [], begin = 0
    for i in starts.indices {
        // a block closes when the next start is past this end
        if i == starts.count - 1 || starts[i + 1] > ends[i] {
            out.append([starts[begin], ends[i]])
            begin = i + 1
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "[[1, 3], [2, 6], [8, 10], [15, 18]] · approach 2",
  "headers": ["Interval", "Last block", "Overlap?", "out"],
  "rows": [["[1, 3]","none","","[1, 3]"],["[2, 6]","[1, 3]","2 ≤ 3 yes","[1, 6]"],["[8, 10]","[1, 6]","no","[1, 6] [8, 10]"],["[15, 18]","[8, 10]","no","[1, 6] [8, 10] [15, 18] ✓"]],
  "hit": 3},
 "side": [["Absorb blocks", "O(n²)", "O(n)", "No sorting first"],
          ["Sort + sweep", "O(n log n)", "O(n)", "Default answer"],
          ["Split starts/ends", "O(n log n)", "O(n)", "Neat variant"]],
 "trigger": "Overlapping intervals to combine → <b>sort by start</b>, extend the last block while start ≤ its end.",
 "edges": "One interval · touching ends merge · one interval inside another · unsorted input.",
 "related": "#57 Insert Interval · #986 Interval List Intersections · #252 Meeting Rooms",
 "recall": "sort by start; start ≤ last end → last end = max; else append.",
}

INSERT_INTERVAL = {
 "id": "insert-interval", "lc": 57, "title": "Insert Interval", "diff": "Medium",
 "tags": ["Sweep", "Three phases"], "tech": "Before, overlapping, after",
 "problem": ["intervals is sorted and non-overlapping. Insert newInterval, merging where needed, and return the result still sorted and non-overlapping.",
             "Because the list is already sorted, it splits into three stretches: intervals that end before the new one starts, intervals that overlap it, and intervals that start after it ends. Only the middle stretch gets merged."],
 "bullets": ["0 ≤ n ≤ 10⁴; intervals sorted by start and disjoint."],
 "example": "[[1,2],[3,5],[6,7],[8,10],[12,16]]\nnew = [4, 8]\n→ [[1,2],[3,10],[12,16]]\n[[1,3],[6,9]], [2,5] → [[1,5],[6,9]]",
 "example_note": "[4, 8] overlaps [3, 5], [6, 7] and [8, 10].",
 "approaches": [
  {"title": "Append, sort, merge", "time": "O(n log n)", "space": "O(n)",
   "intuition": "treat it as Merge Intervals with one extra interval.",
   "steps": ["Append newInterval.", "Sort by start.", "Merge sweep."],
   "note": "Throws away the fact that the input is already sorted.",
   "code": """func insert(_ intervals: [[Int]],
            _ newInterval: [Int]) -> [[Int]] {
    var out: [[Int]] = []
    for iv in (intervals + [newInterval]).sorted(by: { $0[0] < $1[0] }) {
        if let last = out.last, iv[0] <= last[1] {
            out[out.count - 1][1] = max(last[1], iv[1])
        } else {
            out.append(iv)
        }
    }
    return out
}"""},
  {"title": "One pass in three phases", "time": "O(n)", "space": "O(n)",
   "intuition": "copy intervals ending before the new one starts; fold every interval starting at or before cur's end into cur; append cur and the rest.",
   "steps": ["While end &lt; cur.start: copy.", "While start ≤ cur.end: cur = union.", "Append cur, then the remainder."],
   "note": "O(n) is optimal since the output itself can be n long.",
   "code": """func insert(_ intervals: [[Int]],
            _ newInterval: [Int]) -> [[Int]] {
    var out: [[Int]] = [], cur = newInterval, i = 0
    let n = intervals.count
    while i < n && intervals[i][1] < cur[0] {  // entirely before
        out.append(intervals[i]); i += 1
    }
    while i < n && intervals[i][0] <= cur[1] {  // overlapping
        cur = [min(cur[0], intervals[i][0]),
               max(cur[1], intervals[i][1])]
        i += 1
    }
    out.append(cur)
    out += intervals[i...]  // entirely after
    return out
}"""},
 ],
 "dry": {"intro": "the first example · approach 2",
  "headers": ["Interval", "Phase", "cur", "out"],
  "rows": [["[1, 2]","before (2 &lt; 4)","[4, 8]","[1, 2]"],["[3, 5]","overlap","[3, 8]",""],["[6, 7]","overlap","[3, 8]",""],["[8, 10]","overlap (8 ≤ 8)","[3, 10]",""],["[12, 16]","after","","[1, 2] [3, 10] [12, 16] ✓"]],
  "hit": 4},
 "side": [["Append + sort", "O(n log n)", "O(n)", "Reuse Merge Intervals"],
          ["Three phases", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Add one interval to a <b>sorted, disjoint</b> list → before / overlap / after in one pass.",
 "edges": "Empty list · new interval before all or after all · it swallows everything.",
 "related": "#56 Merge Intervals · #715 Range Module · #352 Data Stream as Disjoint Intervals",
 "recall": "copy end &lt; new start; fold start ≤ cur end into cur; append cur + rest.",
}

REMOVE_COVERED = {
 "id": "remove-covered-intervals", "lc": 1288, "title": "Remove Covered Intervals", "diff": "Medium",
 "tags": ["Sorting", "Sweep"], "tech": "Start ascending, end descending; covered if end ≤ max end so far",
 "problem": ["Interval [a, b) is covered by [c, d) when c ≤ a and b ≤ d. Remove every covered interval and return how many remain. All intervals are distinct.",
             "Sort by start, and for equal starts put the longer one first. Then every earlier interval starts at or before the current one, so the current one is covered exactly when some earlier end reaches past it, which is the running max end."],
 "bullets": ["1 ≤ n ≤ 1000; 0 ≤ start &lt; end ≤ 10⁵."],
 "example": "[[1, 4], [3, 6], [2, 8]] → 2\n[[1, 4], [2, 3]] → 1",
 "example_note": "[3, 6] lies inside [2, 8].",
 "approaches": [
  {"title": "Check each interval against all others", "time": "O(n²)", "space": "O(1)",
   "intuition": "an interval stays if no other interval contains it.",
   "steps": ["For each i: any j ≠ i with s_j ≤ s_i and e_i ≤ e_j?", "Count the ones with none."],
   "note": "Fine at n = 1000.",
   "code": """func removeCoveredIntervals(_ intervals: [[Int]]) -> Int {
    intervals.indices.filter { i in
        !intervals.indices.contains { j in
            j != i && intervals[j][0] <= intervals[i][0]
                && intervals[i][1] <= intervals[j][1]
        }
    }.count
}"""},
  {"title": "Sort (start ↑, end ↓) + running max end", "time": "O(n log n)", "space": "O(n)",
   "intuition": "in this order, an interval whose end doesn't go past the max end so far is covered by an earlier one. Otherwise it survives and raises the max.",
   "steps": ["Sort by start asc; ties by end desc.", "end &gt; maxEnd → count += 1; maxEnd = end.", "Else covered."],
   "note": "The end-descending tie-break makes [1, 4] come before [1, 2], so [1, 2] is seen as covered.",
   "code": """func removeCoveredIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted {
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var count = 0, maxEnd = -1
    for iv in s where iv[1] > maxEnd {  // not covered
        count += 1
        maxEnd = iv[1]
    }
    return count
}"""},
 ],
 "dry": {"intro": "[[1, 4], [3, 6], [2, 8]] · approach 2",
  "headers": ["Sorted", "maxEnd before", "Covered?", "count"],
  "rows": [["[1, 4]","−1","no","1"],["[2, 8]","4","no","2"],["[3, 6]","8","yes (6 ≤ 8)","2 ✓"]],
  "hit": 2},
 "side": [["All pairs", "O(n²)", "O(1)", "Brute force"],
          ["Sort + max end", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "\"Interval inside another\" → sort by <b>start asc, end desc</b>, compare with the running max end.",
 "edges": "Equal starts (tie-break matters) · nested chains · nothing covered.",
 "related": "#56 Merge Intervals · #354 Russian Doll Envelopes · #435 Non-overlapping Intervals",
 "recall": "sort (start ↑, end ↓); end &gt; maxEnd → keep, maxEnd = end.",
}

INTERSECTIONS = {
 "id": "interval-list-intersections", "lc": 986, "title": "Interval List Intersections", "diff": "Medium",
 "tags": ["Two pointers"], "tech": "Intersect the two current intervals; advance the one that ends first",
 "problem": ["Two lists of closed intervals, each sorted and pairwise disjoint. Return their intersection.",
             "The overlap of [a, b] and [c, d] is [max(a, c), min(b, d)] when that is non-empty. After comparing the two current intervals, the one that ends first can't meet anything else in the other list, so move past it."],
 "bullets": ["0 ≤ lengths ≤ 1000; closed intervals, so [5, 5] counts."],
 "example": "A = [[0,2],[5,10],[13,23],[24,25]]\nB = [[1,5],[8,12],[15,24],[25,26]]\n→ [[1,2],[5,5],[8,10],\n   [15,23],[24,24],[25,25]]",
 "example_note": "[5, 10] and [1, 5] share the single point 5.",
 "approaches": [
  {"title": "Every pair", "time": "O(m · n)", "space": "O(1) extra",
   "intuition": "intersect every A interval with every B interval; keep the non-empty ones.",
   "steps": ["lo = max starts; hi = min ends.", "lo ≤ hi → append [lo, hi]."],
   "note": "Output comes out sorted because both lists are sorted and disjoint.",
   "code": """func intervalIntersection(_ a: [[Int]],
                          _ b: [[Int]]) -> [[Int]] {
    var out: [[Int]] = []
    for x in a {
        for y in b {
            let lo = max(x[0], y[0]), hi = min(x[1], y[1])
            if lo <= hi { out.append([lo, hi]) }
        }
    }
    return out
}"""},
  {"title": "Two pointers", "time": "O(m + n)", "space": "O(1) extra",
   "intuition": "compare a[i] and b[j]; record their overlap if any; advance whichever ends first.",
   "steps": ["lo = max starts, hi = min ends; lo ≤ hi → append.", "a[i] ends first → i += 1; else j += 1."],
   "note": "Each step finishes with one interval for good.",
   "code": """func intervalIntersection(_ a: [[Int]],
                          _ b: [[Int]]) -> [[Int]] {
    var out: [[Int]] = [], i = 0, j = 0
    while i < a.count && j < b.count {
        let lo = max(a[i][0], b[j][0]), hi = min(a[i][1], b[j][1])
        if lo <= hi { out.append([lo, hi]) }
        if a[i][1] < b[j][1] { i += 1 } else { j += 1 }  // ends first
    }
    return out
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["a[i]", "b[j]", "Overlap", "Advance"],
  "rows": [["[0, 2]","[1, 5]","[1, 2]","i"],["[5, 10]","[1, 5]","[5, 5]","j"],["[5, 10]","[8, 12]","[8, 10]","i"],["[13, 23]","[8, 12]","none","j"],["[13, 23]","[15, 24]","[15, 23]","i"],["[24, 25]","[15, 24]","[24, 24]","j"],["[24, 25]","[25, 26]","[25, 25] ✓","i → done"]],
  "hit": 6},
 "side": [["All pairs", "O(m · n)", "O(1)", "Brute force"],
          ["Two pointers", "O(m + n)", "O(1)", "Default answer"]],
 "trigger": "Two sorted interval lists → <b>two pointers</b>, overlap = [max starts, min ends], advance the earlier end.",
 "edges": "Either list empty · single-point overlaps · one interval spanning many.",
 "related": "#56 Merge Intervals · #1229 Meeting Scheduler · #759 Employee Free Time",
 "recall": "lo = max starts, hi = min ends; lo ≤ hi → add; advance the one that ends first.",
}

NON_OVERLAPPING = {
 "id": "non-overlapping-intervals", "lc": 435, "title": "Non-overlapping Intervals", "diff": "Medium",
 "tags": ["Greedy", "Sort by end", "DP"], "tech": "Keep the interval that ends earliest",
 "problem": ["Return the minimum number of intervals to remove so the rest don't overlap. Touching intervals like [1, 2] and [2, 3] are fine.",
             "Removing the fewest means keeping the most. The interval that ends first leaves the most room for the rest, so pick it, skip everything that overlaps it, repeat. That's the activity-selection greedy."],
 "bullets": ["1 ≤ n ≤ 10⁵; −5 · 10⁴ ≤ start &lt; end ≤ 5 · 10⁴."],
 "example": "[[1,2],[2,3],[3,4],[1,3]] → 1\n[[1,2],[1,2],[1,2]] → 2\n[[1,2],[2,3]] → 0",
 "example_note": "First: remove [1, 3].",
 "approaches": [
  {"title": "DP: longest chain of non-overlapping", "time": "O(n²)", "space": "O(n)",
   "intuition": "sort by start; dp[i] = longest chain ending with interval i (like longest increasing subsequence). Answer = n − max dp.",
   "steps": ["Sort by start.", "dp[i] = 1 + max dp[j] with end_j ≤ start_i.", "n − max(dp)."],
   "note": "Correct but quadratic; times out at 10⁵.",
   "code": """func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted { $0[0] < $1[0] }
    var dp = [Int](repeating: 1, count: s.count)
    for i in s.indices {
        for j in 0..<i where s[j][1] <= s[i][0] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return s.count - dp.max()!
}"""},
  {"title": "Sort by end, keep greedily", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk by increasing end; keep an interval if it starts at or after the last kept end.",
   "steps": ["Sort by end.", "start ≥ end → keep; end = its end.", "Return n − kept."],
   "note": "Exchange argument: swapping any first choice for the earliest-ending one never hurts.",
   "code": """func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    var kept = 0, end = Int.min
    for iv in intervals.sorted(by: { $0[1] < $1[1] })
    where iv[0] >= end {
        kept += 1
        end = iv[1]
    }
    return intervals.count - kept
}"""},
  {"title": "Sort by start, drop the longer on overlap", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort by start. On an overlap, one of the two must go; drop the one that ends later by keeping end = min(end, current end).",
   "steps": ["Sort by start; end = first end.", "start &lt; end → removed += 1; end = min(end, e).", "Else end = e."],
   "note": "The same greedy seen from the other side.",
   "code": """func eraseOverlapIntervals(_ intervals: [[Int]]) -> Int {
    let s = intervals.sorted { $0[0] < $1[0] }
    var removed = 0, end = s[0][1]
    for iv in s.dropFirst() {
        if iv[0] < end {  // overlap: keep the one ending first
            removed += 1
            end = min(end, iv[1])
        } else {
            end = iv[1]
        }
    }
    return removed
}"""},
 ],
 "dry": {"intro": "[[1, 2], [2, 3], [3, 4], [1, 3]] · approach 2",
  "headers": ["By end", "Last kept end", "Keep?", "kept"],
  "rows": [["[1, 2]","−∞","yes","1"],["[2, 3]","2","yes (2 ≥ 2)","2"],["[1, 3]","3","no","2"],["[3, 4]","3","yes","3 → remove 4 − 3 = 1 ✓"]],
  "hit": 3},
 "side": [["LIS-style DP", "O(n²)", "O(n)", "Weighted variants"],
          ["Sort by end", "O(n log n)", "O(n)", "Default answer"],
          ["Sort by start", "O(n log n)", "O(n)", "Same greedy"]],
 "trigger": "Keep the most non-overlapping intervals (or remove the fewest) → <b>sort by end</b>, keep if start ≥ last end.",
 "edges": "Touching is allowed · identical intervals · one interval → 0.",
 "related": "#452 Minimum Number of Arrows to Burst Balloons · #646 Maximum Length of Pair Chain · #1235 Maximum Profit in Job Scheduling",
 "recall": "sort by end; start ≥ lastEnd → keep; answer n − kept.",
}

ARROWS = {
 "id": "minimum-arrows-burst-balloons", "lc": 452, "title": "Minimum Number of Arrows to Burst Balloons", "diff": "Medium",
 "tags": ["Greedy", "Sort by end"], "tech": "Shoot at the end of the earliest-ending balloon",
 "problem": ["Each balloon spans [xstart, xend] on the x-axis. A vertical arrow at x bursts every balloon with xstart ≤ x ≤ xend. Return the fewest arrows that burst them all.",
             "The balloon that ends first must be hit by some arrow at or before its end. Shooting exactly at that end bursts it and as many others as possible. Repeat for the first balloon still intact."],
 "bullets": ["1 ≤ n ≤ 10⁵; coordinates span the full 32-bit range.", "Touching balloons share an arrow (closed intervals)."],
 "example": "[[10,16],[2,8],[1,6],[7,12]] → 2\n[[1,2],[3,4],[5,6],[7,8]] → 4\n[[1,2],[2,3],[3,4],[4,5]] → 2",
 "example_note": "First: arrows at 6 and 12.",
 "approaches": [
  {"title": "Sort by start, shrink the shared window", "time": "O(n log n)", "space": "O(n)",
   "intuition": "an arrow can hit a group as long as their common overlap is non-empty. Track that overlap's right edge; a balloon starting beyond it needs a new arrow.",
   "steps": ["Sort by start; arrows = 1; end = first end.", "start &gt; end → arrows += 1; end = its end.", "Else end = min(end, its end)."],
   "note": "Works, but you have to remember to shrink with min.",
   "code": """func findMinArrowShots(_ points: [[Int]]) -> Int {
    let s = points.sorted { $0[0] < $1[0] }
    var arrows = 1, end = s[0][1]
    for p in s.dropFirst() {
        if p[0] > end {  // outside the shared window
            arrows += 1; end = p[1]
        } else {
            end = min(end, p[1])
        }
    }
    return arrows
}"""},
  {"title": "Sort by end, shoot at each end", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk by increasing end. If a balloon starts after the last arrow, shoot a new arrow at its end.",
   "steps": ["Sort by end.", "start &gt; arrow → arrows += 1; arrow = end.", "Else it's already burst."],
   "note": "Strict &gt; because touching counts as a hit.",
   "code": """func findMinArrowShots(_ points: [[Int]]) -> Int {
    var arrows = 0, arrow = Int.min
    for p in points.sorted(by: { $0[1] < $1[1] })
    where arrows == 0 || p[0] > arrow {
        arrows += 1
        arrow = p[1]  // shoot at this balloon's end
    }
    return arrows
}"""},
 ],
 "dry": {"intro": "[[10, 16], [2, 8], [1, 6], [7, 12]] · approach 2",
  "headers": ["By end", "Last arrow", "New arrow?", "arrows"],
  "rows": [["[1, 6]","none","yes, at 6","1"],["[2, 8]","6","no (2 ≤ 6)","1"],["[7, 12]","6","yes, at 12","2"],["[10, 16]","12","no","2 ✓"]],
  "hit": 3},
 "side": [["Sort by start", "O(n log n)", "O(n)", "Shrinking window"],
          ["Sort by end", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Fewest points that stab every interval → <b>sort by end</b>, stab at the end of the first unstabbed one.",
 "edges": "Touching balloons share an arrow · Int32 extremes (Swift Int is safe) · one balloon.",
 "related": "#435 Non-overlapping Intervals · #56 Merge Intervals · #757 Set Intersection Size At Least Two",
 "recall": "sort by end; start &gt; arrow → new arrow at end.",
}

MAX_EVENTS = {
 "id": "maximum-events-attended", "lc": 1353, "title": "Maximum Number of Events That Can Be Attended", "diff": "Medium",
 "tags": ["Greedy", "Min-heap", "Sorting"], "tech": "Each day, attend the open event that ends soonest",
 "problem": ["events[i] = [startDay, endDay]. You can attend one event per day, on any day within its range. Return the maximum number of events you can attend.",
             "On any given day, the open event that closes soonest is the most urgent: the others will still be there tomorrow. Unlock events by start day into a min-heap of end days, and drop those that have expired."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ start ≤ end ≤ 10⁵."],
 "example": "[[1, 2], [2, 3], [3, 4]] → 3\n[[1, 2], [2, 3], [3, 4], [1, 2]] → 4",
 "example_note": "Second: days 1, 2 for the two [1, 2] events, then 3, 4.",
 "approaches": [
  {"title": "Day by day, scan for the earliest end", "time": "O(D · n)", "space": "O(n)",
   "intuition": "for each day, among unattended events that are open today, attend the one ending first.",
   "steps": ["day = 1 … last end day.", "Pick an open, unused event with the smallest end.", "Attend it."],
   "note": "D = number of days; too slow at 10⁵ × 10⁵.",
   "code": """func maxEvents(_ events: [[Int]]) -> Int {
    var used = [Bool](repeating: false, count: events.count)
    var count = 0
    for day in 1...events.map({ $0[1] }).max()! {
        var pick = -1
        for (i, e) in events.enumerated()
        where !used[i] && e[0] <= day && day <= e[1] {
            if pick < 0 || e[1] < events[pick][1] { pick = i }
        }
        if pick >= 0 { used[pick] = true; count += 1 }
    }
    return count
}"""},
  {"title": "Sort by start + min-heap of end days", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk the days. Push the ends of events starting today, pop ends already passed, then attend the one with the smallest end. If nothing is open, jump straight to the next start.",
   "steps": ["Heap empty → day = next start.", "Push ends of events with start ≤ day.", "Pop ends &lt; day (expired).", "Pop one → count += 1; day += 1."],
   "note": "Skipping empty days keeps it O(n log n) instead of O(D log n).",
   "code": """func maxEvents(_ events: [[Int]]) -> Int {
    let ev = events.sorted { $0[0] < $1[0] }
    var h = Heap<Int>(by: <)  // end days of open events
    var i = 0, day = 0, count = 0
    while i < ev.count || !h.isEmpty {
        if h.isEmpty { day = max(day, ev[i][0]) }  // skip idle days
        while i < ev.count && ev[i][0] <= day {
            h.push(ev[i][1]); i += 1
        }
        while let e = h.top, e < day { h.pop() }  // expired
        if h.pop() != nil { count += 1 }  // attend the most urgent
        day += 1
    }
    return count
}"""},
 ],
 "dry": {"intro": "[[1, 2], [2, 3], [3, 4], [1, 2]] · approach 2",
  "headers": ["day", "Pushed ends", "Heap", "Attend (end)", "count"],
  "rows": [["1","2, 2","2 2","2","1"],["2","3","2 3","2","2"],["3","4","3 4","3","3"],["4","","4","4","4 ✓"]],
  "hit": 3},
 "side": [["Day-by-day scan", "O(D · n)", "O(n)", "Brute force"],
          ["Sort + min-heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "One slot per time unit, each job has a window → <b>sweep time</b>, min-heap of deadlines, serve the earliest deadline.",
 "edges": "Many events on the same day · long events · gaps between events.",
 "related": "#630 Course Schedule III · #1834 Single-Threaded CPU · #2054 Two Best Non-Overlapping Events",
 "recall": "sort by start; per day push starting ends, pop expired, pop one to attend.",
}

PARTITION_LABELS = {
 "id": "partition-labels", "lc": 763, "title": "Partition Labels", "diff": "Medium",
 "tags": ["Greedy", "Last occurrence", "Merge intervals"], "tech": "A part can't end before the last copy of any letter in it",
 "problem": ["Split s into as many parts as possible so that each letter appears in at most one part. Return the part sizes.",
             "Each letter occupies the span from its first to its last occurrence. Overlapping spans must share a part, so the parts are exactly the merged spans. Equivalently: extend the current part to the furthest last-occurrence seen; cut when you reach it."],
 "bullets": ["1 ≤ s.length ≤ 500; lowercase letters."],
 "example": "\"ababcbacadefegde\n hijhklij\" → [9, 7, 8]\n\"eccbbbbdec\" → [10]",
 "example_note": "Parts: \"ababcbaca\", \"defegde\", \"hijhklij\".",
 "approaches": [
  {"title": "Letter spans, then merge them", "time": "O(n)", "space": "O(1)",
   "intuition": "build [first, last] for each letter, sort by first, merge overlapping spans; each merged span is one part.",
   "steps": ["first[c], last[c] for each letter.", "Sort spans by first (at most 26).", "Merge; emit end − start + 1 per block."],
   "note": "Shows the link to Merge Intervals; at most 26 spans.",
   "code": """func partitionLabels(_ s: String) -> [Int] {
    var first = [Int](repeating: -1, count: 26), last = first
    for (i, ch) in s.utf8.enumerated() {
        let c = Int(ch) - 97
        if first[c] < 0 { first[c] = i }
        last[c] = i
    }
    let spans = (0..<26).filter { first[$0] >= 0 }
        .map { (first[$0], last[$0]) }.sorted { $0.0 < $1.0 }
    var out: [Int] = []
    var start = spans[0].0, end = spans[0].1
    for (f, l) in spans.dropFirst() {
        if f > end { out.append(end - start + 1); start = f }
        end = max(end, l)
    }
    out.append(end - start + 1)
    return out
}"""},
  {"title": "Last index + one greedy pass", "time": "O(n)", "space": "O(1)",
   "intuition": "record each letter's last index. Walk s keeping end = furthest last index of letters seen in this part; when i reaches end, cut.",
   "steps": ["last[c] = final index of c.", "end = max(end, last[s[i]]).", "i == end → append size; start = i + 1."],
   "note": "No sorting; the walk itself does the merging.",
   "code": """func partitionLabels(_ s: String) -> [Int] {
    let c = Array(s.utf8).map { Int($0) - 97 }
    var last = [Int](repeating: 0, count: 26)
    for (i, x) in c.enumerated() { last[x] = i }
    var out: [Int] = [], start = 0, end = 0
    for (i, x) in c.enumerated() {
        end = max(end, last[x])  // the part must reach here
        if i == end { out.append(end - start + 1); start = i + 1 }
    }
    return out
}"""},
 ],
 "dry": {"intro": "\"ababcbacadefegdehijhklij\" · approach 2",
  "headers": ["i", "Letter", "end", "Cut?"],
  "rows": [["0","a","8",""],["1 … 7","b c …","8",""],["8","a","8","size 9"],["9 … 14","d e f g","15",""],["15","e","15","size 7"],["16 … 23","h i j k l","23","size 8 ✓"]],
  "hit": 5},
 "side": [["Merge letter spans", "O(n)", "O(1)", "Shows the interval view"],
          ["Last index greedy", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Group elements so each value stays in one group → spans [first, last] per value, <b>merge</b> them (or extend to the furthest last index).",
 "edges": "One letter repeated → one part · all distinct → all 1s · a letter at both ends → one part.",
 "related": "#56 Merge Intervals · #769 Max Chunks To Make Sorted · #2405 Optimal Partition of String",
 "recall": "last[c]; end = max(end, last[s[i]]); i == end → cut.",
}

TWO_BEST = {
 "id": "two-best-non-overlapping-events", "lc": 2054, "title": "Two Best Non-Overlapping Events", "diff": "Medium",
 "tags": ["Sorting", "Binary search", "Min-heap"], "tech": "Pair each event with the best event that ended before it",
 "problem": ["events[i] = [start, end, value], inclusive. Pick at most two non-overlapping events (the second must start at least one day after the first ends) to maximise total value.",
             "Fix the later event. The best partner is the most valuable event that ended before it starts. Sorting by start lets you keep that \"best ended so far\" value with a min-heap of ends, or look it up with a suffix maximum and binary search."],
 "bullets": ["2 ≤ n ≤ 10⁵; 1 ≤ start ≤ end ≤ 10⁹; 1 ≤ value ≤ 10⁶."],
 "example": "[[1,3,2],[4,5,2],[2,4,3]] → 4\n[[1,3,2],[4,5,2],[1,5,5]] → 5\n[[1,5,3],[1,5,1],[6,6,5]] → 8",
 "example_note": "Second: [1, 5, 5] alone beats any pair.",
 "approaches": [
  {"title": "Every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "best single event, or best pair where one ends before the other starts.",
   "steps": ["best = max value.", "For each pair: a.end &lt; b.start or b.end &lt; a.start → try the sum."],
   "note": "Too slow at 10⁵.",
   "code": """func maxTwoEvents(_ events: [[Int]]) -> Int {
    var best = events.map { $0[2] }.max()!
    for i in events.indices {
        for j in events.indices where j > i {
            let a = events[i], b = events[j]
            if a[1] < b[0] || b[1] < a[0] {
                best = max(best, a[2] + b[2])
            }
        }
    }
    return best
}"""},
  {"title": "Sort by start + suffix max + binary search", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sorted by start, sufMax[i] = best value among events i…n − 1. For each event, binary-search the first event starting after it ends and add sufMax there.",
   "steps": ["Sort by start; sufMax from the right (sufMax[n] = 0).", "lo = first index with start &gt; e.end.", "best = max(best, e.value + sufMax[lo])."],
   "note": "sufMax[n] = 0 covers taking a single event.",
   "code": """func maxTwoEvents(_ events: [[Int]]) -> Int {
    let ev = events.sorted { $0[0] < $1[0] }, n = ev.count
    var sufMax = [Int](repeating: 0, count: n + 1)
    for i in stride(from: n - 1, through: 0, by: -1) {
        sufMax[i] = max(sufMax[i + 1], ev[i][2])
    }
    var best = 0
    for e in ev {
        var lo = 0, hi = n  // first event starting after e ends
        while lo < hi {
            let mid = (lo + hi) / 2
            if ev[mid][0] <= e[1] { lo = mid + 1 } else { hi = mid }
        }
        best = max(best, e[2] + sufMax[lo])
    }
    return best
}"""},
  {"title": "Sort by start + min-heap of (end, value)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk events by start. Pop every earlier event that has ended, folding its value into bestEnded. Pair the current event with bestEnded, then push it.",
   "steps": ["Pop (end, value) while end &lt; e.start; bestEnded = max.", "best = max(best, bestEnded + e.value).", "Push (e.end, e.value)."],
   "note": "The same sweep pattern as Maximum Number of Events.",
   "code": """func maxTwoEvents(_ events: [[Int]]) -> Int {
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }  // (end, value)
    var bestEnded = 0, best = 0
    for e in events.sorted(by: { $0[0] < $1[0] }) {
        while let t = h.top, t.0 < e[0] {  // ended before e
            bestEnded = max(bestEnded, t.1); h.pop()
        }
        best = max(best, bestEnded + e[2])
        h.push((e[1], e[2]))
    }
    return best
}"""},
 ],
 "dry": {"intro": "[[1, 3, 2], [4, 5, 2], [2, 4, 3]] · approach 3",
  "headers": ["By start", "Popped (ended)", "bestEnded", "best"],
  "rows": [["[1, 3, 2]","","0","2"],["[2, 4, 3]","","0","3"],["[4, 5, 2]","(3, 2)","2","4 ✓"]],
  "hit": 2, "note": "[2, 4, 3] ends on day 4, so it overlaps [4, 5, 2]; only [1, 3, 2] can pair with it."},
 "side": [["All pairs", "O(n²)", "O(1)", "Brute force"],
          ["Suffix max + BS", "O(n log n)", "O(n)", "Offline lookups"],
          ["Min-heap sweep", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Best pair of non-overlapping intervals → sweep by start, keep the <b>best value that has already ended</b>.",
 "edges": "Inclusive ends (end &lt; start is required) · a single event is best · equal starts.",
 "related": "#1235 Maximum Profit in Job Scheduling · #1353 Maximum Number of Events That Can Be Attended · #121 Best Time to Buy and Sell Stock",
 "recall": "sort by start; pop ended → bestEnded; best = max(bestEnded + value); push (end, value).",
}

MEETING_ROOMS_II = {
 "id": "meeting-rooms-ii", "lc": 253, "title": "Meeting Rooms II", "diff": "Medium",
 "tags": ["Min-heap", "Sweep line", "Premium"], "tech": "Rooms needed = most meetings running at once",
 "problem": ["Given meeting times [start, end), return the minimum number of conference rooms required. A room freed at 10 can host a meeting starting at 10.",
             "The answer is the peak number of overlapping meetings. Process meetings by start time; a room can be reused if the meeting that ends soonest has already ended. A min-heap of end times tracks exactly that."],
 "bullets": ["1 ≤ n ≤ 10⁴; 0 ≤ start &lt; end ≤ 10⁶.", "LeetCode Premium problem."],
 "example": "[[0, 30], [5, 10], [15, 20]] → 2\n[[7, 10], [2, 4]] → 1",
 "example_note": "[15, 20] reuses the room [5, 10] freed.",
 "approaches": [
  {"title": "Count overlaps at every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "the peak overlap happens at some meeting's start. For each start s, count meetings with start ≤ s &lt; end.",
   "steps": ["For each meeting's start s: count running meetings.", "Return the maximum."],
   "note": "A direct translation of \"peak overlap\".",
   "code": """func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    intervals.map { m in
        intervals.filter { $0[0] <= m[0] && m[0] < $0[1] }.count
    }.max()!
}"""},
  {"title": "Sort by start + min-heap of end times", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the heap holds one end time per room in use. If the earliest end ≤ the new start, that room is free: pop it. Push the new end. The heap's size is the room count.",
   "steps": ["Sort by start.", "top ≤ start → pop (reuse).", "Push end; answer = heap count."],
   "note": "Also tells you which room frees next, useful for Meeting Rooms III.",
   "code": """func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    var ends = Heap<Int>(by: <)  // one end time per room in use
    for m in intervals.sorted(by: { $0[0] < $1[0] }) {
        if let e = ends.top, e <= m[0] { ends.pop() }  // reuse room
        ends.push(m[1])
    }
    return ends.count
}"""},
  {"title": "Starts and ends sorted separately", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk the sorted starts; e points at the earliest end not yet used. A start at or after ends[e] reuses that room (e += 1); otherwise it needs a new room.",
   "steps": ["Sort starts; sort ends.", "s ≥ ends[e] → e += 1.", "Else rooms += 1."],
   "note": "The sweep line in its simplest form; no heap.",
   "code": """func minMeetingRooms(_ intervals: [[Int]]) -> Int {
    let starts = intervals.map { $0[0] }.sorted()
    let ends = intervals.map { $0[1] }.sorted()
    var rooms = 0, e = 0
    for s in starts {
        if s >= ends[e] { e += 1 }  // a room freed up
        else { rooms += 1 }
    }
    return rooms
}"""},
 ],
 "dry": {"intro": "[[0, 30], [5, 10], [15, 20]] · approach 3",
  "headers": ["Start", "ends[e]", "Freed?", "rooms"],
  "rows": [["0","10","no","1"],["5","10","no","2"],["15","10","yes, e = 1","2 ✓"]],
  "hit": 2, "note": "ends sorted: 10, 20, 30."},
 "side": [["Count at each start", "O(n²)", "O(1)", "Brute force"],
          ["Min-heap of ends", "O(n log n)", "O(n)", "Know which room frees"],
          ["Two sorted arrays", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "\"How many at once?\" over intervals → <b>min-heap of end times</b> or a <b>sweep</b> over sorted starts and ends.",
 "edges": "Touching meetings reuse a room · all identical · one meeting.",
 "related": "#252 Meeting Rooms · #2402 Meeting Rooms III · #1094 Car Pooling",
 "recall": "sort starts, sort ends; s ≥ ends[e] → e += 1 else rooms += 1.",
}

SCHEDULER = {
 "id": "meeting-scheduler", "lc": 1229, "title": "Meeting Scheduler", "diff": "Medium",
 "tags": ["Two pointers", "Sorting", "Premium"], "tech": "Intersect the two current slots; advance the one that ends first",
 "problem": ["Two people's free slots (each list disjoint, not necessarily sorted) and a duration. Return the earliest [start, start + duration] that fits inside a slot of both, or [] if none exists.",
             "This is Interval List Intersections with a length check. Sort both lists; overlap = [max starts, min ends]; the first overlap that's long enough gives the answer."],
 "bullets": ["1 ≤ lengths ≤ 10⁴; times up to 10⁹; 1 ≤ duration ≤ 10⁶.", "LeetCode Premium problem."],
 "example": "slots1 = [[10,50],[60,120],[140,210]]\nslots2 = [[0,15],[60,70]]\nduration = 8  → [60, 68]\nduration = 12 → []",
 "example_note": "[60, 70] is the only common slot over 5 long.",
 "approaches": [
  {"title": "Every pair of slots", "time": "O(m · n)", "space": "O(1)",
   "intuition": "for every pair, compute the overlap; keep the earliest start among those at least duration long.",
   "steps": ["lo = max starts, hi = min ends.", "hi − lo ≥ duration → candidate lo.", "Return the smallest candidate."],
   "note": "No sorting, so the earliest has to be tracked explicitly.",
   "code": """func minAvailableDuration(_ slots1: [[Int]], _ slots2: [[Int]],
                          _ duration: Int) -> [Int] {
    var best: Int?
    for a in slots1 {
        for b in slots2 {
            let lo = max(a[0], b[0]), hi = min(a[1], b[1])
            if hi - lo >= duration { best = min(best ?? lo, lo) }
        }
    }
    return best.map { [$0, $0 + duration] } ?? []
}"""},
  {"title": "Sort both + two pointers", "time": "O(m log m + n log n)", "space": "O(m + n)",
   "intuition": "walk both sorted lists; overlaps appear in increasing order, so the first one that's long enough is the answer.",
   "steps": ["Sort both by start.", "Overlap long enough → return [lo, lo + duration].", "Advance the slot that ends first."],
   "note": "Can stop at the first hit.",
   "code": """func minAvailableDuration(_ slots1: [[Int]], _ slots2: [[Int]],
                          _ duration: Int) -> [Int] {
    let a = slots1.sorted { $0[0] < $1[0] }
    let b = slots2.sorted { $0[0] < $1[0] }
    var i = 0, j = 0
    while i < a.count && j < b.count {
        let lo = max(a[i][0], b[j][0]), hi = min(a[i][1], b[j][1])
        if hi - lo >= duration { return [lo, lo + duration] }
        if a[i][1] < b[j][1] { i += 1 } else { j += 1 }
    }
    return []
}"""},
 ],
 "dry": {"intro": "the example, duration = 8 · approach 2",
  "headers": ["a[i]", "b[j]", "Overlap", "Long enough?", "Advance"],
  "rows": [["[10, 50]","[0, 15]","[10, 15]","5, no","j"],["[10, 50]","[60, 70]","none","no","i"],["[60, 120]","[60, 70]","[60, 70]","10, yes → [60, 68] ✓",""]],
  "hit": 2},
 "side": [["All pairs", "O(m · n)", "O(1)", "Brute force"],
          ["Sort + two pointers", "O(m log m + n log n)", "O(m + n)", "Default answer"]],
 "trigger": "Earliest common free time of two people → <b>Interval List Intersections</b> + a length check.",
 "edges": "No overlap long enough → [] · overlap exactly duration · unsorted input.",
 "related": "#986 Interval List Intersections · #759 Employee Free Time · #56 Merge Intervals",
 "recall": "sort both; lo = max starts, hi = min ends; hi − lo ≥ d → [lo, lo + d]; advance earlier end.",
}

ROOMS_III = {
 "id": "meeting-rooms-iii", "lc": 2402, "title": "Meeting Rooms III", "diff": "Hard",
 "tags": ["Two heaps", "Simulation"], "tech": "Free rooms by index; busy rooms by (end, index)",
 "problem": ["n rooms numbered 0…n − 1; meetings [start, end) with distinct starts. Each meeting takes the lowest-numbered free room. If none is free, it waits for the earliest room to free up (ties → lower number) and keeps its original duration. Return the room that held the most meetings (ties → lower number).",
             "The same two-pool simulation as Process Tasks Using Servers: a min-heap of free room numbers and a min-heap of (free time, room) for busy rooms. A delayed meeting just starts at the busy room's free time."],
 "bullets": ["1 ≤ n ≤ 100; 1 ≤ meetings ≤ 10⁵; times up to 5 · 10⁵ (delays can push ends far past that)."],
 "example": "n = 2\n[[0,10],[1,5],[2,7],[3,4]] → 0\nn = 3\n[[1,20],[2,10],[3,5],[4,9],[6,8]]\n→ 1",
 "example_note": "First: rooms 0 and 1 each hold two meetings; 0 wins the tie.",
 "approaches": [
  {"title": "Arrays: scan the rooms per meeting", "time": "O(m · n)", "space": "O(n)",
   "intuition": "freeAt[r] is when room r frees. Take the lowest room free at the start time; if none, the room with the smallest (freeAt, index). The meeting ends at max(freeAt, start) + duration.",
   "steps": ["Sort by start.", "room = first r with freeAt[r] ≤ start, else min (freeAt, r).", "freeAt[room] = max(freeAt, start) + len; used[room] += 1."],
   "note": "n ≤ 100, so this is actually fast enough here.",
   "code": """func mostBooked(_ n: Int, _ meetings: [[Int]]) -> Int {
    var freeAt = [Int](repeating: 0, count: n), used = freeAt
    for m in meetings.sorted(by: { $0[0] < $1[0] }) {
        let start = m[0], len = m[1] - m[0]
        let room = (0..<n).first { freeAt[$0] <= start }
            ?? (0..<n).min { (freeAt[$0], $0) < (freeAt[$1], $1) }!
        freeAt[room] = max(freeAt[room], start) + len
        used[room] += 1
    }
    return (0..<n).max { (used[$0], -$0) < (used[$1], -$1) }!
}"""},
  {"title": "Two heaps", "time": "O(m log m + m log n)", "space": "O(n)",
   "intuition": "release busy rooms that ended by the start. A free room → it starts now. Otherwise pop the busy room that frees first and start when it frees.",
   "steps": ["Release busy with end ≤ start into free.", "free.pop() → end = start + len.", "Else (t, r) = busy.pop(); end = t + len.", "Push (end, room); used[room] += 1."],
   "note": "Ends can grow beyond 32 bits after many delays; Swift's Int is 64-bit.",
   "code": """func mostBooked(_ n: Int, _ meetings: [[Int]]) -> Int {
    var free = Heap<Int>(by: <)                // room numbers
    var busy = Heap<(Int, Int)> { $0 < $1 }   // (end, room)
    for r in 0..<n { free.push(r) }
    var used = [Int](repeating: 0, count: n)
    for m in meetings.sorted(by: { $0[0] < $1[0] }) {
        let start = m[0], len = m[1] - m[0]
        while let b = busy.top, b.0 <= start {
            busy.pop(); free.push(b.1)
        }
        let room: Int, end: Int
        if let r = free.pop() { room = r; end = start + len }
        else {  // delayed until the first room frees
            let b = busy.pop()!; room = b.1; end = b.0 + len
        }
        busy.push((end, room)); used[room] += 1
    }
    return (0..<n).max { (used[$0], -$0) < (used[$1], -$1) }!
}"""},
 ],
 "dry": {"intro": "n = 2, [[0, 10], [1, 5], [2, 7], [3, 4]] · approach 2",
  "headers": ["Meeting", "Free", "Busy (end, room)", "Room", "Ends"],
  "rows": [["[0, 10]","0 1","","0","10"],["[1, 5]","1","(10, 0)","1","5"],["[2, 7]","none","(5, 1) (10, 0)","1 (wait)","5 + 5 = 10"],["[3, 4]","none","(10, 0) (10, 1)","0 (wait)","10 + 1 = 11"]],
  "hit": 3, "note": "used = [2, 2] → room 0."},
 "side": [["Scan rooms", "O(m · n)", "O(n)", "Fine for n ≤ 100"],
          ["Two heaps", "O(m log m)", "O(n)", "Default answer"]],
 "trigger": "Resources with \"lowest free id, else wait for the first to finish\" → <b>free heap by id + busy heap by end time</b>.",
 "edges": "One room (everything queues) · several rooms freeing at once · delays chaining far into the future.",
 "related": "#1882 Process Tasks Using Servers · #253 Meeting Rooms II · #1834 Single-Threaded CPU",
 "recall": "release busy ≤ start; free → start now, else pop busy and start at its end; push (end, room).",
}

FREE_TIME = {
 "id": "employee-free-time", "lc": 759, "title": "Employee Free Time", "diff": "Hard",
 "tags": ["K-way merge", "Merge intervals", "Premium"], "tech": "Merge everyone's busy time; the gaps are free",
 "problem": ["Each employee has a sorted list of non-overlapping working intervals. Return the finite intervals of positive length when everyone is free, sorted.",
             "Free time for all = gaps in the union of all busy time. Process every interval by start (sorted all together, or k-way merged with a heap) and track the furthest end; any start beyond that end leaves a gap."],
 "bullets": ["1 ≤ employees, intervals ≤ 50; 0 ≤ start &lt; end ≤ 10⁸.", "LeetCode Premium; intervals are <code>Interval</code> objects with start and end."],
 "example": "[[[1,2],[5,6]], [[1,3]], [[4,10]]]\n→ [[3, 4]]\n[[[1,3],[6,7]], [[2,4]],\n [[2,5],[9,12]]] → [[5,6],[7,9]]",
 "example_note": "Before the first start and after the last end don't count.",
 "approaches": [
  {"title": "Flatten, sort, find the gaps", "time": "O(N log N)", "space": "O(N)",
   "intuition": "put every interval in one list sorted by start. Walk it with end = furthest end so far; a start past end is a gap [end, start].",
   "steps": ["Flatten and sort by start.", "start &gt; end → gap [end, start].", "end = max(end, iv.end)."],
   "note": "N = total intervals. Ignores that each list is already sorted.",
   "code": """func employeeFreeTime(_ schedule: [[Interval]]) -> [Interval] {
    let all = schedule.flatMap { $0 }.sorted { $0.start < $1.start }
    var out: [Interval] = [], end = all[0].end
    for iv in all.dropFirst() {
        if iv.start > end { out.append(Interval(end, iv.start)) }
        end = max(end, iv.end)
    }
    return out
}"""},
  {"title": "K-way merge by start with a heap", "time": "O(N log k)", "space": "O(k)",
   "intuition": "the lists are sorted, so a heap of each employee's next interval yields all intervals in start order without a full sort.",
   "steps": ["Push (start, employee, 0) for each employee.", "Pop; gap if start &gt; end; end = max.", "Push that employee's next interval."],
   "note": "k = number of employees.",
   "code": """func employeeFreeTime(_ schedule: [[Interval]]) -> [Interval] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (start, e, i)
    for (e, list) in schedule.enumerated() {
        h.push((list[0].start, e, 0))
    }
    var out: [Interval] = [], end: Int?
    while let (_, e, i) = h.pop() {
        let iv = schedule[e][i]
        if let end, iv.start > end { out.append(Interval(end, iv.start)) }
        end = max(end ?? iv.end, iv.end)
        if i + 1 < schedule[e].count {
            h.push((schedule[e][i + 1].start, e, i + 1))
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "the second example · approach 1",
  "headers": ["By start", "end before", "Gap?", "end after"],
  "rows": [["[1, 3]","","","3"],["[2, 4]","3","no","4"],["[2, 5]","4","no","5"],["[6, 7]","5","[5, 6]","7"],["[9, 12]","7","[7, 9] ✓","12"]],
  "hit": 4},
 "side": [["Flatten + sort", "O(N log N)", "O(N)", "Simplest"],
          ["Heap k-way merge", "O(N log k)", "O(k)", "Uses sorted lists"]],
 "trigger": "Common free time of many people → <b>merge all busy intervals</b> (sort or k-way heap) and report the gaps.",
 "edges": "No gaps → [] · touching intervals leave no gap · one employee.",
 "related": "#56 Merge Intervals · #23 Merge k Sorted Lists · #1229 Meeting Scheduler",
 "recall": "intervals by start; start &gt; end → gap [end, start]; end = max(end, iv.end).",
}

BASICS = [SUMMARY_RANGES, MEETING_ROOMS]
MERGE = [MERGE_INTERVALS, INSERT_INTERVAL, REMOVE_COVERED, INTERSECTIONS]
GREEDY = [NON_OVERLAPPING, ARROWS, MAX_EVENTS, PARTITION_LABELS, TWO_BEST]
ROOMS = [MEETING_ROOMS_II, SCHEDULER, ROOMS_III, FREE_TIME]

TOPIC = {
    "num": "20",
    "name": "Intervals",
    "slug": "intervals",
    "lead": "Interval problems almost always start with a sort: <b>by start</b> to merge, insert or sweep, <b>by end</b> to pick the most non-overlapping ones. Two intervals [a, b] and [c, d] overlap when <code>a &lt; d &amp;&amp; c &lt; b</code> (use ≤ when touching counts), and their intersection is <code>[max(a, c), min(b, d)]</code>. \"How many at once\" questions need a <b>min-heap of end times</b> or a sweep over sorted starts and ends. <code>Heap&lt;T&gt;</code> is the struct from topic 19.",
    "subtopics": [
        {"name": "Interval Basics",
         "spot": "a sorted list to compress, or \"does anything overlap?\".",
         "move": "sort by start (if needed) and compare each interval only with the one before it.",
         "template": """let s = iv.sorted { $0[0] < $1[0] }
for i in s.indices.dropFirst()
where s[i][0] < s[i - 1][1] {
    // s[i] overlaps the one before it
}""",
         "ids": [p["id"] for p in BASICS]},
        {"name": "Merge and Intersect",
         "spot": "combine overlapping intervals, insert one, or intersect two lists.",
         "move": "sort by start and extend the last block while start ≤ its end; for two sorted lists, two pointers advancing the earlier end.",
         "template": """var out: [[Int]] = []
for iv in a.sorted(by: { $0[0] < $1[0] }) {
    if let last = out.last,
       iv[0] <= last[1] {
        out[out.count - 1][1] =
            max(last[1], iv[1])
    } else {
        out.append(iv)
    }
}""",
         "ids": [p["id"] for p in MERGE]},
        {"name": "Greedy Selection",
         "spot": "keep the most intervals, remove the fewest, or stab them all with the fewest points.",
         "move": "sort by end; take an interval when it starts after the last one you took ended.",
         "template": """var kept = 0, end = Int.min
for iv in a.sorted(by: { $0[1] < $1[1] })
where iv[0] >= end {
    kept += 1
    end = iv[1]  // earliest finish
}""",
         "ids": [p["id"] for p in GREEDY]},
        {"name": "Rooms and Resources",
         "spot": "how many run at once, which room gets the next meeting, or when everyone is free.",
         "move": "sort by start; a min-heap of end times tells you which room frees first (or sweep sorted starts against sorted ends).",
         "template": """var ends = Heap<Int>(by: <)
for m in a.sorted(by: { $0[0] < $1[0] }) {
    if let e = ends.top, e <= m[0] {
        ends.pop()  // reuse that room
    }
    ends.push(m[1])
}
// ends.count = rooms needed""",
         "ids": [p["id"] for p in ROOMS]},
    ],
}

PROBLEMS = BASICS + MERGE + GREEDY + ROOMS
