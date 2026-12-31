# Topic 19 · Heaps, part A: Top K Elements, Two Heaps, K-Way Merge (12 problems).
# Tested in /home/claude/tests/hp_ports.py and hp_ports_b.py (Heap<T> port in hp_common.py).

HEAP_STRUCT = """struct Heap<T> {
    private var a: [T] = []
    private let above: (T, T) -> Bool  // true: lhs nearer the top
    init(by above: @escaping (T, T) -> Bool) {
        self.above = above
    }
    var count: Int { a.count }
    var isEmpty: Bool { a.isEmpty }
    var top: T? { a.first }

    mutating func push(_ x: T) {
        a.append(x)
        var i = a.count - 1
        while i > 0, above(a[i], a[(i - 1) / 2]) {  // sift up
            a.swapAt(i, (i - 1) / 2)
            i = (i - 1) / 2
        }
    }

    @discardableResult
    mutating func pop() -> T? {
        guard !a.isEmpty else { return nil }
        a.swapAt(0, a.count - 1)
        let top = a.removeLast()
        var i = 0
        while true {  // sift down
            let l = 2 * i + 1, r = l + 1
            var m = i
            if l < a.count, above(a[l], a[m]) { m = l }
            if r < a.count, above(a[r], a[m]) { m = r }
            if m == i { return top }
            a.swapAt(i, m)
            i = m
        }
    }
}"""

