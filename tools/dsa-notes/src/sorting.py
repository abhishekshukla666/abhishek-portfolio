# Sorting Algorithms notes: one main implementation per algorithm + variants worth knowing.

TOPIC = {
    "num": "S",
    "name": "Sorting Algorithms",
    "title": "Sorting Algorithms",
    "slug": "sorting",
    "kicker": "AlgoMaster · Sorting",
    "lead": "Eight algorithms, each with the one implementation worth writing on a whiteboard, a traced example, its costs, and the variants interviewers ask about. Know each one's best, average and worst time, its extra space, and whether it is stable.",
    "unit": "Algorithm",
    "mode": "algo",
    "labels": {"idea": "1 · The idea, in plain words", "example": "2 · Example", "dry": "4 · Dry run",
               "trigger": "7 · When to use", "edges": "Pitfalls", "related": "Practice"},
    "count_label": "algorithms",
    "cheat": {
        "headers": ["Algorithm", "Best", "Average", "Worst", "Space", "Stable", "In place"],
        "rows": [
            ["Bubble", "O(n)", "O(n²)", "O(n²)", "O(1)", "Yes", "Yes"],
            ["Selection", "O(n²)", "O(n²)", "O(n²)", "O(1)", "No", "Yes"],
            ["Insertion", "O(n)", "O(n²)", "O(n²)", "O(1)", "Yes", "Yes"],
            ["Merge", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Yes", "No"],
            ["Quick", "O(n log n)", "O(n log n)", "O(n²)", "O(log n)", "No", "Yes"],
            ["Heap", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "No", "Yes"],
            ["Cyclic (1…n only)", "O(n)", "O(n)", "O(n)", "O(1)", "—", "Yes"],
            ["Tim sort", "O(n)", "O(n log n)", "O(n log n)", "O(n)", "Yes", "No"],
        ],
        "note": "Bubble's O(n) best case needs the early exit; insertion and Tim sort hit O(n) on already-sorted input. Quick sort's space is its recursion stack.",
    },
}


def cells(vals, kinds, marks=None):
    marks = marks or {}
    out = []
    for i, (v, k) in enumerate(zip(vals, kinds)):
        out.append(f'<span class="cell"><i class="w">{marks.get(i, "")}</i><span class="c {k}">{v}</span><i class="r"></i></span>')
    return '<span class="mini tight">' + "".join(out) + "</span>"


def vis(before, after):
    b = "".join(f'<span class="c">{v}</span>' for v in before)
    a = "".join(f'<span class="c set">{v}</span>' for v in after)
    return b + '<span class="arrow">→</span>' + a


S = "set"

PROBLEMS = [
# ───────────────────────── 1 · Bubble sort
{
 "id": "bubble-sort", "badge": "Comparison sort", "title": "Bubble Sort", "diff": "Easy",
 "tags": ["Stable", "In place", "Adaptive"], "tech": "Swap adjacent pairs",
 "problem": ["Walk through the array comparing <b>neighbours</b>; swap any pair that is out of order. After each pass the <b>largest</b> remaining value has bubbled to the end. Stop when a pass makes no swap.",
             "Like bubbles in a glass of soda: the biggest one rises to the top first, then the next biggest, and so on."],
 "bullets": ["Stable: equal values are never swapped past each other.", "In place: O(1) extra space.", "Each pass fixes one more value at the end."],
 "example": "Input:  [5, 1, 4, 2, 8]\nOutput: [1, 2, 4, 5, 8]",
 "example_vis": vis([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
 "example_note": "Three passes: the third swaps nothing, so the loop stops.",
 "impl": {"title": "Swap neighbours, stop when a pass is clean", "time": "O(n²)", "space": "O(1)",
   "intuition": "each pass pushes the largest unsorted value to <code>end</code>. A <code>swapped</code> flag notices a pass with no swaps, which means the array is sorted.",
   "steps": ["<code>swapped = false</code> at the start of a pass.", "Swap any <code>a[j] &gt; a[j + 1]</code>; set the flag.", "<code>end -= 1</code>; stop on a clean pass."],
   "note": "The flag is what makes the best case O(n).",
   "code": """func bubbleSort<T: Comparable>(_ a: inout [T]) {
    var end = a.count - 1
    var swapped = true
    while swapped && end > 0 {
        swapped = false
        for j in 0..<end where a[j] > a[j + 1] {
            a.swapAt(j, j + 1)
            swapped = true
        }
        end -= 1
    }
}""",
   "why": "<b>Swift detail:</b> the <code>where</code> clause is checked on every iteration against the current array, so it sees swaps made earlier in the same pass."},
 "dry": {"intro": "a = <code>[5, 1, 4, 2, 8]</code>",
  "headers": ["Pass", "Comparisons", "Swaps", "Array after", "Next"],
  "rows": [["Start", "—", "—", cells([5,1,4,2,8], ["","","","",""]), "end = 4"],
           ["1", "4", "3", cells([1,4,2,5,8], ["","","","",S]), "end = 3"],
           ["2", "3", "1", cells([1,2,4,5,8], ["","","",S,S]), "end = 2"],
           ["3", "2", "0", cells([1,2,4,5,8], [S,S,S,S,S]), "clean pass → done ✓"]],
  "hit": 3, "legend": [("set", "In final position")], "mono": [1, 2, 4], "note": "Without the flag, a fourth pass would run for nothing."},
 "cx": {"best": "O(n)", "avg": "O(n²)", "worst": "O(n²)", "space": "O(1)", "stable": "Yes", "inplace": "Yes",
        "note": "Best case: already sorted, one clean pass. Worst case: reverse sorted, n(n − 1)/2 comparisons and swaps."},
 "variants": [
  {"name": "Shrink to the last swap", "text": "Everything after the last swap of a pass is already sorted, so jump the boundary straight there instead of moving it by one.",
   "code": "var lastSwap = 0  // set inside the swap\n// after the pass:\nend = lastSwap"},
  {"name": "Cocktail shaker sort", "text": "Alternate a left-to-right pass with a right-to-left pass. Small values near the end (\"turtles\") move left quickly instead of one slot per pass. Still O(n²)."},
 ],
 "trigger": "Tiny or nearly sorted arrays, checking sortedness in one pass, and teaching. Never for large or random data.",
 "edges": "<code>&gt;=</code> swaps equal values and breaks stability · forgetting the flag loses the O(n) best case · reverse-sorted input is the worst case.",
 "related": "#912 Sort an Array (bubble sort times out: a useful baseline) · #75 Sort Colors · #2418 Sort the People",
 "recall": "Swap neighbours that are out of order; the largest bubbles to the end each pass. Stop on a pass with no swap. O(n²) worst, O(n) best, stable, in place.",
},
# ───────────────────────── 2 · Selection sort
{
 "id": "selection-sort", "badge": "Comparison sort", "title": "Selection Sort", "diff": "Easy",
 "tags": ["Not stable", "In place", "≤ n − 1 swaps"], "tech": "Pick the minimum",
 "problem": ["Find the <b>smallest</b> value in the unsorted part and swap it to the <b>front</b> of that part. Repeat until the unsorted part is empty.",
             "Like picking the shortest student from the queue, sending them to the front, then picking the shortest of the rest."],
 "bullets": ["Not stable: the long-range swap can jump equal values.", "In place, and at most n − 1 swaps.", "Not adaptive: always n(n − 1)/2 comparisons."],
 "example": "Input:  [64, 25, 12, 22, 11]\nOutput: [11, 12, 22, 25, 64]",
 "example_vis": vis([64, 25, 12, 22, 11], [11, 12, 22, 25, 64]),
 "example_note": "Each pass fixes the next slot from the left.",
 "impl": {"title": "Swap the minimum to the front", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each position i, scan the rest for the smallest value and swap it into i. The prefix <code>a[0..&lt;i]</code> is always sorted and final.",
   "steps": ["<code>minIndex = i</code>.", "Scan j &gt; i for a smaller value.", "<code>swapAt(i, minIndex)</code>."],
   "note": "Same work whether the input is sorted or not.",
   "code": """func selectionSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    for i in 0..<n {
        var minIndex = i
        for j in (i + 1)..<n where a[j] < a[minIndex] {
            minIndex = j
        }
        a.swapAt(i, minIndex)
    }
}""",
   "why": "<b>Why it's unstable:</b> [2ᵃ, 2ᵇ, 1] → swapping 2ᵃ with 1 gives [1, 2ᵇ, 2ᵃ]. The two 2s changed order."},
 "dry": {"intro": "a = <code>[64, 25, 12, 22, 11]</code>",
  "headers": ["i", "Minimum found", "Swap", "Array after"],
  "rows": [["0", "11 at index 4", "swapAt(0, 4)", cells([11,25,12,22,64], [S,"","","",""])],
           ["1", "12 at index 2", "swapAt(1, 2)", cells([11,12,25,22,64], [S,S,"","",""])],
           ["2", "22 at index 3", "swapAt(2, 3)", cells([11,12,22,25,64], [S,S,S,"",""])],
           ["3", "25 at index 3", "no-op", cells([11,12,22,25,64], [S,S,S,S,""])],
           ["4", "last value", "—", cells([11,12,22,25,64], [S,S,S,S,S]) + " ✓"]],
  "hit": 4, "legend": [("set", "In final position")], "mono": [1, 2], "note": "Comparisons per pass: 4, 3, 2, 1, the same for any input."},
 "cx": {"best": "O(n²)", "avg": "O(n²)", "worst": "O(n²)", "space": "O(1)", "stable": "No", "inplace": "Yes",
        "note": "Always n(n − 1)/2 comparisons, but at most n − 1 swaps: the fewest writes of any simple sort."},
 "variants": [
  {"name": "Stable selection sort", "text": "The swap breaks stability. Remove the minimum and insert it at i instead, shifting the values in between. Stable, but O(n²) moves.",
   "code": "let minValue = a.remove(at: minIndex)\na.insert(minValue, at: i)"},
  {"name": "Min and max per pass", "text": "Find both the minimum and the maximum in one scan and place both, shrinking the window from both ends. Half the passes, same O(n²)."},
  {"name": "Heap sort", "text": "Heap sort is selection sort where a heap finds the maximum in O(log n) instead of an O(n) scan. That one change gives O(n log n)."},
 ],
 "trigger": "When <b>writes are expensive</b> (flash memory, large records) and n is small: it never makes more than n − 1 swaps. Otherwise prefer insertion sort.",
 "edges": "Not stable · not adaptive: sorted input costs the same · the inner range <code>(i + 1)..&lt;n</code> is empty on the last pass, which is fine.",
 "related": "#215 Kth Largest Element (partial selection idea) · #912 Sort an Array · #1051 Height Checker",
 "recall": "For each i: find the minimum of the rest, swap it to i. Always O(n²) comparisons, at most n − 1 swaps, not stable, in place.",
},
# ───────────────────────── 3 · Insertion sort
{
 "id": "insertion-sort", "badge": "Comparison sort", "title": "Insertion Sort", "diff": "Easy",
 "tags": ["Stable", "In place", "Adaptive", "Online"], "tech": "Grow a sorted prefix",
 "problem": ["Keep a <b>sorted prefix</b>. Take the next value and slide it left past every larger value until it fits.",
             "Like sorting playing cards in your hand: pick up a card and slide it into place among the cards you already hold."],
 "bullets": ["Stable and in place.", "Adaptive: O(n + number of inversions), so nearly sorted input is fast.", "Online: it can sort values as they arrive."],
 "example": "Input:  [12, 11, 13, 5, 6]\nOutput: [5, 6, 11, 12, 13]",
 "example_vis": vis([12, 11, 13, 5, 6], [5, 6, 11, 12, 13]),
 "example_note": "Hybrid sorts, Tim sort included, use it for short runs because it's so fast on small inputs.",
 "impl": {"title": "Hold the key, shift, write once", "time": "O(n²)", "space": "O(1)",
   "intuition": "lift the value out as <code>key</code>, shift every larger value in the prefix one slot right, then drop the key into the gap.",
   "steps": ["<code>key = a[i]</code>.", "While <code>a[j] &gt; key</code>: <code>a[j + 1] = a[j]</code>.", "<code>a[j + 1] = key</code>."],
   "note": "One write per shift instead of a 3-write swap.",
   "code": """func insertionSort<T: Comparable>(_ a: inout [T]) {
    for i in a.indices.dropFirst() {
        let key = a[i]
        var j = i - 1
        while j >= 0 && a[j] > key {
            a[j + 1] = a[j]  // shift right
            j -= 1
        }
        a[j + 1] = key
    }
}""",
   "why": "<b>Why <code>&gt;</code> and not <code>&gt;=</code>?</b> Stopping at an equal value leaves the key <i>after</i> it, which keeps equal values in their original order."},
 "dry": {"intro": "a = <code>[12, 11, 13, 5, 6]</code> · green = sorted prefix, blue = where the key landed",
  "headers": ["i", "key", "Shifted right", "Array after"],
  "rows": [["1", "11", "12", cells([11,12,13,5,6], ["cur",S,"","",""])],
           ["2", "13", "—", cells([11,12,13,5,6], [S,S,"cur","",""])],
           ["3", "5", "13, 12, 11", cells([5,11,12,13,6], ["cur",S,S,S,""])],
           ["4", "6", "13, 12, 11", cells([5,6,11,12,13], [S,"cur",S,S,S]) + " ✓"]],
  "hit": 3, "legend": [("set", "Sorted prefix"), ("cur", "Key just inserted")], "mono": [1, 2], "note": "i = 2 costs one comparison: 13 is already bigger than everything before it."},
 "cx": {"best": "O(n)", "avg": "O(n²)", "worst": "O(n²)", "space": "O(1)", "stable": "Yes", "inplace": "Yes",
        "note": "Work = n + number of inversions (pairs out of order). Sorted input has none; reverse-sorted has n(n − 1)/2."},
 "variants": [
  {"name": "Binary insertion sort", "text": "The prefix is sorted, so binary-search the slot: O(n log n) comparisons, still O(n²) moves. Tim sort uses it for short runs. Use <code>&lt;=</code> to land after equal values.",
   "code": "var lo = 0, hi = i  // first index with a[idx] > key\nwhile lo < hi {\n    let mid = (lo + hi) / 2\n    if a[mid] <= key { lo = mid + 1 } else { hi = mid }\n}"},
  {"name": "Shell sort", "text": "Run insertion sort on elements a gap apart (for example n/2, n/4, …, 1). Far-away values move early, so the final gap-1 pass has little to do. Not stable."},
  {"name": "Linked lists (#147)", "text": "No shifting needed: unlink the node and splice it into the sorted part. A dummy head makes inserting at the front easy."},
 ],
 "trigger": "Small n (up to roughly 16–64), <b>nearly sorted</b> data, or values arriving one at a time. It's the base case inside hybrid sorts.",
 "edges": "<code>&gt;=</code> breaks stability · check <code>j &gt;= 0</code> before reading <code>a[j]</code> · reverse-sorted input is the worst case.",
 "related": "#147 Insertion Sort List · #912 Sort an Array · #57 Insert Interval",
 "recall": "Lift key = a[i]; shift bigger values right; drop the key into the gap. O(n²) worst, O(n) on sorted input, stable, in place, online.",
},
# ───────────────────────── 4 · Merge sort
{
 "id": "merge-sort", "badge": "Divide and conquer", "title": "Merge Sort", "diff": "Medium",
 "tags": ["Stable", "O(n) extra", "Always n log n"], "tech": "Split, sort, merge",
 "problem": ["<b>Split</b> the array in half, sort each half, then <b>merge</b> the two sorted halves by repeatedly taking the smaller front value.",
             "Like merging two sorted piles of exam papers: compare the top sheets and always take the smaller one."],
 "bullets": ["Stable when ties take from the left half.", "O(n log n) in every case: log n levels, O(n) merge work per level.", "Needs O(n) extra space for arrays; O(1) for linked lists."],
 "example": "Input:  [38, 27, 43, 3, 9, 82, 10]\nOutput: [3, 9, 10, 27, 38, 43, 82]",
 "example_note": "The split always halves the array, so the work never degrades like quick sort's can.",
 "impl": {"title": "Top-down with one shared buffer", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort index ranges of the original array, and reuse <b>one</b> buffer for every merge instead of allocating new arrays at each level.",
   "steps": ["Allocate <code>buffer</code> once.", "Recurse on <code>lo..&lt;mid</code> and <code>mid..&lt;hi</code>.", "Merge into the buffer (left on ties), copy back."],
   "note": "One allocation for the whole sort.",
   "code": """func mergeSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    var buffer = a
    sortRange(&a, &buffer, 0, n)
}

private func sortRange<T: Comparable>(
    _ a: inout [T], _ buf: inout [T], _ lo: Int, _ hi: Int
) {
    guard hi - lo > 1 else { return }
    let mid = (lo + hi) / 2
    sortRange(&a, &buf, lo, mid)
    sortRange(&a, &buf, mid, hi)
    var i = lo, j = mid
    for k in lo..<hi {
        if j >= hi || (i < mid && a[i] <= a[j]) {
            buf[k] = a[i]; i += 1  // <= keeps it stable
        } else {
            buf[k] = a[j]; j += 1
        }
    }
    for k in lo..<hi { a[k] = buf[k] }
}""",
   "why": "<b>Why <code>let n = a.count</code> first?</b> Writing <code>sortRange(&amp;a, &amp;buffer, 0, a.count)</code> reads <code>a</code> while it's being passed <code>inout</code>, which Swift's exclusivity checking rejects."},
 "dry": {"intro": "a = <code>[38, 27, 43, 3, 9, 82, 10]</code> · merges in the order the recursion runs them",
  "headers": ["#", "Left run", "Right run", "Merged"],
  "rows": [["1", "[38] → split [27] [43]", "—", "[27 43]"],
           ["2", "[38]", "[27 43]", "[27 38 43]"],
           ["3", "[3]", "[9]", "[3 9]"],
           ["4", "[82]", "[10]", "[10 82]"],
           ["5", "[3 9]", "[10 82]", "[3 9 10 82]"],
           ["6", "[27 38 43]", "[3 9 10 82]", "[3 9 10 27 38 43 82] ✓"]],
  "hit": 5, "mono": [1, 2, 3], "note": "Merge 1 joins [27] and [43]; the first split was [38 27 43] | [3 9 82 10]."},
 "cx": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "space": "O(n)", "stable": "Yes", "inplace": "No",
        "note": "⌈log₂ n⌉ levels of halving, and each level merges all n values once. Input order never changes that."},
 "variants": [
  {"name": "Bottom-up (no recursion)", "text": "Merge runs of width 1, 2, 4, 8, …, swapping the source and destination buffers each round so nothing is copied back. No call stack; Tim sort merges the same way."},
  {"name": "Linked lists (#148)", "text": "Find the middle with slow and fast pointers, sort both halves, merge by relinking nodes. No buffer, so O(1) extra space besides recursion. The go-to sort for lists."},
  {"name": "Counting during the merge", "text": "When a right-run value is taken before left values remain, it is smaller than all of them. Counting those during the merge solves inversion problems (#315, #493) in O(n log n)."},
 ],
 "trigger": "You need a <b>stable</b>, guaranteed O(n log n) sort; sorting <b>linked lists</b>; external sorting of data that doesn't fit in memory; counting inversions during the merge.",
 "edges": "<code>&lt;</code> instead of <code>&lt;=</code> in the merge breaks stability · forgetting the leftovers of one run · reading <code>a.count</code> in the same call as <code>&amp;a</code> · recursion depth is only log n.",
 "related": "#148 Sort List · #88 Merge Sorted Array · #315 Count of Smaller Numbers After Self · #493 Reverse Pairs",
 "recall": "Split in half, sort both, merge by taking the smaller front (left on ties). log n levels × O(n) merge = O(n log n) always. Stable, O(n) extra.",
},
# ───────────────────────── 5 · Quick sort
{
 "id": "quick-sort", "badge": "Divide and conquer", "title": "Quick Sort", "diff": "Medium",
 "tags": ["Not stable", "In place", "Partition"], "tech": "Partition around a pivot",
 "problem": ["Pick a <b>pivot</b>. <b>Partition</b> the array so smaller values sit left of it and larger values right of it; the pivot is now in its final place. Recurse on both sides.",
             "Like splitting a class by height around one student: shorter to the left, taller to the right, then repeat inside each group."],
 "bullets": ["Not stable; in place with an O(log n) stack on average.", "Average O(n log n); worst O(n²) when pivots are always the min or max.", "Usually the fastest in practice: tight loops, cache-friendly."],
 "example": "Input:  [10, 80, 30, 90, 40, 50, 70]\nOutput: [10, 30, 40, 50, 70, 80, 90]",
 "example_note": "With pivot 70, one partition puts 70 at index 4 for good.",
 "impl": {"title": "Random pivot + Lomuto partition", "time": "O(n log n) avg", "space": "O(log n)",
   "intuition": "move a random value to the end as the pivot. <code>i</code> marks where the next smaller value goes; scan with <code>j</code> and swap smaller values to <code>i</code>. Finally swap the pivot into <code>i</code>.",
   "steps": ["Random index ↔ <code>hi</code>; <code>pivot = a[hi]</code>.", "<code>a[j] &lt; pivot</code> → <code>swapAt(i, j)</code>, i += 1.", "<code>swapAt(i, hi)</code>; recurse on both sides."],
   "note": "The random pivot makes the O(n²) case vanishingly unlikely, even on sorted input.",
   "code": """func quickSort<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ hi: Int
) {
    guard lo < hi else { return }
    let p = lomutoPartition(&a, lo, hi)
    quickSort(&a, lo, p - 1)
    quickSort(&a, p + 1, hi)
}

func lomutoPartition<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ hi: Int
) -> Int {
    a.swapAt(Int.random(in: lo...hi), hi)  // random pivot
    let pivot = a[hi]
    var i = lo  // next slot for a value < pivot
    for j in lo..<hi where a[j] < pivot {
        a.swapAt(i, j)
        i += 1
    }
    a.swapAt(i, hi)
    return i
}
// call: quickSort(&a, 0, a.count - 1)""",
   "why": "<b>Staff-level point:</b> recursing on the smaller side and looping on the larger one caps the stack at O(log n) even in bad cases. Introsort, Swift's sort before Swift 5, also switched to heap sort when recursion got too deep."},
 "dry": {"intro": "a = <code>[10, 80, 30, 90, 40, 50, 70]</code>; suppose the random pick is 70, already at the end · green = values &lt; pivot, amber = pivot",
  "headers": ["j", "a[j] &lt; 70?", "Action", "i after", "Array after"],
  "rows": [["0", "10 yes", "swapAt(0, 0)", "1", cells([10,80,30,90,40,50,70], [S,"","","","","","piv"])],
           ["1", "80 no", "—", "1", cells([10,80,30,90,40,50,70], [S,"cur","","","","","piv"])],
           ["2", "30 yes", "swapAt(1, 2)", "2", cells([10,30,80,90,40,50,70], [S,S,"","","","","piv"])],
           ["3", "90 no", "—", "2", cells([10,30,80,90,40,50,70], [S,S,"","cur","","","piv"])],
           ["4", "40 yes", "swapAt(2, 4)", "3", cells([10,30,40,90,80,50,70], [S,S,S,"","","","piv"])],
           ["5", "50 yes", "swapAt(3, 5)", "4", cells([10,30,40,50,80,90,70], [S,S,S,S,"","","piv"])],
           ["end", "—", "swapAt(4, 6)", "pivot at 4", cells([10,30,40,50,70,90,80], [S,S,S,S,"piv","",""]) + " ✓"]],
  "hit": 6, "legend": [("set", "Smaller than pivot"), ("piv", "Pivot"), ("cur", "Larger, skipped")], "mono": [1, 2, 3],
  "note": "Recursion continues on [10, 30, 40, 50] and [90, 80]."},
 "cx": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n²)", "space": "O(log n)", "stable": "No", "inplace": "Yes",
        "note": "Balanced splits give log n levels of O(n) partitioning. Always picking the min or max gives n levels: O(n²). A random pivot makes that astronomically unlikely."},
 "variants": [
  {"name": "Hoare partition", "text": "Two pointers move inward and swap pairs that are on the wrong side. About a third as many swaps as Lomuto; the pivot doesn't end at a fixed index.",
   "code": "let pivot = a[lo + (hi - lo) / 2]\nvar i = lo, j = hi\nwhile i <= j {\n    while a[i] < pivot { i += 1 }\n    while a[j] > pivot { j -= 1 }\n    if i <= j { a.swapAt(i, j); i += 1; j -= 1 }\n}\n// recurse on lo...j and i...hi"},
  {"name": "3-way partition (Dutch flag)", "text": "Split into &lt;, ==, &gt; the pivot. Duplicates of the pivot are finished in one pass, so inputs with many equal keys stay fast. This is #75 Sort Colors.",
   "code": "var lt = lo, i = lo + 1, gt = hi  // pivot = a[lo]\nwhile i <= gt {\n    if a[i] < pivot { a.swapAt(lt, i); lt += 1; i += 1 }\n    else if a[i] > pivot { a.swapAt(i, gt); gt -= 1 }\n    else { i += 1 }\n}\n// recurse on lo..<lt and (gt + 1)...hi"},
  {"name": "Quickselect", "text": "To find the kth smallest, partition once and recurse into the one side that contains index k. O(n) on average (#215)."},
 ],
 "trigger": "General in-memory sorting when stability doesn't matter. Its <b>partition</b> step alone solves kth-element problems (quickselect, O(n) average).",
 "edges": "A fixed end pivot on sorted input → O(n²) and deep recursion · many duplicates → use 3-way · <code>lo &lt; hi</code> guard on empty ranges · not stable.",
 "related": "#215 Kth Largest Element (quickselect) · #75 Sort Colors (3-way partition) · #912 Sort an Array · #973 K Closest Points to Origin",
 "recall": "Random pivot to the end, partition (smaller left, larger right), pivot into place, recurse both sides. O(n log n) average, O(n²) worst, in place, not stable.",
},
# ───────────────────────── 6 · Heap sort
{
 "id": "heap-sort", "badge": "Selection with a heap", "title": "Heap Sort", "diff": "Medium",
 "tags": ["Not stable", "In place", "Always n log n"], "tech": "Max-heap, extract to the end",
 "problem": ["Turn the array into a <b>max-heap</b> (every parent ≥ its children). Swap the root, the maximum, to the end; shrink the heap by one; <b>sift</b> the new root down. Repeat.",
             "Like a knockout tournament: the champion retires to the end of the line, and only one path of the bracket is replayed to find the next champion."],
 "bullets": ["Not stable; in place with O(1) extra space.", "O(n log n) in every case, with no bad inputs.", "Children of i sit at 2i + 1 and 2i + 2; its parent at (i − 1) / 2."],
 "example": "Input:  [4, 10, 3, 5, 1]\nOutput: [1, 3, 4, 5, 10]",
 "example_note": "After building the heap the array is [10, 5, 3, 4, 1]: the max is at index 0.",
 "impl": {"title": "Floyd heapify + extract", "time": "O(n log n)", "space": "O(1)",
   "intuition": "build the heap by sifting <b>down</b> from the last parent back to the root. Then n − 1 times: swap the max to the end, shrink the heap, sift the new root down.",
   "steps": ["For i = n/2 − 1 down to 0: <code>siftDown(i, n)</code>.", "Swap root with <code>end</code>.", "<code>siftDown(0, end)</code>."],
   "note": "The heap occupies <code>a[0..&lt;end]</code>; the sorted tail grows from the right.",
   "code": """func heapSort<T: Comparable>(_ a: inout [T]) {
    let n = a.count
    for i in stride(from: n / 2 - 1, through: 0, by: -1) {
        siftDown(&a, i, n)  // heapify: O(n) total
    }
    for end in stride(from: n - 1, to: 0, by: -1) {
        a.swapAt(0, end)    // max to its final slot
        siftDown(&a, 0, end)
    }
}

func siftDown<T: Comparable>(
    _ a: inout [T], _ start: Int, _ end: Int
) {
    var parent = start
    while true {
        let l = 2 * parent + 1, r = l + 1
        var largest = parent
        if l < end && a[l] > a[largest] { largest = l }
        if r < end && a[r] > a[largest] { largest = r }
        if largest == parent { return }
        a.swapAt(parent, largest)
        parent = largest
    }
}""",
   "why": "<b>Why is the build O(n)?</b> Half the nodes are leaves (0 moves), a quarter move at most 1 level, an eighth at most 2… The sum n/4 · 1 + n/8 · 2 + … stays under n."},
 "dry": {"intro": "a = <code>[4, 10, 3, 5, 1]</code> · green = sorted tail, blue = heap root",
  "headers": ["Phase", "Action", "Array after"],
  "rows": [["Heapify", "i = 1: 10 ≥ children 5, 1 → no change", cells([4,10,3,5,1], ["","","","",""])],
           ["Heapify", "i = 0: 4 sinks past 10, then past 5", cells([10,5,3,4,1], ["cur","","","",""])],
           ["Extract", "10 to the end; 1 sinks past 5, 4", cells([5,4,3,1,10], ["cur","","","",S])],
           ["Extract", "5 to the end; 1 sinks past 4", cells([4,1,3,5,10], ["cur","","",S,S])],
           ["Extract", "4 to the end; 3 stays", cells([3,1,4,5,10], ["cur","",S,S,S])],
           ["Extract", "3 to the end", cells([1,3,4,5,10], [S,S,S,S,S]) + " ✓"]],
  "hit": 5, "legend": [("set", "Sorted tail"), ("cur", "Heap root")], "mono": [9], "note": "The heap shrinks by one each extract; the sorted tail grows from the right."},
 "cx": {"best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "space": "O(1)", "stable": "No", "inplace": "Yes",
        "note": "O(n) to build, then n − 1 extracts at O(log n) each. No input can make it worse, and it never allocates."},
 "variants": [
  {"name": "Build by sifting up", "text": "Insert values one by one, sifting each <b>up</b>. Correct, but the build costs O(n log n) instead of O(n). A classic follow-up: \"can you build the heap faster?\""},
  {"name": "Sift down with a hole", "text": "Lift the value out, move bigger children up into the hole, write the value once at the end: one write per level instead of a 3-write swap.",
   "code": "let value = a[start]; var hole = start\n// while a bigger child exists:\n//   a[hole] = a[child]; hole = child\na[hole] = value"},
  {"name": "Heaps for top-k", "text": "A min-heap of size k keeps the k largest values seen so far in O(n log k). Swift has no built-in heap; swift-collections ships <code>Heap</code>."},
 ],
 "trigger": "You need a <b>guaranteed</b> O(n log n) with <b>O(1) extra space</b> (embedded code, introsort's fallback). The heap itself powers top-k and streaming problems.",
 "edges": "Child indices 2i + 1, 2i + 2 (0-based) · forgetting to shrink <code>end</code> · start heapify at n/2 − 1 · usually slower than quick sort because jumps to children hurt the cache.",
 "related": "#215 Kth Largest Element · #347 Top K Frequent Elements · #1046 Last Stone Weight · #912 Sort an Array",
 "recall": "Heapify from n/2 − 1 down (O(n)). Then n − 1 times: swap root to end, shrink, sift down. O(n log n) always, O(1) space, not stable.",
},
# ───────────────────────── 7 · Cyclic sort
{
 "id": "cyclic-sort", "badge": "Index placement", "title": "Cyclic Sort", "diff": "Medium",
 "tags": ["Values 1…n", "In place", "O(n)"], "tech": "Send each value home",
 "problem": ["When the values are exactly <b>1…n</b> (or 0…n − 1), value v belongs at index <b>v − 1</b>. Keep swapping the current value to its home until the right value arrives.",
             "Like hotel guests holding room numbers: keep sending whoever is in room i to their own room until room i's guest shows up."],
 "bullets": ["O(n) time, O(1) space: values are used as addresses, not compared.", "Only works when values map to indices.", "The engine behind missing-number and duplicate problems."],
 "example": "Input:  [3, 1, 5, 4, 2]\nOutput: [1, 2, 3, 4, 5]",
 "example_vis": vis([3, 1, 5, 4, 2], [1, 2, 3, 4, 5]),
 "example_note": "Every value ends at index value − 1.",
 "impl": {"title": "Swap each value home", "time": "O(n)", "space": "O(1)",
   "intuition": "at index i, if the value isn't home, swap it home; the value that comes back gets the same treatment. Move on only when index i is settled.",
   "steps": ["<code>home = a[i] - 1</code>.", "<code>a[i] != a[home]</code> → swap.", "Else → <code>i += 1</code>."],
   "note": "Each swap seats one value for good: at most n − 1 swaps, plus n steps of i.",
   "code": """func cyclicSort(_ a: inout [Int]) {
    var i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[i] != a[home] {
            a.swapAt(i, home)  // send a[i] to its room
        } else {
            i += 1             // home, or a duplicate
        }
    }
}""",
   "why": "<b>Why compare values, not <code>i != home</code>?</b> With duplicates the home slot can already hold an equal value; comparing indices would swap the two copies forever."},
 "dry": {"intro": "a = <code>[3, 1, 5, 4, 2]</code> · green = value at its home index",
  "headers": ["i", "a[i]", "home", "Action", "Array after"],
  "rows": [["0", "3", "2", "swapAt(0, 2)", cells([5,1,3,4,2], ["","",S,S,""])],
           ["0", "5", "4", "swapAt(0, 4)", cells([2,1,3,4,5], ["","",S,S,S])],
           ["0", "2", "1", "swapAt(0, 1)", cells([1,2,3,4,5], [S,S,S,S,S])],
           ["0 … 4", "—", "—", "all home → i += 1 each", "done ✓"]],
  "hit": 3, "legend": [("set", "At home index")], "mono": [1, 2, 3], "note": "Three swaps fixed all five values; i never moved until index 0 was settled."},
 "cx": {"best": "O(n)", "avg": "O(n)", "worst": "O(n)", "space": "O(1)", "stable": "—", "inplace": "Yes",
        "note": "At most n − 1 swaps (each places a value for good) plus n increments of i. Beats the O(n log n) comparison-sort limit because it doesn't compare."},
 "variants": [
  {"name": "Values 0…n − 1", "text": "Value v lives at index v: use <code>home = a[i]</code>. #268 Missing Number is this with one value out of range."},
  {"name": "Find what's missing or repeated", "text": "Skip values outside 1…n during placement, then scan: index i holding the wrong value means i + 1 is missing and <code>a[i]</code> is a duplicate.",
   "code": "for i in a.indices where a[i] != i + 1 {\n    // i + 1 is missing; a[i] is a duplicate\n}"},
  {"name": "First Missing Positive", "text": "Arrays #10 is this loop plus a range check <code>1 ≤ a[i] ≤ n</code>, because the input can hold anything."},
 ],
 "trigger": "Values in <b>1…n or 0…n − 1</b> and the question asks for a <b>missing</b>, <b>duplicate</b> or <b>misplaced</b> number in O(n) time and O(1) space.",
 "edges": "Values outside the range crash on <code>a[home]</code>: skip them in variants · duplicates need the value comparison · 0-based ranges use <code>home = a[i]</code>.",
 "related": "#268 Missing Number · #448 Find All Numbers Disappeared · #442 Find All Duplicates · #287 Find the Duplicate Number · #41 First Missing Positive",
 "recall": "home = a[i] − 1. If a[i] != a[home], swap; otherwise i += 1. Then scan for the index holding the wrong value. O(n), O(1).",
},
# ───────────────────────── 8 · Tim sort
{
 "id": "tim-sort", "badge": "Hybrid: insertion + merge", "title": "Tim Sort", "diff": "Hard",
 "tags": ["Stable", "Adaptive", "Swift's sort()"], "tech": "Natural runs, then merge",
 "problem": ["Real data often contains stretches that are already in order. Tim sort finds these <b>runs</b>, extends short ones to a minimum length with <b>insertion sort</b>, then <b>merges</b> runs like merge sort.",
             "Like tidying bookshelves where some shelves are already in order: keep those as they are, fix the short messy bits, then merge shelves together."],
 "bullets": ["Stable; O(n) on sorted input, O(n log n) worst case, O(n) extra space.", "Descending runs are reversed, but only <b>strictly</b> descending ones, to stay stable.", "Swift's <code>sort()</code> has been a modified Tim sort since Swift 5."],
 "example": "Input:  [1, 2, 3, 9, 8, 7, 4, 5, 6]\nRuns:   [1 2 3 9] [8 7 4 ↘] [5 6]\nOutput: [1, 2, 3, 4, 5, 6, 7, 8, 9]",
 "example_note": "The descending run 8, 7, 4 is reversed to 4, 7, 8 in place: no comparisons wasted.",
 "impl": {"title": "Natural runs + insertion + merge", "time": "O(n log n)", "space": "O(n)",
   "intuition": "scan for runs that are ascending, or strictly descending (reverse those). Extend short runs to <code>minRun</code> with insertion sort, then merge neighbouring runs until one is left.",
   "steps": ["Find a run; reverse it if strictly descending.", "Extend it to <code>minRun</code> with insertion sort.", "Merge neighbours pairwise until one run."],
   "note": "Sorted input is a single run: O(n), no merging. Helpers below.",
   "code": """func timSort<T: Comparable>(
    _ a: inout [T], minRun: Int = 32
) {
    let n = a.count
    var runs: [Range<Int>] = []
    var lo = 0
    while lo < n {
        var hi = lo + 1
        if hi < n && a[hi] < a[lo] {  // strictly descending
            while hi < n && a[hi] < a[hi - 1] { hi += 1 }
            a[lo..<hi].reverse()
        } else {
            while hi < n && a[hi] >= a[hi - 1] { hi += 1 }
        }
        let end = min(max(hi, lo + minRun), n)
        insertionSort(&a, lo, end)  // extend short runs
        runs.append(lo..<end)
        lo = end
    }
    while runs.count > 1 {
        var next: [Range<Int>] = []
        for k in stride(from: 0, to: runs.count, by: 2) {
            guard k + 1 < runs.count else {
                next.append(runs[k]); continue
            }
            let l = runs[k], r = runs[k + 1]
            merge(&a, l.lowerBound, l.upperBound, r.upperBound)
            next.append(l.lowerBound..<r.upperBound)
        }
        runs = next
    }
}""",
   "extra_code": """func insertionSort<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ hi: Int
) {
    guard hi - lo > 1 else { return }
    for i in (lo + 1)..<hi {
        let key = a[i]
        var j = i - 1
        while j >= lo && a[j] > key {
            a[j + 1] = a[j]
            j -= 1
        }
        a[j + 1] = key
    }
}

func merge<T: Comparable>(
    _ a: inout [T], _ lo: Int, _ mid: Int, _ hi: Int
) {
    let left = Array(a[lo..<mid])  // copy only the left run
    var i = 0, j = mid, k = lo
    while i < left.count {
        if j < hi && a[j] < left[i] {
            a[k] = a[j]; j += 1
        } else {
            a[k] = left[i]; i += 1  // ties take left: stable
        }
        k += 1
    }
}""",
   "extra_caption": "Helpers: insertion sort on a range, and a stable merge that copies only the left run",
   "why": "<b>Why copy only the left run?</b> Right-run values are read just before they are overwritten, so the merge needs a buffer the size of one run, not the whole array. Real Tim sort copies whichever run is smaller."},
 "dry": {"title": "4 · Dry run (minRun = 4)", "intro": "a = <code>[1, 2, 3, 9, 8, 7, 4, 5, 6]</code> · brackets show the runs",
  "headers": ["Step", "What happens", "Array after"],
  "rows": [["Run 1", "1, 2, 3, 9 ascending; length 4 = minRun", "[1 2 3 9] 8 7 4 5 6"],
           ["Run 2", "8, 7, 4 strictly descending → reverse to 4, 7, 8; extend with 5 by insertion sort", "[1 2 3 9] [4 5 7 8] 6"],
           ["Run 3", "only 6 is left", "[1 2 3 9] [4 5 7 8] [6]"],
           ["Merge", "runs 1 + 2", "[1 2 3 4 5 7 8 9] [6]"],
           ["Merge", "result + run 3", "[1 2 3 4 5 6 7 8 9] ✓"]],
  "hit": 4, "mono": [2], "note": "Two runs came almost for free; merging did the rest."},
 "cx": {"best": "O(n)", "avg": "O(n log n)", "worst": "O(n log n)", "space": "O(n)", "stable": "Yes", "inplace": "No",
        "note": "Sorted input is one run: one scan, no merges. Random input gives n / minRun short runs, merged in log levels like merge sort."},
 "variants": [
  {"name": "Fixed blocks of 32", "text": "The common tutorial version: insertion-sort fixed blocks, then merge bottom-up. Simpler, but blind to order that already exists, so it never reaches O(n)."},
  {"name": "Real Tim sort", "text": "Keeps a <b>stack of pending runs</b> with size rules so merges stay balanced, picks minRun between 32 and 64 from n, and uses <b>galloping</b> (exponential search) when one run keeps winning the merge."},
  {"name": "Swift's sort()", "text": "Since Swift 5, <code>sort()</code> is a modified Tim sort and stable in practice; SE-0372 made that stability part of the documentation. Before Swift 5 it was an unstable introsort.",
   "code": "players.sort { $0.score > $1.score }\n// equal scores keep their input order"},
 ],
 "trigger": "Real-world data with existing order (appended logs, mostly sorted lists), anything that must be <b>stable</b>, multi-key sorts done as successive stable sorts. It's what you get from <code>sort()</code>.",
 "edges": "Reversing runs with equal values breaks stability (reverse only strictly descending) · the merge must take left on ties · minRun is typically 32–64 · O(n) extra memory, unlike heap or quick sort.",
 "related": "#912 Sort an Array · #56 Merge Intervals (sort, then sweep) · #1636 Sort Array by Increasing Frequency · #179 Largest Number (custom comparator)",
 "recall": "Find natural runs (reverse strictly descending ones), extend short runs with insertion sort, merge runs stably. O(n) best, O(n log n) worst, stable. Swift's sort() since Swift 5.",
},
]
