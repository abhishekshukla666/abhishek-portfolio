# Topic 16 · Divide and Conquer (AlgoMaster AM-600). Tested in /home/claude/tests/dc_ports.py.

MERGE_SNIPPET = """    var i = lo, j = mid, k = lo  // merge a[lo..<mid], a[mid..<hi]
    while i < mid || j < hi {
        if j == hi || (i < mid && a[i] <= a[j]) {
            tmp[k] = a[i]; i += 1
        } else {
            tmp[k] = a[j]; j += 1
        }
        k += 1
    }
    for t in lo..<hi { a[t] = tmp[t] }"""

SORT_ARRAY = {
 "id": "sort-an-array", "lc": 912, "title": "Sort an Array", "diff": "Medium",
 "tags": ["Merge sort", "Quick sort", "No built-ins"], "tech": "Split, sort halves, merge",
 "problem": ["Sort an integer array in ascending order in O(n log n), without using the built-in sort.",
             "Divide and conquer in its purest form: merge sort splits in half and merges; quick sort partitions around a pivot and recurses on each side."],
 "bullets": ["1 ≤ n ≤ 5 · 10⁴; −5 · 10⁴ ≤ values ≤ 5 · 10⁴.", "Inputs include many duplicates and sorted arrays."],
 "example": "[5, 2, 3, 1]       → [1, 2, 3, 5]\n[5, 1, 1, 2, 0, 0] → [0, 0, 1, 1, 2, 5]",
 "example_note": "A plain quick sort with a fixed pivot degrades to O(n²) on sorted or all-equal input.",
 "approaches": [
  {"title": "Insertion sort", "time": "O(n²)", "space": "O(1)",
   "intuition": "grow a sorted prefix; slide each new value left into place.",
   "steps": ["x = a[i].", "Shift bigger values right.", "Drop x into the gap."],
   "note": "Fast on nearly sorted data, too slow at n = 5 · 10⁴ in general.",
   "code": """func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums
    for i in 1..<a.count {
        let x = a[i]
        var j = i - 1
        while j >= 0 && a[j] > x { a[j + 1] = a[j]; j -= 1 }
        a[j + 1] = x
    }
    return a
}"""},
  {"title": "Merge sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort the left half, sort the right half, then merge two sorted runs with two pointers.",
   "steps": ["Range of size ≤ 1 is sorted.", "Recurse on [lo, mid) and [mid, hi).", "Merge into tmp; copy back."],
   "note": "Guaranteed O(n log n) and stable; needs a buffer.",
   "code": """func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums, tmp = nums
    func mergeSort(_ lo: Int, _ hi: Int) {  // a[lo..<hi]
        guard hi - lo > 1 else { return }
        let mid = (lo + hi) / 2
        mergeSort(lo, mid)
        mergeSort(mid, hi)
""" + "\n".join("    " + ln for ln in MERGE_SNIPPET.split("\n")) + """
    }
    mergeSort(0, a.count)
    return a
}"""},
  {"title": "Randomised 3-way quick sort", "time": "O(n log n) expected", "space": "O(log n) stack",
   "intuition": "pick a random pivot and partition into &lt; pivot, == pivot, &gt; pivot (Dutch flag). Recurse only on the two outer parts.",
   "steps": ["pivot = random element.", "lt, i, gt sweep: smaller → front, bigger → back.", "Recurse on [lo, lt − 1] and [gt + 1, hi]."],
   "note": "Random pivots defeat sorted inputs; the == block defeats duplicates.",
   "code": """func sortArray(_ nums: [Int]) -> [Int] {
    var a = nums
    func quickSort(_ lo: Int, _ hi: Int) {  // a[lo...hi]
        guard lo < hi else { return }
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {  // < pivot | == pivot | ? | > pivot
            if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }
            else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }
            else { i += 1 }
        }
        quickSort(lo, lt - 1)
        quickSort(gt + 1, hi)
    }
    quickSort(0, a.count - 1)
    return a
}"""},
 ],
 "dry": {"intro": "<code>[5, 2, 3, 1]</code> · approach 2",
  "headers": ["Level", "Pieces"],
  "rows": [["Split","[5, 2] [3, 1]"],["Split","[5] [2] [3] [1]"],["Merge","[2, 5] [1, 3]"],["Merge","[1, 2, 3, 5] ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["Insertion sort", "O(n²)", "O(1)", "Tiny / nearly sorted"],
          ["Merge sort", "O(n log n)", "O(n)", "Guaranteed, stable"],
          ["3-way quick sort", "O(n log n) exp.", "O(log n)", "In place"]],
 "trigger": "Sort without built-ins → <b>merge sort</b> (guaranteed) or <b>randomised 3-way quick sort</b> (in place).",
 "edges": "All equal · already sorted · reversed · negatives.",
 "related": "#148 Sort List · #215 Kth Largest Element in an Array · #493 Reverse Pairs",
 "recall": "mergeSort(lo, mid), mergeSort(mid, hi), merge; or random pivot, 3-way partition, recurse outside the == block.",
}

SORT_LIST = {
 "id": "sort-list", "lc": 148, "title": "Sort List", "diff": "Medium",
 "tags": ["Merge sort", "Linked list"], "tech": "Split at the middle, merge sorted halves",
 "problem": ["Sort a linked list in ascending order.",
             "Merge sort suits linked lists: splitting is slow / fast pointers, and merging only relinks nodes. Bottom-up merge sort avoids recursion and meets the O(1)-space follow-up."],
 "bullets": ["0 ≤ n ≤ 5 · 10⁴.", "Follow-up: O(n log n) time, O(1) space."],
 "example": "4 → 2 → 1 → 3       → 1 → 2 → 3 → 4\n-1 → 5 → 3 → 4 → 0 → -1 → 0 → 3 → 4 → 5",
 "example_note": "Quick sort is a poor fit: no random access for pivots.",
 "approaches": [
  {"title": "Copy values, sort, write back", "time": "O(n log n)", "space": "O(n)",
   "intuition": "use an array for the sorting, then overwrite the node values in order.",
   "steps": ["vals = all values; sort.", "Walk again, assigning vals."],
   "note": "Moves values, not nodes, and uses O(n).",
   "code": """func sortList(_ head: ListNode?) -> ListNode? {
    var vals: [Int] = [], cur = head
    while let n = cur { vals.append(n.val); cur = n.next }
    vals.sort()
    cur = head
    for v in vals { cur!.val = v; cur = cur!.next }
    return head
}"""},
  {"title": "Top-down merge sort", "time": "O(n log n)", "space": "O(log n) stack",
   "intuition": "find the end of the first half with slow / fast, cut there, sort both halves recursively, and merge.",
   "steps": ["0 or 1 node → done.", "slow = end of the first half; cut.", "merge(sortList(left), sortList(right))."],
   "note": "fast starts at head.next so slow stops on the first half's last node.",
   "code": """func sortList(_ head: ListNode?) -> ListNode? {
    guard let head = head, head.next != nil else { return head }
    var slow = head, fast = head.next
    while fast?.next != nil {
        slow = slow.next!
        fast = fast?.next?.next
    }
    let second = slow.next
    slow.next = nil  // cut into two halves
    return merge(sortList(head), sortList(second))
}
func merge(_ a: ListNode?, _ b: ListNode?) -> ListNode? {
    let dummy = ListNode(0)
    var tail = dummy, a = a, b = b
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b
    return dummy.next
}"""},
  {"title": "Bottom-up merge sort", "time": "O(n log n)", "space": "O(1)",
   "intuition": "merge runs of size 1 into runs of 2, then 4, 8… Each pass walks the list once, cutting off two runs and appending their merge.",
   "steps": ["n = length; size = 1.", "Per pass: left = cut size nodes, right = cut size more; append merge(left, right).", "size *= 2 until size ≥ n."],
   "note": "No recursion at all: meets the O(1)-space follow-up.",
   "code": """func sortList(_ head: ListNode?) -> ListNode? {
    var n = 0, node = head
    while let x = node { n += 1; node = x.next }
    let dummy = ListNode(0, head)
    var size = 1
    while size < n {
        var tail = dummy, cur = dummy.next
        while cur != nil {
            let left = cur
            let right = split(left, size)
            cur = split(right, size)
            tail = mergeInto(tail, left, right)
        }
        size *= 2
    }
    return dummy.next
}
// cuts after k nodes and returns what follows
func split(_ head: ListNode?, _ k: Int) -> ListNode? {
    var node = head
    for _ in 1..<k { node = node?.next }
    let rest = node?.next
    node?.next = nil
    return rest
}
// appends merge(a, b) after tail; returns the new tail
func mergeInto(_ tail: ListNode, _ a: ListNode?,
               _ b: ListNode?) -> ListNode {
    var tail = tail, a = a, b = b
    while let x = a, let y = b {
        if x.val <= y.val { tail.next = x; a = x.next }
        else { tail.next = y; b = y.next }
        tail = tail.next!
    }
    tail.next = a ?? b
    while let next = tail.next { tail = next }
    return tail
}"""},
 ],
 "dry": {"intro": "<code>4 → 2 → 1 → 3</code> · approach 3",
  "headers": ["size", "Runs merged", "List"],
  "rows": [["1","[4]+[2], [1]+[3]","2 → 4 → 1 → 3"],["2","[2, 4]+[1, 3]","1 → 2 → 3 → 4"],["4","size ≥ n → stop","✓"]],
  "hit": 1},
 "side": [["Array sort", "O(n log n)", "O(n)", "Values only"],
          ["Top-down", "O(n log n)", "O(log n)", "Clearest"],
          ["Bottom-up", "O(n log n)", "O(1)", "Follow-up answer"]],
 "trigger": "Sort a linked list → <b>merge sort</b>; bottom-up for O(1) space.",
 "edges": "Empty · one node · already sorted · duplicates.",
 "related": "#21 Merge Two Sorted Lists · #912 Sort an Array · #147 Insertion Sort List",
 "recall": "slow / fast to split, sort halves, merge; or runs of size 1, 2, 4… merged pass by pass.",
}

KTH_LARGEST = {
 "id": "kth-largest-element", "lc": 215, "title": "Kth Largest Element in an Array", "diff": "Medium",
 "tags": ["Quickselect", "Counting"], "tech": "Partition, then keep only the side holding k",
 "problem": ["Return the k-th largest element (in sorted order, duplicates counted). Can you do better than sorting?",
             "Quickselect is quick sort that recurses into one side only: after partitioning, the target index lies in exactly one part."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ values ≤ 10⁴."],
 "example": "[3,2,1,5,6,4], k = 2        → 5\n[3,2,3,1,2,4,5,5,6], k = 4  → 4",
 "example_note": "The 4th largest of the second is 4 (6, 5, 5, 4).",
 "approaches": [
  {"title": "Sort descending", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort and index.",
   "steps": ["nums.sorted(by: &gt;)[k − 1]."],
   "note": "Sorts everything to find one element.",
   "code": """func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    nums.sorted(by: >)[k - 1]
}"""},
  {"title": "Counting over the value range", "time": "O(n + range)", "space": "O(range)",
   "intuition": "values lie in a small range (2 · 10⁴ + 1), so count them and walk down from the largest.",
   "steps": ["count[x − lo] += 1.", "From hi down: remaining −= count; ≤ 0 → answer."],
   "note": "Linear, but only because the range is small.",
   "code": """func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    let lo = nums.min()!, hi = nums.max()!
    var count = [Int](repeating: 0, count: hi - lo + 1)
    for x in nums { count[x - lo] += 1 }
    var remaining = k
    for v in stride(from: hi, through: lo, by: -1) {
        remaining -= count[v - lo]
        if remaining <= 0 { return v }
    }
    return lo
}"""},
  {"title": "Quickselect with a 3-way partition", "time": "O(n) expected", "space": "O(n) copy",
   "intuition": "the answer sits at index n − k of the sorted array. Partition around a random pivot into &lt; | == | &gt;; if the target index is inside ==, done; otherwise continue in the side that contains it.",
   "steps": ["target = n − k.", "3-way partition [lo, hi] around a random pivot.", "target &lt; lt → hi = lt − 1; target &gt; gt → lo = gt + 1; else return pivot."],
   "note": "Each step discards a part on average, so n + n/2 + n/4 + … = O(n).",
   "code": """func findKthLargest(_ nums: [Int], _ k: Int) -> Int {
    var a = nums, lo = 0, hi = nums.count - 1
    let target = nums.count - k  // index when sorted ascending
    while true {
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {
            if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }
            else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }
            else { i += 1 }
        }
        if target < lt { hi = lt - 1 }
        else if target > gt { lo = gt + 1 }
        else { return pivot }  // inside the == block
    }
}""",
   "why": "<b>Heap alternative:</b> a min-heap of size k gives O(n log k). Swift's standard library has no heap, so you'd write one (or use swift-collections' <code>Heap</code>)."},
 ],
 "dry": {"intro": "<code>[3,2,1,5,6,4]</code>, k = 2 (target index 4) · approach 3",
  "headers": ["Range", "Pivot", "After partition", "Next"],
  "rows": [["0…5","3","2 1 | 3 | 6 5 4 (lt = 2, gt = 2)","4 &gt; 2 → lo = 3"],["3…5","5","… 4 | 5 | 6 (lt = gt = 4)","target 4 inside → 5 ✓"]],
  "hit": 1, "mono": [2]},
 "side": [["Sort", "O(n log n)", "O(n)", "Simplest"],
          ["Counting", "O(n + range)", "O(range)", "Small value range"],
          ["Quickselect", "O(n) expected", "O(n)", "Default answer"]],
 "trigger": "k-th smallest / largest without full sorting → <b>quickselect</b> (or counting when values are bounded).",
 "edges": "k = 1 (max) · k = n (min) · all equal · duplicates around k.",
 "related": "#912 Sort an Array · #347 Top K Frequent Elements · #973 K Closest Points to Origin",
 "recall": "target = n − k; 3-way partition; go left if target &lt; lt, right if &gt; gt, else pivot.",
}

NICE_SUBSTRING = {
 "id": "longest-nice-substring", "lc": 1763, "title": "Longest Nice Substring", "diff": "Easy",
 "tags": ["Divide and conquer", "Set"], "tech": "Split at a letter whose other case is missing",
 "problem": ["A string is nice if every letter in it appears in both upper and lower case. Return the longest nice substring (the earliest one on ties), or \"\".",
             "A letter whose other case appears nowhere in s can't be part of any nice substring, so it splits the problem into the part before and the part after it."],
 "bullets": ["1 ≤ n ≤ 100; English letters."],
 "example": "\"YazaAay\" → \"aAa\"\n\"Bb\"      → \"Bb\"\n\"c\"       → \"\"\n\"dDzeE\"   → \"dD\"",
 "example_note": "\"dD\" and \"eE\" tie; the earlier one wins.",
 "approaches": [
  {"title": "Check every substring", "time": "O(n² · 26)", "space": "O(26)",
   "intuition": "for each substring longer than the best so far, check that every letter's other case is present.",
   "steps": ["For i, j: skip if not longer than best.", "Set of letters; nice if each has both cases."],
   "note": "Fine at n = 100.",
   "code": """func longestNiceSubstring(_ s: String) -> String {
    let c = Array(s)
    func isNice(_ t: ArraySlice<Character>) -> Bool {
        let set = Set(t)
        return set.allSatisfy {
            set.contains(Character($0.lowercased()))
                && set.contains(Character($0.uppercased()))
        }
    }
    var best = ""
    for i in c.indices {
        for j in i..<c.count where j - i + 1 > best.count
            && isNice(c[i...j]) {
            best = String(c[i...j])
        }
    }
    return best
}"""},
  {"title": "Divide at a breaking letter", "time": "O(n · 26) per level", "space": "O(n) recursion",
   "intuition": "if every letter in s has its partner, s itself is nice. Otherwise the first letter without a partner splits s; solve both sides and keep the longer (left on ties).",
   "steps": ["n &lt; 2 → \"\".", "Find a letter whose swapped case is absent.", "None → return s.", "Else best of the two sides."],
   "note": "Depth is bounded by the alphabet, so it's close to linear in practice.",
   "code": """func longestNiceSubstring(_ s: String) -> String {
    let c = Array(s)
    guard c.count >= 2 else { return "" }
    let set = Set(c)
    for (i, ch) in c.enumerated() {
        let other = Character(ch.isUppercase ? ch.lowercased()
                                             : ch.uppercased())
        if !set.contains(other) {  // ch splits the problem
            let left = longestNiceSubstring(String(c[..<i]))
            let right = longestNiceSubstring(String(c[(i + 1)...]))
            return left.count >= right.count ? left : right
        }
    }
    return s  // every letter has its partner
}"""},
 ],
 "dry": {"intro": "<code>\"YazaAay\"</code> · approach 2",
  "headers": ["Call", "Breaking letter", "Result"],
  "rows": [["\"YazaAay\"","Y (no y? \"y\" exists… Y has y) → z","split at z"],["\"Ya\"","Y? y absent here → split","\"\" and \"a\" → \"\""],["\"aAay\"","y","\"aAa\" is nice"],["Answer","","\"aAa\" ✓"]],
  "hit": 3},
 "side": [["All substrings", "O(n² · 26)", "O(26)", "n ≤ 100"],
          ["Divide and conquer", "≈ O(26 · n)", "O(n)", "Default answer"]],
 "trigger": "An element that <b>can't belong to any answer</b> → split around it and solve both sides.",
 "edges": "Single letter · whole string nice · ties (keep the left).",
 "related": "#395 Longest Substring with At Least K Repeating Characters · #1763 variants",
 "recall": "Find a letter without its other case; recurse left and right; none → whole string.",
}

REVERSE_PAIRS = {
 "id": "reverse-pairs", "lc": 493, "title": "Reverse Pairs", "diff": "Hard",
 "tags": ["Merge sort", "Counting", "Two pointers"], "tech": "Count across halves before merging",
 "problem": ["Count pairs i &lt; j with nums[i] &gt; 2 · nums[j].",
             "Merge sort makes both halves sorted before the merge. Then, for each left element, the right elements it beats form a prefix of the right half, and that prefix only grows as you move right through the left half."],
 "bullets": ["1 ≤ n ≤ 5 · 10⁴; values within 32-bit range.", "2 · nums[j] needs 64 bits (Swift's Int is fine)."],
 "example": "[1, 3, 2, 3, 1]    → 2\n[2, 4, 3, 5, 1]    → 3",
 "example_note": "First: (3, 1) at indices 1, 4 and 3, 4.",
 "approaches": [
  {"title": "Check every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "test every i &lt; j.",
   "steps": ["count += nums[i] &gt; 2 · nums[j]."],
   "note": "1.25 · 10⁹ pairs at the limit.",
   "code": """func reversePairs(_ nums: [Int]) -> Int {
    var count = 0
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] > 2 * nums[j] {
            count += 1
        }
    }
    return count
}"""},
  {"title": "Merge sort, counting across the halves", "time": "O(n log n)", "space": "O(n)",
   "intuition": "count inside each half recursively. Across halves (both sorted): for each i in the left half, advance j while a[i] &gt; 2 · a[j]; j − mid pairs. Then merge as usual.",
   "steps": ["count = left + right.", "j pointer over the right half, never moving back.", "Merge into tmp."],
   "note": "Counting and merging are separate loops: the counting condition isn't the merge order.",
   "code": """func reversePairs(_ nums: [Int]) -> Int {
    var a = nums, tmp = nums
    func sortCount(_ lo: Int, _ hi: Int) -> Int {  // a[lo..<hi]
        guard hi - lo > 1 else { return 0 }
        let mid = (lo + hi) / 2
        var count = sortCount(lo, mid) + sortCount(mid, hi)
        var j = mid
        for i in lo..<mid {  // both halves are sorted now
            while j < hi && a[i] > 2 * a[j] { j += 1 }
            count += j - mid
        }
""" + "\n".join("    " + ln for ln in MERGE_SNIPPET.replace("var i = lo, j = mid, k = lo", "var i = lo, k = lo; j = mid").split("\n")) + """
        return count
    }
    return sortCount(0, a.count)
}"""},
 ],
 "dry": {"intro": "<code>[1, 3, 2, 3, 1]</code> · approach 2",
  "headers": ["Halves (sorted)", "Cross pairs", "Running count"],
  "rows": [["[1] | [3]","0","0"],["[2] | [3, 1] → [1, 3]","2 &gt; 2? no","0"],["[1, 3] | [1, 2, 3]","3 &gt; 2·1 → 1","1"],["Inside [3, 1]","3 &gt; 2·1 → 1","2 ✓"]],
  "hit": 3},
 "side": [["All pairs", "O(n²)", "O(1)", "Brute force"],
          ["Merge sort count", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Count pairs i &lt; j with a condition comparing a[i] and a[j] → <b>merge sort</b>, count across halves while both are sorted.",
 "edges": "Negatives (2 · a[j] flips sense) · large values · n = 1.",
 "related": "#315 Count of Smaller Numbers After Self · #327 Count of Range Sum · #912 Sort an Array",
 "recall": "sortCount(left) + sortCount(right) + Σ (j − mid) with j advancing while a[i] &gt; 2a[j]; then merge.",
}

RANGE_SUM_COUNT = {
 "id": "count-of-range-sum", "lc": 327, "title": "Count of Range Sum", "diff": "Hard",
 "tags": ["Merge sort", "Prefix sum", "Two pointers"], "tech": "Count prefix pairs with pre[j] − pre[i] in range",
 "problem": ["Count the subarrays whose sum lies in [lower, upper].",
             "Subarray sum = pre[j] − pre[i] for i &lt; j. Sorting the prefix sums by merge sort lets you count, for each left prefix, the window of right prefixes that land in range."],
 "bullets": ["1 ≤ n ≤ 10⁵; values within 32-bit range."],
 "example": "[-2, 5, -1], [-2, 2] → 3\n[0], [0, 0]          → 1",
 "example_note": "Sums −2, −1 and 2 (the whole array) are in range.",
 "approaches": [
  {"title": "All pairs of prefix sums", "time": "O(n²)", "space": "O(n)",
   "intuition": "every pair i &lt; j of prefix sums is one subarray.",
   "steps": ["pre[0] = 0, …", "Count pre[j] − pre[i] in range."],
   "note": "5 · 10⁹ pairs at the limit.",
   "code": """func countRangeSum(_ nums: [Int], _ lower: Int,
                   _ upper: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var count = 0
    for i in pre.indices {
        for j in (i + 1)..<pre.count
        where (lower...upper).contains(pre[j] - pre[i]) {
            count += 1
        }
    }
    return count
}"""},
  {"title": "Merge sort on prefix sums", "time": "O(n log n)", "space": "O(n)",
   "intuition": "with both halves sorted, for each i in the left half the valid j in the right half form a window [a, b): a is the first with pre[a] − pre[i] ≥ lower, b the first with &gt; upper. Both only move forward as pre[i] grows.",
   "steps": ["Recurse on halves of pre.", "For each i: advance a and b; count += b − a.", "Merge."],
   "note": "Same skeleton as Reverse Pairs, with a two-sided window.",
   "code": """func countRangeSum(_ nums: [Int], _ lower: Int,
                   _ upper: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var tmp = pre
    func sortCount(_ lo: Int, _ hi: Int) -> Int {  // pre[lo..<hi]
        guard hi - lo > 1 else { return 0 }
        let mid = (lo + hi) / 2
        var count = sortCount(lo, mid) + sortCount(mid, hi)
        var a = mid, b = mid  // window of valid j
        for i in lo..<mid {
            while a < hi && pre[a] - pre[i] < lower { a += 1 }
            while b < hi && pre[b] - pre[i] <= upper { b += 1 }
            count += b - a
        }
        var p = lo, q = mid, k = lo  // merge
        while p < mid || q < hi {
            if q == hi || (p < mid && pre[p] <= pre[q]) {
                tmp[k] = pre[p]; p += 1
            } else {
                tmp[k] = pre[q]; q += 1
            }
            k += 1
        }
        for t in lo..<hi { pre[t] = tmp[t] }
        return count
    }
    return sortCount(0, pre.count)
}"""},
 ],
 "dry": {"intro": "<code>[−2, 5, −1]</code>, [−2, 2]: pre = <code>[0, −2, 3, 2]</code> · approach 2",
  "headers": ["Halves (sorted)", "Pairs in range", "count"],
  "rows": [["[0] | [−2]","−2 − 0 = −2 ✓","1"],["[3] | [2]","2 − 3 = −1 ✓","2"],["[−2, 0] | [2, 3]","from −2: none; from 0: 2 ✓","3 ✓"]],
  "hit": 2},
 "side": [["All prefix pairs", "O(n²)", "O(n)", "Brute force"],
          ["Merge sort window", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Count subarrays with sum in a range → <b>prefix sums</b> + merge sort with a <b>two-pointer window</b>.",
 "edges": "lower == upper · negatives · large sums (64-bit).",
 "related": "#493 Reverse Pairs · #560 Subarray Sum Equals K · #315 Count of Smaller Numbers After Self",
 "recall": "pre sums; in each merge, for each left i count right j with pre[j] − pre[i] ∈ [lower, upper] via two pointers.",
}

SORTS = [SORT_ARRAY, SORT_LIST, KTH_LARGEST]
DC = [NICE_SUBSTRING, REVERSE_PAIRS, RANGE_SUM_COUNT]

TOPIC = {
    "num": "16",
    "name": "Divide and Conquer",
    "slug": "divideconquer",
    "lead": "Divide and conquer splits a problem into independent halves, solves each recursively, and <b>combines</b> the answers. Merge sort and quick sort are the models: O(n log n) because there are log n levels and each does O(n) work. The powerful extension is <b>counting during the merge</b>: while both halves are sorted, pairs across the middle can be counted with two pointers.",
    "subtopics": [
        {"name": "Merge Sort and Quick Sort",
         "spot": "sort without built-ins, sort a linked list, or select the k-th element.",
         "move": "merge sort: split, recurse, merge with two pointers. Quick sort / select: random pivot, 3-way partition, recurse into the side you need.",
         "template": """func sort(_ lo: Int, _ hi: Int) {
    guard hi - lo > 1 else { return }
    let mid = (lo + hi) / 2
    sort(lo, mid); sort(mid, hi)
    merge(lo, mid, hi)  // two pointers
}""",
         "ids": [p["id"] for p in SORTS]},
        {"name": "Divide and Conquer Problems",
         "spot": "count pairs i &lt; j with a condition, or a breaking element that splits the problem.",
         "move": "recurse on halves, then count across the middle while both halves are sorted (pointers only move forward), then merge.",
         "template": """func count(_ lo: Int, _ hi: Int) -> Int {
    guard hi - lo > 1 else { return 0 }
    let mid = (lo + hi) / 2
    var c = count(lo, mid) + count(mid, hi)
    var j = mid
    for i in lo..<mid {
        while j < hi && cond(a[i], a[j]) {
            j += 1
        }
        c += j - mid
    }
    merge(lo, mid, hi)
    return c
}""",
         "ids": [p["id"] for p in DC]},
    ],
}

PROBLEMS = SORTS + DC