LAST_STONE = {
 "id": "last-stone-weight", "lc": 1046, "title": "Last Stone Weight", "diff": "Easy",
 "tags": ["Max-heap", "Simulation"], "tech": "Smash the two heaviest, push back the difference",
 "problem": ["Each turn, smash the two heaviest stones x ≤ y. Equal stones both vanish; otherwise one stone of weight y − x remains. Return the last stone's weight, or 0 if none is left.",
             "Like a knockout where the two strongest always meet next: every round needs the current maximum, and a new value appears after it. That is exactly what a max-heap serves."],
 "bullets": ["1 ≤ stones.length ≤ 30; 1 ≤ stones[i] ≤ 1000."],
 "example": "[2, 7, 4, 1, 8, 1] → 1\n[1] → 1\n[3, 3] → 0",
 "example_note": "8 & 7 → 1, 4 & 2 → 2, 2 & 1 → 1, 1 & 1 → gone; 1 is left.",
 "approaches": [
  {"title": "Sort every round", "time": "O(n² log n)", "space": "O(n)",
   "intuition": "sort, take the two at the end, put the difference back, repeat.",
   "steps": ["Sort ascending; pop y, then x.", "y &gt; x → append y − x.", "Repeat while 2+ stones remain."],
   "note": "Re-sorts almost the same array every round.",
   "code": """func lastStoneWeight(_ stones: [Int]) -> Int {
    var s = stones
    while s.count > 1 {
        s.sort()
        let y = s.removeLast(), x = s.removeLast()
        if y > x { s.append(y - x) }
    }
    return s.first ?? 0
}"""},
  {"title": "Max-heap (and the Heap struct used in this topic)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "a max-heap gives the heaviest stone in O(log n) and takes the leftover back in O(log n).",
   "steps": ["Push every stone.", "While 2+: pop y, pop x; push y − x if positive.", "Return the top, or 0."],
   "note": "Swift has no heap, so the struct below is used throughout this topic.",
   "code": """func lastStoneWeight(_ stones: [Int]) -> Int {
    var h = Heap<Int>(by: >)  // max-heap
    for s in stones { h.push(s) }
    while h.count > 1 {
        let y = h.pop()!, x = h.pop()!
        if y > x { h.push(y - x) }
    }
    return h.top ?? 0
}

""" + HEAP_STRUCT,
   "why": "<b>Swift note:</b> the closure decides who sits on top: <code>Heap&lt;Int&gt;(by: &gt;)</code> is a max-heap, <code>(by: &lt;)</code> a min-heap, and <code>Heap&lt;(Int, Int)&gt; { $0.0 &lt; $1.0 }</code> orders tuples by one field. Children of i are 2i + 1 and 2i + 2; push sifts up, pop moves the last item to the root and sifts down. The swift-collections package also has a <code>Heap</code>, but it needs Comparable elements and isn't available on LeetCode."},
 ],
 "dry": {"intro": "[2, 7, 4, 1, 8, 1] · approach 2",
  "headers": ["Heap (largest first)", "Smash", "Push back"],
  "rows": [["8 7 4 2 1 1","8 and 7","1"],["4 2 1 1 1","4 and 2","2"],["2 1 1 1","2 and 1","1"],["1 1 1","1 and 1","nothing"],["1","","answer 1 ✓"]],
  "hit": 4},
 "side": [["Sort each round", "O(n² log n)", "O(n)", "Fine for n ≤ 30"],
          ["Max-heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Keep taking the largest (or smallest) while new values keep arriving → <b>heap</b>.",
 "edges": "One stone · equal stones vanish · everything cancels → 0.",
 "related": "#1167 Minimum Cost to Connect Sticks · #703 Kth Largest Element in a Stream · #215 Kth Largest Element in an Array",
 "recall": "max-heap; while ≥ 2: y = pop, x = pop, push y − x if &gt; 0; return top ?? 0.",
}

KTH_STREAM = {
 "id": "kth-largest-element-stream", "lc": 703, "title": "Kth Largest Element in a Stream", "diff": "Easy",
 "tags": ["Min-heap of size k", "Design"], "tech": "Keep only the k largest; the smallest of them is the answer",
 "problem": ["Design a class built from k and an initial array. add(val) inserts val and returns the k-th largest value seen so far.",
             "Think of a top-k leaderboard: only the k best scores matter, and the k-th is the lowest score still on the board. A min-heap of size k keeps exactly that score on top."],
 "bullets": ["1 ≤ k ≤ 10⁴; 0 ≤ nums.length ≤ 10⁴; up to 10⁴ calls to add.", "At least k values exist whenever add returns."],
 "example": "k = 3, nums = [4, 5, 8, 2]\nadd(3)  → 4\nadd(5)  → 5\nadd(10) → 5\nadd(9)  → 8\nadd(4)  → 8",
 "example_note": "After add(9) the three largest are 8, 9, 10.",
 "approaches": [
  {"title": "Sorted array + binary-search insert", "time": "O(n) per add", "space": "O(n)",
   "intuition": "keep everything sorted; the k-th largest is at index count − k.",
   "steps": ["Binary-search the first index with a[i] ≥ val.", "Insert there (shifts elements).", "Return a[count − k]."],
   "note": "The search is O(log n) but the insert shifts up to n elements.",
   "code": """class KthLargest {
    private var a: [Int]  // ascending
    private let k: Int
    init(_ k: Int, _ nums: [Int]) {
        self.k = k
        a = nums.sorted()
    }
    func add(_ val: Int) -> Int {
        var lo = 0, hi = a.count  // first a[i] >= val
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < val { lo = mid + 1 } else { hi = mid }
        }
        a.insert(val, at: lo)
        return a[a.count - k]
    }
}"""},
  {"title": "Min-heap holding the k largest", "time": "O(log k) per add", "space": "O(k)",
   "intuition": "push val; if the heap has more than k items, pop the smallest. The top is now the k-th largest.",
   "steps": ["init: run add on every number.", "add: push; count &gt; k → pop.", "Return top."],
   "note": "Values below the k-th largest can never matter again, so they're thrown away.",
   "code": """class KthLargest {
    private var h = Heap<Int>(by: <)  // k largest, min on top
    private let k: Int
    init(_ k: Int, _ nums: [Int]) {
        self.k = k
        for x in nums { _ = add(x) }
    }
    func add(_ val: Int) -> Int {
        h.push(val)
        if h.count > k { h.pop() }  // drop the smallest
        return h.top!
    }
}"""},
 ],
 "dry": {"intro": "k = 3, nums = [4, 5, 8, 2] · approach 2",
  "headers": ["Call", "Pushed", "Popped", "Heap (k largest)", "Returns"],
  "rows": [["init","4 5 8 2","2","4 5 8",""],["add(3)","3","3","4 5 8","4"],["add(5)","5","4","5 5 8","5"],["add(10)","10","5","5 8 10","5"],["add(9)","9","5","8 9 10","8 ✓"]],
  "hit": 4},
 "side": [["Sorted array", "O(n) / add", "O(n)", "Also gives any rank"],
          ["Min-heap of k", "O(log k) / add", "O(k)", "Default answer"]],
 "trigger": "\"k-th largest so far\" over a stream → <b>min-heap capped at k</b> (k-th smallest → max-heap).",
 "edges": "Fewer than k values in nums · duplicates · negative values.",
 "related": "#215 Kth Largest Element in an Array · #295 Find Median from Data Stream · #1046 Last Stone Weight",
 "recall": "push val; if count &gt; k pop; return top.",
}

TOP_K_FREQ = {
 "id": "top-k-frequent-elements", "lc": 347, "title": "Top K Frequent Elements", "diff": "Medium",
 "tags": ["Counting", "Heap", "Bucket sort"], "tech": "Count, then keep the k most frequent",
 "problem": ["Return the k most frequent values in nums, in any order. The answer is guaranteed to be unique.",
             "Count first; then it's a top-k question on the counts. Counts are integers between 1 and n, so they can also be used directly as array indices (buckets)."],
 "bullets": ["1 ≤ n ≤ 10⁵; k is between 1 and the number of distinct values.", "Follow-up: better than O(n log n)."],
 "example": "[1, 1, 1, 2, 2, 3], k = 2 → [1, 2]\n[1], k = 1 → [1]",
 "example_note": "1 appears 3 times and 2 appears twice.",
 "approaches": [
  {"title": "Count, then sort by count", "time": "O(n log n)", "space": "O(n)",
   "intuition": "build value → count, sort the pairs by count descending, take k.",
   "steps": ["count[x] += 1 for each x.", "Sort by value (count) descending.", "Take the first k keys."],
   "note": "Sorts every distinct value even though only k are needed.",
   "code": """func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    return count.sorted { $0.value > $1.value }
        .prefix(k).map(\\.key)
}"""},
  {"title": "Min-heap of size k on the counts", "time": "O(n log k)", "space": "O(n)",
   "intuition": "the least frequent of the current top k sits on top and is evicted whenever a (value, count) pair pushes the heap past k.",
   "steps": ["Count.", "Push (value, count); count &gt; k → pop.", "Pop everything that's left."],
   "note": "Wins when k is much smaller than the number of distinct values.",
   "code": """func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var h = Heap<(Int, Int)> { $0.1 < $1.1 }  // (value, count)
    for (x, c) in count {
        h.push((x, c))
        if h.count > k { h.pop() }  // least frequent leaves
    }
    var out: [Int] = []
    while let p = h.pop() { out.append(p.0) }
    return out
}"""},
  {"title": "Bucket by frequency", "time": "O(n)", "space": "O(n)",
   "intuition": "bucket[c] lists the values that appear exactly c times. Walk c from n down and collect until k values are found.",
   "steps": ["Count.", "bucket[count].append(value).", "c = n…1: add bucket[c]; stop at k."],
   "note": "Linear because counts are bounded by n.",
   "code": """func topKFrequent(_ nums: [Int], _ k: Int) -> [Int] {
    var count: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    var bucket = [[Int]](repeating: [], count: nums.count + 1)
    for (x, c) in count { bucket[c].append(x) }  // index = count
    var out: [Int] = []
    for c in stride(from: nums.count, through: 1, by: -1) {
        out += bucket[c]
        if out.count >= k { return Array(out.prefix(k)) }
    }
    return out
}"""},
 ],
 "dry": {"intro": "[1, 1, 1, 2, 2, 3], k = 2 · approach 3",
  "headers": ["c", "bucket[c]", "out"],
  "rows": [["6, 5, 4","empty","[]"],["3","[1]","[1]"],["2","[2]","[1, 2] → stop ✓"]],
  "hit": 2, "note": "Counts: 1 → 3, 2 → 2, 3 → 1, so bucket[1] = [3] is never reached."},
 "side": [["Sort by count", "O(n log n)", "O(n)", "Shortest code"],
          ["Heap of k", "O(n log k)", "O(n)", "Streams, small k"],
          ["Buckets", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"k most frequent\" → count, then <b>heap of k</b> or <b>buckets indexed by count</b>.",
 "edges": "k = number of distinct values · all values equal · negatives as keys.",
 "related": "#692 Top K Frequent Words · #451 Sort Characters By Frequency · #973 K Closest Points to Origin",
 "recall": "count; bucket[count].append(x); walk counts high → low until k collected.",
}

TOP_K_WORDS = {
 "id": "top-k-frequent-words", "lc": 692, "title": "Top K Frequent Words", "diff": "Medium",
 "tags": ["Counting", "Heap", "Custom order"], "tech": "Order: count descending, then word ascending",
 "problem": ["Return the k most frequent words, sorted by frequency from highest to lowest. Words with the same frequency are sorted alphabetically.",
             "The order is the whole problem. In a size-k heap the top must be the <b>worst</b> of the current k: lower count, or the same count and the alphabetically later word."],
 "bullets": ["1 ≤ words.length ≤ 500; lowercase words of length ≤ 10.", "Follow-up: O(n log k) time."],
 "example": "words = [\"i\", \"love\", \"code\",\n         \"i\", \"love\", \"go\"]\nk = 2 → [\"i\", \"love\"]\nk = 3 → [\"i\", \"love\", \"code\"]",
 "example_note": "\"code\" and \"go\" both appear once; \"code\" comes first alphabetically.",
 "approaches": [
  {"title": "Count, then sort with a two-key order", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort the distinct words by (count descending, word ascending) and take k.",
   "steps": ["Count each word.", "Sort keys: higher count first; tie → smaller word.", "Take the first k."],
   "note": "Clear and usually fast enough.",
   "code": """func topKFrequent(_ words: [String], _ k: Int) -> [String] {
    var count: [String: Int] = [:]
    for w in words { count[w, default: 0] += 1 }
    let order = count.keys.sorted { a, b in
        count[a]! != count[b]! ? count[a]! > count[b]! : a < b
    }
    return Array(order.prefix(k))
}"""},
  {"title": "Min-heap of size k with the worst on top", "time": "O(n log k)", "space": "O(n)",
   "intuition": "keep k words; the top is the one that would rank last. Evict it when a 13th… or (k + 1)-th arrives. Popping gives worst → best, so reverse at the end.",
   "steps": ["above(a, b): a.count &lt; b.count, or equal and a.word &gt; b.word.", "Push; count &gt; k → pop.", "Pop all, then reverse."],
   "note": "The comparator is the reverse of the output order.",
   "code": """func topKFrequent(_ words: [String], _ k: Int) -> [String] {
    var count: [String: Int] = [:]
    for w in words { count[w, default: 0] += 1 }
    var h = Heap<(String, Int)> { a, b in  // worst on top
        a.1 != b.1 ? a.1 < b.1 : a.0 > b.0
    }
    for (w, c) in count {
        h.push((w, c))
        if h.count > k { h.pop() }
    }
    var out: [String] = []
    while let p = h.pop() { out.append(p.0) }
    return out.reversed()  // popped worst → best
}"""},
 ],
 "dry": {"intro": "k = 2, counts i 2, love 2, code 1, go 1 · approach 2",
  "headers": ["Push", "Heap size", "Popped (worst)", "Kept"],
  "rows": [["(i, 2)","1","","i"],["(love, 2)","2","","i love"],["(code, 1)","3","code","i love"],["(go, 1)","3","go","i love"],["drain","","love, then i","reverse → [i, love] ✓"]],
  "hit": 4, "note": "Between i and love (both 2), love is worse because it's alphabetically later, so it pops first."},
 "side": [["Sort", "O(n log n)", "O(n)", "Simplest"],
          ["Heap of k", "O(n log k)", "O(n)", "Follow-up answer"]],
 "trigger": "Top k with a tie-break rule → heap whose comparator puts the <b>worst</b> candidate on top; reverse at the end.",
 "edges": "Ties at the k-th place · k = number of distinct words · one word only.",
 "related": "#347 Top K Frequent Elements · #451 Sort Characters By Frequency · #1636 Sort Array by Increasing Frequency",
 "recall": "worst on top = (count asc, word desc); push, pop when &gt; k; drain and reverse.",
}

K_CLOSEST = {
 "id": "k-closest-points-origin", "lc": 973, "title": "K Closest Points to Origin", "diff": "Medium",
 "tags": ["Max-heap of size k", "Quickselect"], "tech": "Compare squared distances, never sqrt",
 "problem": ["Return the k points closest to (0, 0), in any order. Distance is Euclidean; the answer is unique.",
             "Only the order of distances matters, so compare x² + y² and skip the square root. Keeping the k closest means evicting the farthest, so a max-heap of size k."],
 "bullets": ["1 ≤ k ≤ points.length ≤ 10⁴; −10⁴ ≤ x, y ≤ 10⁴."],
 "example": "[[1, 3], [-2, 2]], k = 1\n→ [[-2, 2]]\n[[3, 3], [5, -1], [-2, 4]], k = 2\n→ [[3, 3], [-2, 4]]",
 "example_note": "Squared distances in the second: 18, 26, 20.",
 "approaches": [
  {"title": "Sort by distance", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sort all points by x² + y² and take the first k.",
   "steps": ["Sort with d(p) = x² + y².", "Return the first k."],
   "note": "Sorts points that will never be returned.",
   "code": """func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    Array(points.sorted { d($0) < d($1) }.prefix(k))
}

private func d(_ p: [Int]) -> Int { p[0] * p[0] + p[1] * p[1] }"""},
  {"title": "Max-heap of the k closest", "time": "O(n log k)", "space": "O(k)",
   "intuition": "the farthest of the current k sits on top; when a closer point arrives and the heap exceeds k, the farthest leaves.",
   "steps": ["Push p.", "count &gt; k → pop (the farthest).", "Return what's left."],
   "note": "Works on a stream of points too.",
   "code": """func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    var h = Heap<[Int]> { d($0) > d($1) }  // farthest on top
    for p in points {
        h.push(p)
        if h.count > k { h.pop() }
    }
    var out: [[Int]] = []
    while let p = h.pop() { out.append(p) }
    return out
}"""},
  {"title": "Quickselect on distance", "time": "O(n) avg", "space": "O(n)",
   "intuition": "partition around a random pivot distance until the pivot lands at index k − 1; everything left of it is closer.",
   "steps": ["Random pivot → swap to hi.", "Lomuto: closer than pivot goes left.", "Pivot at k − 1 → done; else narrow to one side."],
   "note": "O(n²) worst case, made unlikely by the random pivot.",
   "code": """func kClosest(_ points: [[Int]], _ k: Int) -> [[Int]] {
    var p = points
    var lo = 0, hi = p.count - 1
    while lo < hi {
        p.swapAt(Int.random(in: lo...hi), hi)  // random pivot
        let pivot = d(p[hi])
        var store = lo
        for i in lo..<hi where d(p[i]) < pivot {
            p.swapAt(i, store); store += 1
        }
        p.swapAt(store, hi)  // pivot in its sorted place
        if store == k - 1 { break }
        if store < k - 1 { lo = store + 1 } else { hi = store - 1 }
    }
    return Array(p.prefix(k))
}"""},
 ],
 "dry": {"intro": "[[3, 3], [5, -1], [-2, 4]], k = 2 · approach 2",
  "headers": ["Push", "d", "Heap (farthest first)", "Popped"],
  "rows": [["[3, 3]","18","18",""],["[5, -1]","26","26 18",""],["[-2, 4]","20","26 20 18","26 → [5, -1]"],["","","20 18","answer ✓"]],
  "hit": 3},
 "side": [["Sort", "O(n log n)", "O(n)", "Simplest"],
          ["Heap of k", "O(n log k)", "O(k)", "Streams, small k"],
          ["Quickselect", "O(n) avg", "O(n)", "Fastest offline"]],
 "trigger": "\"k closest / k smallest\" → <b>max-heap of k</b> (evict the worst) or <b>quickselect</b>.",
 "edges": "k = n · ties at the boundary (answer unique) · negative coordinates.",
 "related": "#215 Kth Largest Element in an Array · #347 Top K Frequent Elements · #658 Find K Closest Elements",
 "recall": "d = x² + y²; max-heap by d, pop when &gt; k; or quickselect until pivot index = k − 1.",
}

MEDIAN_STREAM = {
 "id": "find-median-data-stream", "lc": 295, "title": "Find Median from Data Stream", "diff": "Hard",
 "tags": ["Two heaps", "Design"], "tech": "Max-heap for the lower half, min-heap for the upper half",
 "problem": ["Design addNum(num) and findMedian(). The median is the middle value, or the mean of the two middle values when the count is even.",
             "Split the numbers at the middle: the lower half in a max-heap, the upper half in a min-heap. Their two tops are the values on either side of the middle, readable in O(1)."],
 "bullets": ["−10⁵ ≤ num ≤ 10⁵; up to 5 · 10⁴ calls.", "findMedian is only called after at least one addNum."],
 "example": "addNum(1)\naddNum(2)\nfindMedian() → 1.5\naddNum(3)\nfindMedian() → 2.0",
 "example_note": "Invariant: low has the same count as high, or one more.",
 "approaches": [
  {"title": "Sorted array, binary-search insert", "time": "add O(n), median O(1)", "space": "O(n)",
   "intuition": "keep the values sorted and read the middle.",
   "steps": ["Find the insert index by binary search.", "insert(at:) shifts elements.", "Median from index n / 2 (and n / 2 − 1)."],
   "note": "Fine for a few thousand values; the shifting dominates.",
   "code": """class MedianFinder {
    private var a: [Int] = []  // kept sorted
    func addNum(_ num: Int) {
        var lo = 0, hi = a.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < num { lo = mid + 1 } else { hi = mid }
        }
        a.insert(num, at: lo)
    }
    func findMedian() -> Double {
        let n = a.count
        return n % 2 == 1 ? Double(a[n / 2])
            : Double(a[n / 2 - 1] + a[n / 2]) / 2
    }
}"""},
  {"title": "Two heaps", "time": "add O(log n), median O(1)", "space": "O(n)",
   "intuition": "push into low, then move low's largest to high so every value in low ≤ every value in high. If high became bigger, move its smallest back.",
   "steps": ["low.push(num); high.push(low.pop()).", "high.count &gt; low.count → low.push(high.pop()).", "Odd count: low.top. Even: average of the two tops."],
   "note": "The detour through low keeps the halves ordered without comparing num to anything.",
   "code": """class MedianFinder {
    private var low = Heap<Int>(by: >)   // lower half, max on top
    private var high = Heap<Int>(by: <)  // upper half, min on top
    func addNum(_ num: Int) {
        low.push(num)
        high.push(low.pop()!)  // low's largest moves up
        if high.count > low.count { low.push(high.pop()!) }
    }
    func findMedian() -> Double {
        low.count > high.count ? Double(low.top!)
            : Double(low.top! + high.top!) / 2
    }
}""",
   "why": "<b>Follow-ups:</b> if every number is in 0…100, use 101 counters and walk them (O(100) per median). If 99% are in that range, keep counters plus two plain counts for the values below and above."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "low (max first)", "high (min first)", "Median"],
  "rows": [["addNum(1)","1","",""],["addNum(2)","1","2",""],["findMedian","1","2","1.5"],["addNum(3)","2 1","3",""],["findMedian","2 1","3","2.0 ✓"]],
  "hit": 4, "note": "addNum(3): 3 enters low, moves to high (now 2 3); high is bigger, so 2 moves back down."},
 "side": [["Sorted array", "O(n) add", "O(n)", "Simple"],
          ["Two heaps", "O(log n) add", "O(n)", "Default answer"]],
 "trigger": "Running median, or anything that needs \"the middle\" of a changing set → <b>two heaps</b>.",
 "edges": "One value · all equal · negatives · even count averages two tops.",
 "related": "#480 Sliding Window Median · #502 IPO · #4 Median of Two Sorted Arrays",
 "recall": "low.push(x); high.push(low.pop()); if high bigger, low.push(high.pop()); median from tops.",
}

SLIDING_MEDIAN = {
 "id": "sliding-window-median", "lc": 480, "title": "Sliding Window Median", "diff": "Hard",
 "tags": ["Two heaps", "Lazy deletion", "Sliding window"], "tech": "Mark the leaving value; remove it only when it reaches a top",
 "problem": ["Return the median of every window of size k as it slides one step at a time across nums.",
             "Two heaps again, but now values must also leave. A heap can't delete from the middle, so remember the departed value in a <b>gone</b> count and throw it away when it surfaces at a top. A balance counter keeps the live halves even."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; values span the full 32-bit range.", "Average the two middles as Double, so the sum can't overflow."],
 "example": "[1, 3, -1, -3, 5, 3, 6, 7], k = 3\n→ [1, -1, -1, 3, 5, 6]",
 "example_note": "The windows are [1 3 −1], [3 −1 −3], [−1 −3 5], …",
 "approaches": [
  {"title": "Sort every window", "time": "O(n · k log k)", "space": "O(k)",
   "intuition": "slice, sort and read the middle, for each of the n − k + 1 windows.",
   "steps": ["For each start i: sort nums[i..&lt;i + k].", "Odd k: w[k / 2]; even: average the middles."],
   "note": "Too slow for k near n.",
   "code": """func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    (0...nums.count - k).map { i in
        let w = nums[i..<i + k].sorted()
        return k % 2 == 1 ? Double(w[k / 2])
            : (Double(w[k / 2 - 1]) + Double(w[k / 2])) / 2
    }
}"""},
  {"title": "Sorted window, binary-search remove and insert", "time": "O(n · k)", "space": "O(k)",
   "intuition": "keep the window sorted: binary-search the leaving value and remove it, binary-search the entering value and insert it.",
   "steps": ["w = first k sorted.", "Each step: remove at lowerBound(old), insert at lowerBound(new).", "Read the middle."],
   "note": "Memory moves make this fast in practice despite O(k) per step.",
   "code": """func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    var w = nums[0..<k].sorted()
    func lowerBound(_ x: Int) -> Int {
        var lo = 0, hi = w.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if w[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    func median() -> Double {
        k % 2 == 1 ? Double(w[k / 2])
            : (Double(w[k / 2 - 1]) + Double(w[k / 2])) / 2
    }
    var out = [median()]
    for i in k..<nums.count {
        w.remove(at: lowerBound(nums[i - k]))
        w.insert(nums[i], at: lowerBound(nums[i]))
        out.append(median())
    }
    return out
}"""},
  {"title": "Two heaps with lazy deletion", "time": "O(n log n)", "space": "O(n)",
   "intuition": "low holds the lower half (max on top), high the upper half. The leaving value is only counted in gone; balance records which side lost and gained a live value, and one move fixes it. Then pop dead values off both tops.",
   "steps": ["balance = old ≤ low.top ? −1 : +1; gone[old] += 1.", "Push new into low (+1) or high (−1).", "balance &lt; 0 → move high → low; &gt; 0 → move low → high.", "Prune gone values from both tops; record the median."],
   "note": "Dead values stay in the heaps until they surface, so the heaps can hold up to n items.",
   "code": """func medianSlidingWindow(_ nums: [Int], _ k: Int) -> [Double] {
    var low = Heap<Int>(by: >), high = Heap<Int>(by: <)
    var gone: [Int: Int] = [:]  // value → dead copies in a heap
    for x in nums[0..<k] { low.push(x) }
    for _ in 0..<k / 2 { high.push(low.pop()!) }
    func median() -> Double {
        k % 2 == 1 ? Double(low.top!)
            : (Double(low.top!) + Double(high.top!)) / 2
    }
    var out = [median()]
    for i in k..<nums.count {
        let old = nums[i - k], add = nums[i]
        var balance = old <= low.top! ? -1 : 1  // side that lost
        gone[old, default: 0] += 1
        if add <= low.top! { low.push(add); balance += 1 }
        else { high.push(add); balance -= 1 }
        if balance < 0 { low.push(high.pop()!) }  // low is short
        if balance > 0 { high.push(low.pop()!) }  // high is short
        while let t = low.top, gone[t, default: 0] > 0 {
            gone[t]! -= 1; low.pop()
        }
        while let t = high.top, gone[t, default: 0] > 0 {
            gone[t]! -= 1; high.pop()
        }
        out.append(median())
    }
    return out
}"""},
 ],
 "dry": {"intro": "the example · approach 3 (live values only)",
  "headers": ["Out, in", "balance", "low", "high", "Median"],
  "rows": [["start","","1 −1","3","1"],["1, −3","0","−1 −3","3","−1"],["3, 5","0","−1 −3","5","−1"],["−1, 3","−2 → move 5 down? no: 3 up","3 −3","5","3"],["−3, 6","−2","5 3","6","5"],["5, 7","−2","6 3","7","6 ✓"]],
  "hit": 5},
 "side": [["Sort each window", "O(n · k log k)", "O(k)", "Brute force"],
          ["Sorted window", "O(n · k)", "O(k)", "Short, fast in practice"],
          ["Two heaps, lazy", "O(n log n)", "O(n)", "Large k"]],
 "trigger": "Median (or any rank) of a <b>sliding</b> window → two heaps + <b>lazy deletion</b>, or a sorted window.",
 "edges": "k = 1 · k = n · duplicates of the leaving value · large values (average as Double).",
 "related": "#295 Find Median from Data Stream · #239 Sliding Window Maximum · #1825 Finding MK Average",
 "recall": "balance by side; gone[old] += 1; push new; one move fixes balance; prune both tops.",
}

IPO = {
 "id": "ipo", "lc": 502, "title": "IPO", "diff": "Hard",
 "tags": ["Greedy", "Sort + max-heap"], "tech": "Unlock projects by capital; always take the best unlocked profit",
 "problem": ["You start with capital w and can finish at most k distinct projects. Project i needs capital[i] to start and adds profits[i] to your capital. Return the final capital.",
             "Capital never goes down, so a project you can afford now stays affordable. Each round, unlock everything within budget into a max-heap of profits and take the best one."],
 "bullets": ["1 ≤ k ≤ 10⁵; 1 ≤ n ≤ 10⁵; 0 ≤ profits[i] ≤ 10⁴; 0 ≤ capital[i] ≤ 10⁹."],
 "example": "k = 2, w = 0\nprofits = [1, 2, 3]\ncapital = [0, 1, 1] → 4",
 "example_note": "Take project 0 (w = 1), then project 2 (w = 4).",
 "approaches": [
  {"title": "Each round, scan for the best affordable project", "time": "O(k · n)", "space": "O(n)",
   "intuition": "every round, look through all unused projects you can afford and take the most profitable.",
   "steps": ["Repeat k times: best = max profit with capital ≤ w, unused.", "None → stop.", "w += profit; mark used."],
   "note": "Rescans the same projects every round.",
   "code": """func findMaximizedCapital(
    _ k: Int, _ w: Int, _ profits: [Int], _ capital: [Int]
) -> Int {
    var w = w
    var used = [Bool](repeating: false, count: profits.count)
    for _ in 0..<k {
        var best = -1
        for i in profits.indices
        where !used[i] && capital[i] <= w {
            if best < 0 || profits[i] > profits[best] { best = i }
        }
        if best < 0 { break }  // nothing affordable
        used[best] = true
        w += profits[best]
    }
    return w
}"""},
  {"title": "Sort by capital + max-heap of unlocked profits", "time": "O(n log n)", "space": "O(n)",
   "intuition": "walk the projects in order of capital with a pointer; everything within budget goes into the heap once. Pop the biggest profit each round.",
   "steps": ["Sort indices by capital.", "Round: push profits while capital[order[j]] ≤ w.", "Heap empty → stop; else w += pop."],
   "note": "Each project enters and leaves the heap at most once.",
   "code": """func findMaximizedCapital(
    _ k: Int, _ w: Int, _ profits: [Int], _ capital: [Int]
) -> Int {
    let order = capital.indices.sorted { capital[$0] < capital[$1] }
    var h = Heap<Int>(by: >)  // profits we can afford
    var w = w, j = 0
    for _ in 0..<k {
        while j < order.count && capital[order[j]] <= w {
            h.push(profits[order[j]]); j += 1
        }
        guard let p = h.pop() else { break }  // stuck
        w += p
    }
    return w
}""",
   "why": "<b>Why greedy is safe:</b> taking the largest affordable profit gives the most capital after this round, and more capital only unlocks more projects. No other choice can leave you better placed for the next round."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Round", "w before", "Unlocked → heap", "Take", "w after"],
  "rows": [["1","0","p0 = 1","1","1"],["2","1","p1 = 2, p2 = 3","3","4 ✓"]],
  "hit": 1},
 "side": [["Scan each round", "O(k · n)", "O(n)", "Brute force"],
          ["Sort + max-heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Resources unlock options over time and you pick the best unlocked one → <b>sort by requirement + max-heap of value</b>.",
 "edges": "Nothing affordable at the start · k larger than n · zero profits.",
 "related": "#1383 Maximum Performance of a Team · #857 Minimum Cost to Hire K Workers · #630 Course Schedule III",
 "recall": "sort by capital; each round push affordable profits; w += maxHeap.pop() or stop.",
}

KTH_MATRIX = {
 "id": "kth-smallest-sorted-matrix", "lc": 378, "title": "Kth Smallest Element in a Sorted Matrix", "diff": "Medium",
 "tags": ["K-way merge", "Binary search on value"], "tech": "Merge rows with a heap, or count values ≤ mid",
 "problem": ["Every row and every column of an n × n matrix is sorted ascending. Return the k-th smallest element (counting duplicates). Use less than O(n²) memory.",
             "Each row is a sorted list, so merging rows with a heap finds the k-th value. Or guess a value and count how many entries are ≤ it with a staircase walk, then binary-search the guess."],
 "bullets": ["1 ≤ n ≤ 300; 1 ≤ k ≤ n²; −10⁹ ≤ values ≤ 10⁹."],
 "example": "[[1,  5,  9],\n [10, 11, 13],\n [12, 13, 15]], k = 8 → 13\n[[-5]], k = 1 → -5",
 "example_note": "Sorted: 1 5 9 10 11 12 13 13 15.",
 "approaches": [
  {"title": "Flatten and sort", "time": "O(n² log n)", "space": "O(n²)",
   "intuition": "put every value in one array, sort, index k − 1.",
   "steps": ["flatMap the rows.", "Sort; return [k − 1]."],
   "note": "Breaks the memory requirement.",
   "code": """func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    matrix.flatMap { $0 }.sorted()[k - 1]
}"""},
  {"title": "Min-heap merge of the rows", "time": "O(n + k log n)", "space": "O(n)",
   "intuition": "start with the first element of each row. Pop the smallest k − 1 times, pushing the next element of the popped row. The top is then the k-th.",
   "steps": ["Push (matrix[r][0], r, 0) for r &lt; min(n, k).", "k − 1 times: pop; push the next in that row.", "Return the top's value."],
   "note": "Rows beyond the k-th can't hold the answer, hence min(n, k).",
   "code": """func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    let n = matrix.count
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (val, r, c)
    for r in 0..<min(n, k) { h.push((matrix[r][0], r, 0)) }
    for _ in 1..<k {
        let (_, r, c) = h.pop()!
        if c + 1 < n { h.push((matrix[r][c + 1], r, c + 1)) }
    }
    return h.top!.0
}"""},
  {"title": "Binary search on the value", "time": "O(n log(max − min))", "space": "O(1)",
   "intuition": "count(mid) = entries ≤ mid, found by walking from the bottom-left corner: right when ≤ mid (a whole column part counts), up otherwise. The answer is the smallest mid with count ≥ k.",
   "steps": ["lo = top-left, hi = bottom-right.", "count from (n − 1, 0): ≤ mid → count += r + 1, c += 1; else r −= 1.", "count &lt; k → lo = mid + 1; else hi = mid."],
   "note": "The result is always a matrix value: the smallest one with count ≥ k.",
   "code": """func kthSmallest(_ matrix: [[Int]], _ k: Int) -> Int {
    let n = matrix.count
    var lo = matrix[0][0], hi = matrix[n - 1][n - 1]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        var count = 0, r = n - 1, c = 0  // staircase walk
        while r >= 0 && c < n {
            if matrix[r][c] <= mid { count += r + 1; c += 1 }
            else { r -= 1 }
        }
        if count < k { lo = mid + 1 } else { hi = mid }
    }
    return lo
}"""},
 ],
 "dry": {"intro": "the example, k = 8 · approach 3",
  "headers": ["lo", "hi", "mid", "count ≤ mid", "Move"],
  "rows": [["1","15","8","2","lo = 9"],["9","15","12","6","lo = 13"],["13","15","14","8","hi = 14"],["13","14","13","8","hi = 13"],["13","13","","","answer 13 ✓"]],
  "hit": 4},
 "side": [["Flatten + sort", "O(n² log n)", "O(n²)", "Brute force"],
          ["Heap merge", "O(n + k log n)", "O(n)", "Small k"],
          ["Value binary search", "O(n log range)", "O(1)", "Default answer"]],
 "trigger": "k-th smallest across several sorted lists → <b>heap merge</b>; sorted in both directions → <b>binary search on value + staircase count</b>.",
 "edges": "k = 1 or n² · duplicates · negative values (mid = lo + (hi − lo) / 2).",
 "related": "#373 Find K Pairs with Smallest Sums · #240 Search a 2D Matrix II · #668 Kth Smallest Number in Multiplication Table",
 "recall": "binary-search value; count ≤ mid from bottom-left (≤ → += r + 1, right; else up); count &lt; k → lo = mid + 1.",
}

K_PAIRS = {
 "id": "find-k-pairs-smallest-sums", "lc": 373, "title": "Find K Pairs with Smallest Sums", "diff": "Medium",
 "tags": ["K-way merge", "Min-heap"], "tech": "Row i of pairs is sorted; merge the rows lazily",
 "problem": ["nums1 and nums2 are sorted ascending. Return the k pairs (u, v), u from nums1 and v from nums2, with the smallest sums.",
             "Picture a grid where cell (i, j) holds nums1[i] + nums2[j]. Each row is sorted, so this is a k-way merge: start with column 0 of every row and, after popping (i, j), push (i, j + 1)."],
 "bullets": ["1 ≤ lengths ≤ 10⁵; 1 ≤ k ≤ 10⁴ (and k ≤ m · n).", "Pairs with equal sums may come in any order."],
 "example": "[1, 7, 11], [2, 4, 6], k = 3\n→ [[1, 2], [1, 4], [1, 6]]\n[1, 1, 2], [1, 2, 3], k = 2\n→ [[1, 1], [1, 1]]",
 "example_note": "In the first, every row-0 pair beats 7 + 2 = 9.",
 "approaches": [
  {"title": "Every pair, sorted", "time": "O(m · n log(m · n))", "space": "O(m · n)",
   "intuition": "build all m · n pairs, sort by sum, take k.",
   "steps": ["Double loop to build pairs.", "Sort by u + v; prefix k."],
   "note": "Up to 10¹⁰ pairs at full size.",
   "code": """func kSmallestPairs(_ nums1: [Int], _ nums2: [Int],
                    _ k: Int) -> [[Int]] {
    var all: [[Int]] = []
    for a in nums1 { for b in nums2 { all.append([a, b]) } }
    all.sort { $0[0] + $0[1] < $1[0] + $1[1] }
    return Array(all.prefix(k))
}"""},
  {"title": "Min-heap over row heads", "time": "O(k log k)", "space": "O(k)",
   "intuition": "seed the heap with (i, 0) for the first min(m, k) rows. Each pop is the next smallest sum; push its right neighbour (i, j + 1).",
   "steps": ["Push (nums1[i] + nums2[0], i, 0) for i &lt; min(m, k).", "Pop; append [nums1[i], nums2[j]].", "j + 1 &lt; n → push (i, j + 1). Stop at k."],
   "note": "Only moving right means no pair is pushed twice, so no visited set is needed.",
   "code": """func kSmallestPairs(_ nums1: [Int], _ nums2: [Int],
                    _ k: Int) -> [[Int]] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (sum, i, j)
    for i in 0..<min(nums1.count, k) {
        h.push((nums1[i] + nums2[0], i, 0))
    }
    var out: [[Int]] = []
    while out.count < k, let t = h.pop() {
        let (i, j) = (t.1, t.2)
        out.append([nums1[i], nums2[j]])
        if j + 1 < nums2.count {
            h.push((nums1[i] + nums2[j + 1], i, j + 1))
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "[1, 7, 11], [2, 4, 6], k = 3 · approach 2",
  "headers": ["Heap (sum i j)", "Pop", "Output", "Push"],
  "rows": [["3·0·0, 9·1·0, 13·2·0","3","[1, 2]","5·0·1"],["5·0·1, 9, 13","5","[1, 4]","7·0·2"],["7·0·2, 9, 13","7","[1, 6] ✓",""]],
  "hit": 2},
 "side": [["All pairs", "O(mn log mn)", "O(mn)", "Brute force"],
          ["Heap merge", "O(k log k)", "O(k)", "Default answer"]],
 "trigger": "Smallest k combinations from sorted inputs → treat each row as a sorted list and <b>k-way merge</b> lazily.",
 "edges": "k larger than m · n · duplicates · negative values.",
 "related": "#378 Kth Smallest Element in a Sorted Matrix · #23 Merge k Sorted Lists · #719 Find K-th Smallest Pair Distance",
 "recall": "seed (i, 0) for i &lt; min(m, k); pop → output, push (i, j + 1); stop at k.",
}

MERGE_K = {
 "id": "merge-k-sorted-lists", "lc": 23, "title": "Merge k Sorted Lists", "diff": "Hard",
 "tags": ["K-way merge", "Linked list", "Divide and conquer"], "tech": "Heap of heads, or merge in pairs",
 "problem": ["Merge k sorted linked lists into one sorted linked list and return its head.",
             "The next node of the result is always the smallest of the k current heads. A min-heap of heads finds it in O(log k). Merging lists in pairs, like merge sort's merge step, also gets O(N log k)."],
 "bullets": ["0 ≤ k ≤ 10⁴; up to 10⁴ nodes in total; each list is sorted."],
 "example": "[[1, 4, 5], [1, 3, 4], [2, 6]]\n→ [1, 1, 2, 3, 4, 4, 5, 6]\n[] → []\n[[]] → []",
 "example_note": "N = total nodes, k = number of lists.",
 "approaches": [
  {"title": "Collect, sort, rebuild", "time": "O(N log N)", "space": "O(N)",
   "intuition": "read every value, sort, and build a fresh list.",
   "steps": ["Walk each list into vals.", "Sort.", "Build new nodes behind a dummy."],
   "note": "Ignores that the lists are already sorted, and allocates N new nodes.",
   "code": """func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    var vals: [Int] = []
    for var node in lists {
        while let n = node { vals.append(n.val); node = n.next }
    }
    let dummy = ListNode(0)
    var tail = dummy
    for v in vals.sorted() {
        tail.next = ListNode(v); tail = tail.next!
    }
    return dummy.next
}"""},
  {"title": "Min-heap of the current heads", "time": "O(N log k)", "space": "O(k)",
   "intuition": "the heap holds one node per non-empty list. Pop the smallest, link it, push its next.",
   "steps": ["Push every non-nil head.", "Pop → tail.next = node.", "node.next exists → push it."],
   "note": "Relinks existing nodes; no new allocations.",
   "code": """func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    var h = Heap<ListNode> { $0.val < $1.val }
    for case let node? in lists { h.push(node) }
    let dummy = ListNode(0)
    var tail = dummy
    while let node = h.pop() {
        tail.next = node; tail = node
        if let next = node.next { h.push(next) }
    }
    return dummy.next
}"""},
  {"title": "Merge in pairs (divide and conquer)", "time": "O(N log k)", "space": "O(1)",
   "intuition": "merge lists 0+1, 2+3, …, then 0+2, 4+6, …, doubling the step. Every node takes part in log k merges.",
   "steps": ["step = 1.", "For i in stride(0, count − step, 2 · step): lists[i] = merge(lists[i], lists[i + step]).", "step *= 2; answer in lists[0]."],
   "note": "Iterative, so no recursion stack.",
   "code": """func mergeKLists(_ lists: [ListNode?]) -> ListNode? {
    guard !lists.isEmpty else { return nil }
    var lists = lists, step = 1
    while step < lists.count {
        for i in stride(from: 0, to: lists.count - step,
                        by: 2 * step) {
            lists[i] = merge(lists[i], lists[i + step])
        }
        step *= 2
    }
    return lists[0]
}

private func merge(_ a: ListNode?, _ b: ListNode?) -> ListNode? {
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
 ],
 "dry": {"intro": "a = 1 4 5, b = 1 3 4, c = 2 6 · approach 2",
  "headers": ["Heap", "Pop", "Push", "Result so far"],
  "rows": [["1a 1b 2c","1a","4a","1"],["1b 2c 4a","1b","3b","1 1"],["2c 3b 4a","2c","6c","1 1 2"],["3b 4a 6c","3b","4b","1 1 2 3"],["4a 4b 6c","4a, 4b, 5a, 6c","5a","… 4 4 5 6 ✓"]],
  "hit": 4},
 "side": [["Sort all values", "O(N log N)", "O(N)", "Brute force"],
          ["Heap of heads", "O(N log k)", "O(k)", "Default answer"],
          ["Pairwise merge", "O(N log k)", "O(1)", "No heap needed"]],
 "trigger": "Merge k sorted sequences → <b>min-heap of heads</b> (or pairwise merge, log k rounds).",
 "edges": "Empty array · empty lists inside · one list · equal values across lists.",
 "related": "#21 Merge Two Sorted Lists · #378 Kth Smallest Element in a Sorted Matrix · #632 Smallest Range Covering Elements from K Lists",
 "recall": "push heads; pop smallest → link; push its next; dummy.next.",
}

SMALLEST_RANGE = {
 "id": "smallest-range-k-lists", "lc": 632, "title": "Smallest Range Covering Elements from K Lists", "diff": "Hard",
 "tags": ["K-way merge", "Sliding window"], "tech": "One pointer per list; the heap gives the min, track the max",
 "problem": ["Given k sorted lists, find the smallest range [a, b] that includes at least one number from each list. A narrower range wins; for equal widths, the one with smaller a wins.",
             "Keep one current value from each list. The range they span is [min, max]. The only way to shrink it is to advance the list holding the minimum, so pop it from a min-heap and push that list's next value."],
 "bullets": ["1 ≤ k ≤ 3500; 1 ≤ list length ≤ 50; −10⁵ ≤ values ≤ 10⁵."],
 "example": "[[4, 10, 15, 24, 26],\n [0, 9, 12, 20],\n [5, 18, 22, 30]] → [20, 24]\n[[1, 2, 3], [1, 2, 3]] → [1, 1]",
 "example_note": "24, 20 and 22 come one from each list.",
 "approaches": [
  {"title": "Merge everything, then a sliding window", "time": "O(N log N)", "space": "O(N)",
   "intuition": "sort all (value, list) pairs; find the shortest window of that array that contains every list, like Minimum Window Substring.",
   "steps": ["Build and sort (value, list) pairs.", "Expand right; count lists covered.", "While all k covered: record, then shrink left."],
   "note": "N = total numbers. Simple to reason about.",
   "code": """func smallestRange(_ nums: [[Int]]) -> [Int] {
    var all: [(Int, Int)] = []  // (value, list)
    for (i, list) in nums.enumerated() {
        for v in list { all.append((v, i)) }
    }
    all.sort { $0.0 < $1.0 }
    var have = [Int](repeating: 0, count: nums.count)
    var covered = 0, left = 0
    var best = [all[0].0, all[all.count - 1].0]
    for (v, i) in all {
        if have[i] == 0 { covered += 1 }
        have[i] += 1
        while covered == nums.count {  // shrink from the left
            let (lv, li) = all[left]
            if v - lv < best[1] - best[0] { best = [lv, v] }
            have[li] -= 1
            if have[li] == 0 { covered -= 1 }
            left += 1
        }
    }
    return best
}"""},
  {"title": "Min-heap of one value per list + running max", "time": "O(N log k)", "space": "O(k)",
   "intuition": "the heap holds each list's current value; hi is the largest of them. Pop the min to get the range [min, hi]; then advance that list. When any list runs out, no later range can cover it.",
   "steps": ["Push each list's first value; hi = their max.", "Pop (lo, i, j); record [lo, hi] if narrower.", "j is the last of list i → stop; else push its next, hi = max(hi, next)."],
   "note": "Strictly narrower only, so the first of equal widths (smaller a) is kept.",
   "code": """func smallestRange(_ nums: [[Int]]) -> [Int] {
    var h = Heap<(Int, Int, Int)> { $0.0 < $1.0 }  // (v, list, j)
    var hi = Int.min
    for (i, list) in nums.enumerated() {
        h.push((list[0], i, 0)); hi = max(hi, list[0])
    }
    var best = [h.top!.0, hi]
    while true {
        let (lo, i, j) = h.pop()!
        if hi - lo < best[1] - best[0] { best = [lo, hi] }
        if j + 1 == nums[i].count { return best }  // list i is done
        let next = nums[i][j + 1]
        h.push((next, i, j + 1)); hi = max(hi, next)
    }
}"""},
 ],
 "dry": {"intro": "the first example · approach 2",
  "headers": ["Pop", "List", "Range [lo, hi]", "Best", "Push"],
  "rows": [["0","1","[0, 5]","[0, 5]","9"],["4","0","[4, 9]","[0, 5]","10"],["5","2","[5, 10]","[0, 5]","18"],["9, 10, 12","1, 0, 1","widths 9, 8, 6","[0, 5]","12, 15, 20"],["15","0","[15, 20]","[0, 5] (tie)","24"],["18","2","[18, 24]","[0, 5]","22"],["20","1","[20, 24]","[20, 24]","list 1 done ✓"]],
  "hit": 6},
 "side": [["Merge + window", "O(N log N)", "O(N)", "Familiar pattern"],
          ["Heap + max", "O(N log k)", "O(k)", "Default answer"]],
 "trigger": "Pick one element from each of k sorted lists to minimise max − min → <b>heap of current elements + running max</b>.",
 "edges": "One list → [first, first] · identical lists · a list of length 1 ends things quickly.",
 "related": "#76 Minimum Window Substring · #23 Merge k Sorted Lists · #378 Kth Smallest Element in a Sorted Matrix",
 "recall": "heap of (value, list, idx) + hi; pop lo → try [lo, hi]; stop when that list ends; push next, update hi.",
}

TOP_K = [LAST_STONE, KTH_STREAM, TOP_K_FREQ, TOP_K_WORDS, K_CLOSEST]
TWO_HEAPS = [MEDIAN_STREAM, SLIDING_MEDIAN, IPO]
K_WAY = [KTH_MATRIX, K_PAIRS, MERGE_K, SMALLEST_RANGE]
