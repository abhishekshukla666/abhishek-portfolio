# Topic 03 · Sorting (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# Sub-topic 1 is the sorting-algorithms primer (reused); 2 and 3 are AM-600's problems.
import sorting

_ALGOS = [dict(p, labels=sorting.TOPIC["labels"]) for p in sorting.PROBLEMS]

KTH_LARGEST = {
 "id": "kth-largest-integer", "lc": 1985, "title": "Find the Kth Largest Integer in the Array", "diff": "Medium",
 "tags": ["Comparator", "Quickselect"], "tech": "Compare by length, then text",
 "problem": ["<code>nums</code> holds integers written as <b>strings</b> (up to 100 digits, no leading zeros). Return the k-th largest, as a string. Duplicates count separately.",
             "Like ranking cheques by amount without a calculator: more digits means bigger; with the same number of digits, read left to right like a dictionary."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁴; 1 ≤ nums[i].length ≤ 100.", "Too long for Int, so compare as text."],
 "example": "[\"3\", \"6\", \"7\", \"10\"], k = 4 → \"3\"\n[\"2\", \"21\", \"12\", \"1\"], k = 3 → \"2\"\n[\"0\", \"0\"], k = 2 → \"0\"",
 "example_note": "Plain string order would put \"10\" before \"3\"; length must come first.",
 "approaches": [
  {"title": "Remove the maximum k − 1 times", "time": "O(k · n · L)", "space": "O(n · L)",
   "intuition": "the k-th largest is what's left on top after removing the largest k − 1 times.",
   "steps": ["Find the max with the comparator; remove it.", "Repeat k − 1 times; return the max."],
   "note": "Quadratic when k is close to n.",
   "code": """func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    var a = nums
    for _ in 1..<k {
        let i = a.indices.max { less(a[$0], a[$1]) }!
        a.remove(at: i)
    }
    return a.max(by: less)!
}

// numeric order for digit strings without leading zeros
private func less(_ x: String, _ y: String) -> Bool {
    let (m, n) = (x.utf8.count, y.utf8.count)
    return m != n ? m < n : x < y
}"""},
  {"title": "Sort with the custom comparator", "time": "O(n log n · L)", "space": "O(n · L)",
   "intuition": "sort descending with \"longer is bigger, else compare text\"; the answer is at index k − 1.",
   "steps": ["<code>sorted { less($1, $0) }</code> gives descending order.", "Return element k − 1."],
   "note": "Short and what most people write first.",
   "code": """func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    nums.sorted { less($1, $0) }[k - 1]  // descending
}"""},
  {"title": "Quickselect with a three-way partition", "time": "O(n · L) avg", "space": "O(n · L)",
   "intuition": "only the element at one sorted position matters. Partition around a random pivot into less / equal / greater and keep only the side containing that position.",
   "steps": ["target = n − k (its index in ascending order).", "Partition [lo, hi] into &lt; pivot, = pivot, &gt; pivot.", "target inside the equal block → done; else narrow."],
   "note": "The three-way split keeps many duplicates (like [\"0\", \"0\", …]) linear.",
   "code": """func kthLargestNumber(_ nums: [String], _ k: Int) -> String {
    var a = nums
    let target = a.count - k  // index in ascending order
    var lo = 0, hi = a.count - 1
    while true {
        let pivot = a[Int.random(in: lo...hi)]
        var lt = lo, i = lo, gt = hi
        while i <= gt {  // Dutch-flag partition
            if less(a[i], pivot) {
                a.swapAt(lt, i); lt += 1; i += 1
            } else if less(pivot, a[i]) {
                a.swapAt(i, gt); gt -= 1
            } else {
                i += 1
            }
        }
        if target < lt { hi = lt - 1 }
        else if target > gt { lo = gt + 1 }
        else { return a[target] }
    }
}""",
   "why": "<b>Why <code>utf8.count</code>?</b> For native Swift strings it's O(1), while <code>count</code> walks every Character. <b>Alternative:</b> a min-heap of size k gives O(n log k), but Swift has no built-in heap."},
 ],
 "dry": {"intro": "[\"2\", \"21\", \"12\", \"1\"], k = 3 → target index 1 · approach 3 (pivots picked for the example)",
  "headers": ["Range", "Pivot", "After partition", "lt … gt", "Next"],
  "rows": [["0 … 3","\"12\"","[2, 1, 12, 21]","2 … 2","target 1 &lt; 2 → hi = 1"],["0 … 1","\"2\"","[1, 2]","1 … 1","target 1 inside → \"2\" ✓"]],
  "hit": 1, "mono": [2, 3], "note": "\"2\" &lt; \"12\" because it has fewer digits, even though \"2\" &gt; \"12\" as plain text."},
 "side": [["Remove max k − 1 times", "O(k · n · L)", "O(n · L)", "Tiny k"],
          ["Sort with comparator", "O(n log n · L)", "O(n · L)", "Simple default"],
          ["Quickselect, 3-way", "O(n · L) avg", "O(n · L)", "Best average time"]],
 "trigger": "A non-standard order (numbers as strings, by frequency, by key) → write a <b>strict less-than</b> and give it to sort or quickselect.",
 "edges": "Different lengths (\"10\" vs \"3\") · many duplicates · k = 1 or k = n · \"0\".",
 "related": "#215 Kth Largest Element in an Array · #179 Largest Number · #973 K Closest Points to Origin",
 "recall": "less = shorter, or same length and smaller text. Sort descending and take k − 1, or quickselect index n − k with a 3-way partition.",
}

FREQ_SORT = {
 "id": "sort-characters-by-frequency", "lc": 451, "title": "Sort Characters By Frequency", "diff": "Medium",
 "tags": ["Counting", "Bucket sort"], "tech": "Bucket by count, read high to low",
 "problem": ["Rearrange <code>s</code> so characters appear in <b>decreasing order of frequency</b>, with equal characters kept together. Any order among ties is fine.",
             "Like sorting a box of buttons into piles by colour, then laying out the biggest pile first."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁵; letters and digits.", "'A' and 'a' are different characters."],
 "example": "\"tree\"   → \"eert\"  (or \"eetr\")\n\"cccaaa\" → \"cccaaa\" (or \"aaaccc\")\n\"Aabb\"   → \"bbAa\"  (or \"bbaA\")",
 "example_note": "\"cacaca\" is not allowed: equal characters must be together.",
 "approaches": [
  {"title": "Sort every character by its count", "time": "O(n log n)", "space": "O(n)",
   "intuition": "count first, then sort the characters of s by (count descending, character). The tie-break on the character keeps equal characters next to each other.",
   "steps": ["Count with a dictionary.", "Sort s by frequency, then by character.", "Join."],
   "note": "Sorts all n characters even though there are few distinct ones.",
   "code": """func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    return String(s.sorted {
        freq[$0]! != freq[$1]! ? freq[$0]! > freq[$1]!
                               : $0 < $1  // keep groups together
    })
}"""},
  {"title": "Sort the distinct characters only", "time": "O(n + k log k)", "space": "O(n)",
   "intuition": "only the k distinct characters need ordering. Sort the (character, count) pairs by count and write each one count times.",
   "steps": ["Count.", "Sort the pairs by count, descending.", "Append <code>String(repeating:count:)</code> for each."],
   "note": "k ≤ 62 here, so the sort is tiny.",
   "code": """func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var out = ""
    for (ch, f) in freq.sorted(by: { $0.value > $1.value }) {
        out += String(repeating: ch, count: f)
    }
    return out
}"""},
  {"title": "Bucket sort by frequency", "time": "O(n)", "space": "O(n)",
   "intuition": "a count is between 1 and n, so use the count itself as an index: bucket[f] holds the characters seen exactly f times. Read buckets from n down to 1.",
   "steps": ["Count.", "<code>buckets[f].append(ch)</code>.", "From the highest bucket down, append each character f times."],
   "note": "No comparison sort at all.",
   "code": """func frequencySort(_ s: String) -> String {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var buckets = [[Character]](repeating: [],
                                count: s.count + 1)
    for (ch, f) in freq { buckets[f].append(ch) }
    var out = ""
    for f in stride(from: s.count, through: 1, by: -1) {
        for ch in buckets[f] {
            out += String(repeating: ch, count: f)
        }
    }
    return out
}""",
   "why": "<b>Why buckets work:</b> frequencies are integers in 1…n, a bounded range, so they can be indices. That's counting sort applied to the counts, the same trick as Top K Frequent Elements."},
 ],
 "dry": {"intro": "s = <code>\"tree\"</code> · approach 3",
  "headers": ["Step", "State"],
  "rows": [["Count","t: 1, r: 1, e: 2"],["Buckets","[1]: t, r · [2]: e"],["Read f = 2","\"ee\""],["Read f = 1","\"ee\" + \"t\" + \"r\" = \"eetr\" ✓"]],
  "hit": 3, "mono": [1], "note": "t and r tie, so either order is accepted."},
 "side": [["Sort all characters", "O(n log n)", "O(n)", "Shortest code"],
          ["Sort distinct only", "O(n + k log k)", "O(n)", "Practical default"],
          ["Buckets by count", "O(n)", "O(n)", "Linear-time answer"]],
 "trigger": "Order by <b>frequency</b> → counts are bounded by n, so bucket them by count instead of comparison-sorting.",
 "edges": "Case matters (A ≠ a) · ties in any order · one distinct character · digits mixed with letters.",
 "related": "#347 Top K Frequent Elements · #692 Top K Frequent Words · #1636 Sort Array by Increasing Frequency",
 "recall": "Count; buckets[f] = characters with count f; walk f from n down to 1 and append each character f times. O(n).",
}

MAX_GAP = {
 "id": "maximum-gap", "lc": 164, "title": "Maximum Gap", "diff": "Medium",
 "tags": ["Bucketing", "Pigeonhole"], "tech": "Buckets; gap lies between them",
 "problem": ["Return the largest difference between two <b>neighbours</b> in the sorted form of <code>nums</code>, in linear time and space. Fewer than 2 elements → 0.",
             "Like fence posts spread along a road: if the posts are packed into boxes of the right width, the widest gap can't hide inside one box, so only compare the ends of neighbouring boxes."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ nums[i] ≤ 10⁹.", "Must be O(n) time and O(n) space."],
 "example": "Input:  [3, 6, 9, 1]\nOutput: 3   (sorted 1, 3, 6, 9)\n\nInput:  [10]\nOutput: 0",
 "example_note": "Gaps 2, 3 and 3; the largest is 3.",
 "approaches": [
  {"title": "Sort, then scan neighbours", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort and take the largest difference between adjacent values.",
   "steps": ["Sort.", "Max of a[i + 1] − a[i]."],
   "note": "Correct, but breaks the O(n) rule.",
   "code": """func maximumGap(_ nums: [Int]) -> Int {
    let a = nums.sorted()
    return zip(a, a.dropFirst()).map { $1 - $0 }.max() ?? 0
}"""},
  {"title": "Radix sort, then scan", "time": "O(d · n)", "space": "O(n)",
   "intuition": "values are non-negative and at most 10 digits, so sort digit by digit (least significant first) with a stable counting sort per digit.",
   "steps": ["For each digit position: count, prefix-sum, place from the back (stable).", "Scan neighbours."],
   "note": "d = 10 passes for values up to 10⁹.",
   "code": """func maximumGap(_ nums: [Int]) -> Int {
    guard nums.count >= 2 else { return 0 }
    var a = nums, exp = 1
    let hi = a.max()!
    while hi / exp > 0 {
        var count = [Int](repeating: 0, count: 10)
        for x in a { count[(x / exp) % 10] += 1 }
        for d in 1..<10 { count[d] += count[d - 1] }
        var out = a
        for x in a.reversed() {  // back to front: stable
            let d = (x / exp) % 10
            count[d] -= 1
            out[count[d]] = x
        }
        a = out
        exp *= 10
    }
    return zip(a, a.dropFirst()).map { $1 - $0 }.max()!
}"""},
  {"title": "Buckets: the gap is between buckets", "time": "O(n)", "space": "O(n)",
   "intuition": "n values span hi − lo, so the maximum gap is at least (hi − lo) / (n − 1). Make buckets that wide or narrower: a gap inside a bucket is smaller, so the answer is between one bucket's max and the next non-empty bucket's min.",
   "steps": ["size = max(1, (hi − lo) / (n − 1)).", "Keep only the min and max of each bucket.", "Walk buckets; gap = this min − previous max."],
   "note": "No sorting at all.",
   "code": """func maximumGap(_ nums: [Int]) -> Int {
    guard nums.count >= 2, let lo = nums.min(),
          let hi = nums.max(), hi > lo else { return 0 }
    let size = max(1, (hi - lo) / (nums.count - 1))
    let count = (hi - lo) / size + 1
    var bMin = [Int](repeating: .max, count: count)
    var bMax = [Int](repeating: .min, count: count)
    for x in nums {
        let b = (x - lo) / size
        bMin[b] = min(bMin[b], x)
        bMax[b] = max(bMax[b], x)
    }
    var best = 0, prev = lo  // max of the last non-empty bucket
    for b in 0..<count where bMin[b] != .max {
        best = max(best, bMin[b] - prev)
        prev = bMax[b]
    }
    return best
}""",
   "why": "<b>Why can't the answer hide in a bucket?</b> Pigeonhole: n − 1 gaps add up to hi − lo, so the largest is at least (hi − lo) / (n − 1) ≥ size. Inside one bucket two values differ by at most size − 1."},
 ],
 "dry": {"intro": "nums = <code>[3, 6, 9, 1]</code>: lo = 1, hi = 9, size = 8 / 3 = 2, 5 buckets · approach 3",
  "headers": ["Bucket", "Range", "min / max", "Gap from previous max"],
  "rows": [["0","1–2","1 / 1","1 − 1 = 0"],["1","3–4","3 / 3","3 − 1 = 2"],["2","5–6","6 / 6","6 − 3 = 3"],["3","7–8","empty","skipped"],["4","9–10","9 / 9","9 − 6 = 3 → best 3 ✓"]],
  "hit": 4, "mono": [1, 2, 3], "note": "The empty bucket 3 is where the big gap lives: it's measured across it."},
 "side": [["Sort + scan", "O(n log n)", "O(n)", "If O(n) isn't required"],
          ["Radix sort", "O(d · n)", "O(n)", "Non-negative integers"],
          ["Buckets (pigeonhole)", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Need a property of the <b>sorted order</b> in O(n) → radix sort, or buckets where the answer must fall <b>between</b> buckets.",
 "edges": "n &lt; 2 → 0 · all values equal → 0 · duplicates · values up to 10⁹ · empty buckets.",
 "related": "#220 Contains Duplicate III · #912 Sort an Array · #2343 Query Kth Smallest Trimmed Number",
 "recall": "size = max(1, (hi − lo) / (n − 1)); keep min / max per bucket; answer = max(next non-empty min − previous max). O(n).",
}

CD3 = {
 "id": "contains-duplicate-iii", "lc": 220, "title": "Contains Duplicate III", "diff": "Hard",
 "tags": ["Bucketing", "Sliding window"], "tech": "Value buckets of width t + 1",
 "problem": ["Is there a pair i ≠ j with <code>|i − j| ≤ indexDiff</code> and <code>|nums[i] − nums[j]| ≤ valueDiff</code>?",
             "Like checking a parking log: did two cars of nearly the same length park within a few spots of each other? Sort cars into length bins as they arrive, and forget cars too far back."],
 "bullets": ["2 ≤ n ≤ 10⁵; values in ±10⁹.", "1 ≤ indexDiff ≤ n; 0 ≤ valueDiff ≤ 10⁹."],
 "example": "nums = [1, 2, 3, 1]\nindexDiff = 3, valueDiff = 0 → true\n\nnums = [1, 5, 9, 1, 5, 9]\nindexDiff = 2, valueDiff = 3 → false",
 "example_note": "In the second case equal values are 3 apart, and values 2 apart differ by 4.",
 "approaches": [
  {"title": "Check the next indexDiff values", "time": "O(n · k)", "space": "O(1)",
   "intuition": "for each i, compare with the following indexDiff elements.",
   "steps": ["j from i + 1 to i + indexDiff.", "|nums[i] − nums[j]| ≤ valueDiff → true."],
   "note": "Up to 10¹⁰ checks when indexDiff is large.",
   "code": """func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    for i in nums.indices {
        for j in (i + 1)..<min(nums.count, i + indexDiff + 1)
        where abs(nums[i] - nums[j]) <= valueDiff {
            return true
        }
    }
    return false
}"""},
  {"title": "Sorted window + binary search", "time": "O(n log k) search", "space": "O(k)",
   "intuition": "keep the last indexDiff values sorted. For x, binary search the first value ≥ x − valueDiff; if it's ≤ x + valueDiff, there's a match.",
   "steps": ["Find the first value ≥ x − valueDiff.", "≤ x + valueDiff → true.", "Insert x; drop nums[i − indexDiff]."],
   "note": "With a balanced tree (Java's TreeSet) every step is O(log k). A Swift array's insert and remove shift elements, so O(k) each.",
   "code": """func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    var window: [Int] = []  // sorted, last indexDiff values
    for (i, x) in nums.enumerated() {
        let p = lowerBound(window, x - valueDiff)
        if p < window.count && window[p] <= x + valueDiff {
            return true
        }
        window.insert(x, at: lowerBound(window, x))
        if i >= indexDiff {
            let old = nums[i - indexDiff]
            window.remove(at: lowerBound(window, old))
        }
    }
    return false
}

private func lowerBound(_ a: [Int], _ x: Int) -> Int {
    var lo = 0, hi = a.count
    while lo < hi {
        let mid = (lo + hi) / 2
        if a[mid] < x { lo = mid + 1 } else { hi = mid }
    }
    return lo
}"""},
  {"title": "Buckets of width valueDiff + 1", "time": "O(n)", "space": "O(k)",
   "intuition": "put each value in bucket ⌊x / (valueDiff + 1)⌋. Two values in the same bucket always match; a match can otherwise only be in a neighbouring bucket. Keep only the last indexDiff values.",
   "steps": ["Same bucket occupied → true.", "Check bucket b − 1 and b + 1 by actual difference.", "Store x; remove the value that left the window."],
   "note": "Each bucket holds at most one value, or we'd have returned already.",
   "code": """func containsNearbyAlmostDuplicate(_ nums: [Int],
        _ indexDiff: Int, _ valueDiff: Int) -> Bool {
    let w = valueDiff + 1
    func bucket(_ x: Int) -> Int {  // floor division
        x >= 0 ? x / w : (x + 1) / w - 1
    }
    var buckets: [Int: Int] = [:]  // bucket id → value
    for (i, x) in nums.enumerated() {
        let b = bucket(x)
        if buckets[b] != nil { return true }
        if let y = buckets[b - 1], x - y <= valueDiff {
            return true
        }
        if let y = buckets[b + 1], y - x <= valueDiff {
            return true
        }
        buckets[b] = x
        if i >= indexDiff {
            buckets[bucket(nums[i - indexDiff])] = nil
        }
    }
    return false
}""",
   "why": "<b>Swift trap:</b> <code>/</code> truncates toward zero, so −1 / 4 is 0, the same bucket as 1. The helper floors instead: −1 → bucket −1, keeping each bucket exactly w values wide."},
 ],
 "dry": {"intro": "nums = <code>[1, 5, 9, 1, 5, 9]</code>, indexDiff = 2, valueDiff = 3 → w = 4 · approach 3",
  "headers": ["i", "x", "Bucket", "Neighbour check", "Window after"],
  "rows": [["0","1","0","—","{0: 1}"],["1","5","1","b0 = 1: 5 − 1 = 4 &gt; 3","{0: 1, 1: 5}"],["2","9","2","b1 = 5: 4 &gt; 3","{1: 5, 2: 9} (1 leaves)"],["3","1","0","b1 = 5: 4 &gt; 3","{2: 9, 0: 1} (5 leaves)"],["4","5","1","b0: 4, b2: 4","{0: 1, 1: 5} (9 leaves)"],["5","9","2","b1 = 5: 4 &gt; 3","→ false ✓"]],
  "hit": 5, "mono": [3, 4], "note": "Neighbouring buckets are checked by real difference: 4 is just over the limit every time."},
 "side": [["Check next k values", "O(n · k)", "O(1)", "Small indexDiff"],
          ["Sorted window", "O(n log k)*", "O(k)", "With a balanced tree"],
          ["Buckets", "O(n)", "O(k)", "Default answer"]],
 "side_headers": ["Approach", "Time", "Space", "Use when (* search only in Swift)"],
 "trigger": "\"Values within t\" plus \"indices within k\" → <b>buckets of width t + 1</b> over a sliding window of k.",
 "edges": "valueDiff = 0 (exact duplicates) · negative values (floor, don't truncate) · large differences (64-bit Int is safe) · indexDiff ≥ n.",
 "related": "#217 Contains Duplicate · #219 Contains Duplicate II · #164 Maximum Gap",
 "recall": "w = t + 1; bucket = floor(x / w). Same bucket → true; neighbours → check |diff| ≤ t; store; evict nums[i − k]. O(n).",
}

_NEW = {p["id"]: p for p in (KTH_LARGEST, FREQ_SORT, MAX_GAP, CD3)}
_BY_ID = {**{p["id"]: p for p in _ALGOS}, **_NEW}

TOPIC = {
    "num": "03",
    "name": "Sorting",
    "slug": "sorting",  # keeps the old Sorting Algorithms checkbox progress
    "lead": "First the eight classic algorithms (costs, stability, the variants interviewers ask about), then AM-600's two problem patterns: custom comparators, and counting or bucketing to beat O(n log n).",
    "count_text": "8 algorithms + 4 problems",
    "cheat_title": "Algorithms at a glance",
    "cheat": sorting.TOPIC["cheat"],
    "subtopics": [
        {"name": "Sorting Algorithms (primer)", "unit": "Algorithm", "count_word": "algorithms",
         "spot": "you need to explain or implement a sort, or pick one by its costs and stability.",
         "move": "in practice call <code>sort(by:)</code> (a stable Timsort since Swift 5); write your own only when asked or when the data is bounded.",
         "template": """a.sort { ($0.age, $0.name)
       < ($1.age, $1.name) }  // tuples""",
         "ids": [p["id"] for p in _ALGOS]},
        {"name": "Custom Comparators",
         "spot": "the order isn't the natural one: by length then value, by frequency, by a computed key.",
         "move": "write a strict \"less than\" and pass it to sort, quickselect or a heap.",
         "template": """func less(_ x: String, _ y: String) -> Bool {
    x.count != y.count ? x.count < y.count
                       : x < y
}""",
         "ids": ["kth-largest-integer"]},
        {"name": "Counting and Bucketing",
         "spot": "values or counts live in a bounded range, or only neighbouring values matter.",
         "move": "skip comparisons: put items into buckets by value, count or value range, then read the buckets in order.",
         "template": """var buckets = [[Character]](
    repeating: [], count: n + 1)
for (ch, f) in freq { buckets[f].append(ch) }
// read from the highest bucket down""",
         "ids": ["sort-characters-by-frequency", "maximum-gap", "contains-duplicate-iii"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
