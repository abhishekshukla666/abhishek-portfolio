# Topic 29 · Longest Increasing Subsequence (AlgoMaster AM-600; no sub-topics → cheat card). 6 problems.
# Tested in /home/claude/tests/lis_ports.py.

LIS = {
 "id": "longest-increasing-subsequence", "lc": 300, "title": "Longest Increasing Subsequence", "diff": "Medium",
 "tags": ["LIS", "Binary search", "Patience sorting"], "tech": "tails[k] = smallest possible end of an increasing run of length k + 1",
 "problem": ["Return the length of the longest strictly increasing subsequence of nums (elements in order, not necessarily adjacent).",
             "O(n²): dp[i] = longest run ending at i = 1 + best dp[j] with nums[j] &lt; nums[i]. O(n log n): keep tails, where tails[k] is the smallest value that can end a run of length k + 1. tails is sorted, so each new number either extends it or replaces the first tail ≥ it (binary search)."],
 "bullets": ["1 ≤ n ≤ 2500; −10⁴ ≤ nums[i] ≤ 10⁴."],
 "example": "[10, 9, 2, 5, 3, 7, 101, 18] → 4\n[0, 1, 0, 3, 2, 3] → 4\n[7, 7, 7, 7] → 1",
 "example_note": "First: 2, 3, 7, 101 (or 2, 5, 7, 18).",
 "approaches": [
  {"title": "Take or skip with the previous index", "time": "O(n²) states", "space": "O(n²)",
   "intuition": "f(i, prev) = longest run from i onward when the last taken element is prev. Take nums[i] only if it's larger.",
   "steps": ["Skip: f(i + 1, prev).", "Take if prev is none or nums[i] &gt; nums[prev]: 1 + f(i + 1, i).", "Memoise on (i, prev)."],
   "note": "Without the memo it's O(2ⁿ).",
   "code": """func lengthOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var memo = [[Int]](repeating: [Int](repeating: -1, count: n + 1),
                       count: n)
    func f(_ i: Int, _ prev: Int) -> Int {  // prev = -1: none yet
        if i == n { return 0 }
        if memo[i][prev + 1] >= 0 { return memo[i][prev + 1] }
        var best = f(i + 1, prev)
        if prev < 0 || nums[i] > nums[prev] {
            best = max(best, 1 + f(i + 1, i))
        }
        memo[i][prev + 1] = best
        return best
    }
    return f(0, -1)
}"""},
  {"title": "dp[i] = longest run ending at i", "time": "O(n²)", "space": "O(n)",
   "intuition": "the run ending at i extends the best run ending at some earlier, smaller element.",
   "steps": ["dp = all 1s.", "For j &lt; i with nums[j] &lt; nums[i]: dp[i] = max(dp[i], dp[j] + 1).", "Return max(dp)."],
   "note": "The standard O(n²) DP; the base for counting variants.",
   "code": """func lengthOfLIS(_ nums: [Int]) -> Int {
    var dp = [Int](repeating: 1, count: nums.count)
    for i in nums.indices {
        for j in 0..<i where nums[j] < nums[i] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}"""},
  {"title": "Tails + binary search", "time": "O(n log n)", "space": "O(n)",
   "intuition": "a smaller tail is always better: it can be extended by more numbers. For x, find the first tail ≥ x: replace it, or append if none.",
   "steps": ["Binary search for the first tails[m] ≥ x.", "Found → replace; else append.", "Answer = tails.count."],
   "note": "tails is not itself an LIS; only its length is meaningful.",
   "code": """func lengthOfLIS(_ nums: [Int]) -> Int {
    var tails: [Int] = []  // sorted
    for x in nums {
        var lo = 0, hi = tails.count
        while lo < hi {  // first tail >= x
            let m = (lo + hi) / 2
            if tails[m] < x { lo = m + 1 } else { hi = m }
        }
        if lo == tails.count { tails.append(x) } else { tails[lo] = x }
    }
    return tails.count
}"""},
 ],
 "dry": {"intro": "[10, 9, 2, 5, 3, 7, 101, 18] · approach 3",
  "headers": ["x", "Action", "tails"],
  "rows": [["10, 9, 2","replace slot 0","2"],["5","append","2 5"],["3","replace 5","2 3"],["7, 101","append","2 3 7 101"],["18","replace 101","2 3 7 18 → 4 ✓"]],
  "hit": 4},
 "side": [["Memo (i, prev)", "O(n²)", "O(n²)", "From the recursion"],
          ["dp ending at i", "O(n²)", "O(n)", "Counting / reconstruct"],
          ["Tails", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Longest <b>increasing</b> (or chain-like) subsequence → dp ending at i, or tails + binary search.",
 "edges": "All equal → 1 (strict) · strictly decreasing → 1 · for non-decreasing, search for the first tail &gt; x.",
 "related": "#673 Number of LIS · #354 Russian Doll Envelopes · #1671 Minimum Removals to Make Mountain Array",
 "recall": "first tail ≥ x: replace, else append; answer tails.count.",
}

NUM_LIS = {
 "id": "number-of-lis", "lc": 673, "title": "Number of Longest Increasing Subsequence", "diff": "Medium",
 "tags": ["LIS", "Counting", "Fenwick tree"], "tech": "Track (length, count) of the best run ending at each element",
 "problem": ["Return how many longest strictly increasing subsequences nums has.",
             "Extend the O(n²) LIS DP: alongside len[i] keep cnt[i], the number of runs of that length ending at i. A longer extension resets the count; an equal one adds to it. A Fenwick tree over value ranks gives the same (length, count) for all smaller values in O(log n)."],
 "bullets": ["1 ≤ n ≤ 2000; −10⁶ ≤ nums[i] ≤ 10⁶; the answer fits a 32-bit integer."],
 "example": "[1, 3, 5, 4, 7] → 2\n[2, 2, 2, 2, 2] → 5",
 "example_note": "First: 1 3 5 7 and 1 3 4 7. Second: each single 2.",
 "approaches": [
  {"title": "Enumerate every subsequence", "time": "O(2ⁿ · n)", "space": "O(n)",
   "intuition": "check each subset in order; track the longest increasing length and how many reach it.",
   "steps": ["Each mask = one subsequence.", "Skip if not strictly increasing.", "Update (best, count)."],
   "note": "Only for checking small inputs.",
   "code": """func findNumberOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = 0, count = 0
    for mask in 1..<(1 << n) {
        let s = (0..<n).filter { mask >> $0 & 1 == 1 }.map { nums[$0] }
        guard zip(s, s.dropFirst()).allSatisfy({ $0 < $1 }) else {
            continue
        }
        if s.count > best { (best, count) = (s.count, 1) }
        else if s.count == best { count += 1 }
    }
    return count
}"""},
  {"title": "Length and count per index", "time": "O(n²)", "space": "O(n)",
   "intuition": "for every j &lt; i with nums[j] &lt; nums[i]: a longer run ending at i takes over cnt[j]; a tie adds cnt[j].",
   "steps": ["len, cnt = all 1s.", "Longer: len[i] = len[j] + 1, cnt[i] = cnt[j]; equal: cnt[i] += cnt[j].", "Sum cnt where len is maximal."],
   "note": "The expected interview answer.",
   "code": """func findNumberOfLIS(_ nums: [Int]) -> Int {
    let n = nums.count
    var len = [Int](repeating: 1, count: n), cnt = len
    for i in 0..<n {
        for j in 0..<i where nums[j] < nums[i] {
            if len[j] + 1 > len[i] {
                len[i] = len[j] + 1
                cnt[i] = cnt[j]  // a longer run takes over
            } else if len[j] + 1 == len[i] {
                cnt[i] += cnt[j]  // another way to tie
            }
        }
    }
    let best = len.max()!
    return (0..<n).filter { len[$0] == best }.reduce(0) { $0 + cnt[$1] }
}"""},
  {"title": "Fenwick tree of (length, count)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "rank the values. Querying ranks below x returns the best (length, count) among smaller values already seen; store (length + 1, count) at x's rank.",
   "steps": ["merge: longer length wins; equal lengths add counts.", "q = query(rank − 1); store (q.len + 1, max(q.cnt, 1)).", "Answer = query(all).count."],
   "note": "Equal values share a rank, so they can't extend each other.",
   "code": """func findNumberOfLIS(_ nums: [Int]) -> Int {
    let vals = Array(Set(nums)).sorted(), m = vals.count
    let rank = Dictionary(uniqueKeysWithValues:
                          vals.enumerated().map { ($1, $0 + 1) })
    var tree = [(len: Int, cnt: Int)](repeating: (0, 0), count: m + 1)
    func merge(_ a: (len: Int, cnt: Int), _ b: (len: Int, cnt: Int))
        -> (len: Int, cnt: Int) {
        if a.len != b.len { return a.len > b.len ? a : b }
        return (a.len, a.cnt + b.cnt)
    }
    func query(_ i: Int) -> (len: Int, cnt: Int) {
        var i = i, r = (len: 0, cnt: 0)
        while i > 0 { r = merge(r, tree[i]); i -= i & -i }
        return r
    }
    for x in nums {
        let q = query(rank[x]! - 1)  // best among smaller values
        var i = rank[x]!
        while i <= m {
            tree[i] = merge(tree[i], (q.len + 1, max(q.cnt, 1)))
            i += i & -i
        }
    }
    return query(m).cnt
}"""},
 ],
 "dry": {"intro": "[1, 3, 5, 4, 7] · approach 2",
  "headers": ["i", "x", "len", "cnt", "Why"],
  "rows": [["0","1","1","1","start"],["1","3","2","1","after 1"],["2","5","3","1","after 3"],["3","4","3","1","after 3"],["4","7","4","1 + 1 = 2","after 5 and after 4"],["","","best 4","2 ✓",""]],
  "hit": 4},
 "side": [["All subsets", "O(2ⁿ·n)", "O(n)", "Checking only"],
          ["len + cnt", "O(n²)", "O(n)", "Default answer"],
          ["Fenwick", "O(n log n)", "O(n)", "Large n"]],
 "trigger": "<b>How many</b> optimal subsequences → carry a count beside each length: longer resets, equal adds.",
 "edges": "All equal → n · strictly increasing → 1 · several ends share the max length.",
 "related": "#300 Longest Increasing Subsequence · #354 Russian Doll Envelopes · #2407 Longest Increasing Subsequence II",
 "recall": "len[j] + 1 &gt; len[i] → take cnt[j]; == → add cnt[j]; sum cnt at max len.",
}

STR_CHAIN = {
 "id": "longest-string-chain", "lc": 1048, "title": "Longest String Chain", "diff": "Medium",
 "tags": ["LIS on strings", "Hash map", "Sort by length"], "tech": "Sort by length; best[w] = 1 + max best[w minus one letter]",
 "problem": ["A word a is a predecessor of b if inserting exactly one letter anywhere in a gives b. Return the length of the longest chain w₁ → w₂ → … where each word is a predecessor of the next.",
             "Like LIS, but the order is by length and the \"increasing\" test is \"one letter added\". Sort by length so every predecessor is processed first. Then for each word, delete each letter in turn and look the result up in a map of best chain lengths."],
 "bullets": ["1 ≤ words.length ≤ 1000; 1 ≤ length ≤ 16; lowercase letters."],
 "example": "[\"a\", \"b\", \"ba\", \"bca\", \"bda\", \"bdca\"]\n→ 4\n[\"abcd\", \"dbqa\"] → 1",
 "example_note": "First: a → ba → bda → bdca.",
 "approaches": [
  {"title": "LIS over words sorted by length", "time": "O(n² · L)", "space": "O(n)",
   "intuition": "dp[i] = longest chain ending at word i. Check every shorter word j with a two-pointer \"is predecessor\" test.",
   "steps": ["Sort by length.", "isPred(a, b): lengths differ by 1 and a is a subsequence of b.", "dp[i] = max(dp[j] + 1)."],
   "note": "A million pairs × 16 letters: fine for n = 1000.",
   "code": """func longestStrChain(_ words: [String]) -> Int {
    let w = words.map { Array($0) }.sorted { $0.count < $1.count }
    func isPred(_ a: [Character], _ b: [Character]) -> Bool {
        guard b.count == a.count + 1 else { return false }
        var i = 0
        for ch in b where i < a.count && a[i] == ch { i += 1 }
        return i == a.count  // a is a subsequence of b
    }
    var dp = [Int](repeating: 1, count: w.count)
    for i in w.indices {
        for j in 0..<i where isPred(w[j], w[i]) {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}"""},
  {"title": "Hash map, delete one letter", "time": "O(n · L²)", "space": "O(n · L)",
   "intuition": "instead of testing every earlier word, generate the L candidates for a predecessor (delete each position) and look them up.",
   "steps": ["Sort by length.", "best[w] = 1 + max best[w without letter k].", "Track the overall maximum."],
   "note": "Faster when there are many words.",
   "code": """func longestStrChain(_ words: [String]) -> Int {
    var best: [String: Int] = [:], answer = 0
    for word in words.sorted(by: { $0.count < $1.count }) {
        let c = Array(word)
        var b = 1
        for k in c.indices {
            var shorter = c
            shorter.remove(at: k)  // candidate predecessor
            b = max(b, (best[String(shorter)] ?? 0) + 1)
        }
        best[word] = b
        answer = max(answer, b)
    }
    return answer
}"""},
 ],
 "dry": {"intro": "[\"a\", \"b\", \"ba\", \"bca\", \"bda\", \"bdca\"] · approach 2",
  "headers": ["Word", "Deletions found", "best"],
  "rows": [["a, b","none","1, 1"],["ba","a (1), b (1)","2"],["bca","ba (2)","3"],["bda","ba (2)","3"],["bdca","bca (3), bda (3)","4 ✓"]],
  "hit": 4},
 "side": [["Pairwise LIS", "O(n²·L)", "O(n)", "Generic test"],
          ["Map + deletions", "O(n·L²)", "O(n·L)", "Default answer"]],
 "trigger": "Chains where each step <b>adds one element</b> → sort by size, dp keyed by the item, look up its one-smaller forms.",
 "edges": "No chains → 1 · duplicate words · words of the same length never link.",
 "related": "#300 Longest Increasing Subsequence · #646 Maximum Length of Pair Chain · #368 Largest Divisible Subset",
 "recall": "sort by length; best[w] = 1 + max best[w minus letter k].",
}

PAIR_CHAIN = {
 "id": "maximum-length-pair-chain", "lc": 646, "title": "Maximum Length of Pair Chain", "diff": "Medium",
 "tags": ["LIS", "Greedy", "Intervals"], "tech": "Sort by end; take every pair that starts after the last end",
 "problem": ["Pair [c, d] can follow [a, b] if b &lt; c. Using pairs in any order, return the length of the longest chain.",
             "The DP view: sort by start and run LIS where \"increasing\" means p[j].end &lt; p[i].start. The greedy view: this is activity selection. Sort by end and keep taking the pair that finishes earliest among those that can follow."],
 "bullets": ["1 ≤ n ≤ 1000; −1000 ≤ a &lt; b ≤ 1000."],
 "example": "[[1, 2], [2, 3], [3, 4]] → 2\n[[1, 2], [7, 8], [4, 5]] → 3",
 "example_note": "First: [1, 2] → [3, 4]; [2, 3] can't follow [1, 2] (2 is not &lt; 2).",
 "approaches": [
  {"title": "LIS-style DP", "time": "O(n²)", "space": "O(n)",
   "intuition": "after sorting by start, dp[i] = longest chain ending with pair i = 1 + best dp[j] whose end is before pair i's start.",
   "steps": ["Sort by start.", "dp[i] = max(dp[j] + 1) for p[j][1] &lt; p[i][0].", "Return max(dp)."],
   "note": "Direct reuse of the LIS DP.",
   "code": """func findLongestChain(_ pairs: [[Int]]) -> Int {
    let p = pairs.sorted { $0[0] < $1[0] }
    var dp = [Int](repeating: 1, count: p.count)
    for i in p.indices {
        for j in 0..<i where p[j][1] < p[i][0] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}"""},
  {"title": "Greedy by earliest end", "time": "O(n log n)", "space": "O(n)",
   "intuition": "ending as early as possible leaves the most room for later pairs, so taking the earliest-ending compatible pair is never worse.",
   "steps": ["Sort by end.", "Take a pair if its start &gt; the last taken end.", "Count the taken pairs."],
   "note": "Same proof as Non-overlapping Intervals.",
   "code": """func findLongestChain(_ pairs: [[Int]]) -> Int {
    var end = Int.min, count = 0
    for p in pairs.sorted(by: { $0[1] < $1[1] }) where p[0] > end {
        count += 1
        end = p[1]  // finish as early as possible
    }
    return count
}"""},
 ],
 "dry": {"intro": "[[1, 2], [7, 8], [4, 5]] · approach 2 (sorted by end)",
  "headers": ["Pair", "start &gt; end?", "count", "end"],
  "rows": [["[1, 2]","yes (−∞)","1","2"],["[4, 5]","4 &gt; 2 yes","2","5"],["[7, 8]","7 &gt; 5 yes","3 ✓","8"]],
  "hit": 2},
 "side": [["LIS DP", "O(n²)", "O(n)", "Pattern practice"],
          ["Greedy by end", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Longest chain of <b>intervals</b> where each starts after the previous ends → greedy by end (or LIS DP).",
 "edges": "One pair → 1 · touching ends don't chain (strict) · negative values.",
 "related": "#435 Non-overlapping Intervals · #300 Longest Increasing Subsequence · #452 Minimum Arrows to Burst Balloons",
 "recall": "sort by end; take if start &gt; last end.",
}

ARITH = {
 "id": "longest-arithmetic-subsequence", "lc": 1027, "title": "Longest Arithmetic Subsequence", "diff": "Medium",
 "tags": ["DP over (index, difference)"], "tech": "dp[i][d] = longest arithmetic run ending at i with step d",
 "problem": ["Return the length of the longest arithmetic subsequence of nums (a subsequence whose consecutive differences are all equal).",
             "Any two elements j &lt; i start a run with difference d = nums[i] − nums[j]. A run ending at j with the same d extends by one. So store, for every index, the best length for each difference."],
 "bullets": ["2 ≤ n ≤ 1000; 0 ≤ nums[i] ≤ 500."],
 "example": "[3, 6, 9, 12] → 4\n[9, 4, 7, 2, 10] → 3\n[20, 1, 15, 3, 10, 5, 8] → 4",
 "example_note": "Second: 4, 7, 10. Third: 20, 15, 10, 5.",
 "approaches": [
  {"title": "Fix the first two, extend greedily", "time": "O(n³)", "space": "O(1)",
   "intuition": "the first two elements fix the difference. Then scan forward and take every element equal to last + d; taking the earliest match is never worse.",
   "steps": ["For each pair (i, j): d = nums[j] − nums[i].", "Walk k &gt; j, extend when nums[k] − last == d.", "Track the best count."],
   "note": "10⁹ steps at n = 1000: too slow, but obviously correct.",
   "code": """func longestArithSeqLength(_ nums: [Int]) -> Int {
    let n = nums.count
    var best = 2
    for i in 0..<n {
        for j in i + 1..<n {
            let d = nums[j] - nums[i]
            var last = nums[j], count = 2
            for k in j + 1..<n where nums[k] - last == d {
                count += 1
                last = nums[k]
            }
            best = max(best, count)
        }
    }
    return best
}"""},
  {"title": "dp[index][difference]", "time": "O(n²)", "space": "O(n · 1001)",
   "intuition": "differences lie in −500 … 500, so shift by 500 and use an array. dp[i][d] = max(dp[j][d], 1) + 1: either extend a run ending at j or start a new pair.",
   "steps": ["For i, for j &lt; i: d = nums[i] − nums[j] + 500.", "dp[i][d] = max(dp[j][d], 1) + 1.", "Track the maximum."],
   "note": "A dictionary per index works too when values are unbounded.",
   "code": """func longestArithSeqLength(_ nums: [Int]) -> Int {
    let n = nums.count
    let row = [Int](repeating: 0, count: 1001)
    var dp = [[Int]](repeating: row, count: n), best = 2
    for i in 0..<n {
        for j in 0..<i {
            let d = nums[i] - nums[j] + 500  // shift to 0...1000
            dp[i][d] = max(dp[j][d], 1) + 1  // extend or start
            best = max(best, dp[i][d])
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "[3, 6, 9, 12] · approach 2 (d unshifted)",
  "headers": ["i", "Pairs (j → i)", "Best for d = 3"],
  "rows": [["1 (6)","3 → 6: d 3","2"],["2 (9)","3 → 9: d 6 = 2 · 6 → 9: d 3","3"],["3 (12)","… 9 → 12: d 3","4 ✓"]],
  "hit": 2},
 "side": [["Greedy extension", "O(n³)", "O(1)", "Brute force"],
          ["dp[i][d]", "O(n²)", "O(n · range)", "Default answer"]],
 "trigger": "Longest subsequence with a <b>fixed step</b> → state = (end index, difference).",
 "edges": "n = 2 → 2 · all equal (d = 0) → n · negative differences (shift).",
 "related": "#1218 Longest Arithmetic Subsequence of Given Difference · #446 Arithmetic Slices II · #873 Length of Longest Fibonacci Subsequence",
 "recall": "dp[i][d] = max(dp[j][d], 1) + 1 over j &lt; i.",
}

ENVELOPES = {
 "id": "russian-doll-envelopes", "lc": 354, "title": "Russian Doll Envelopes", "diff": "Hard",
 "tags": ["LIS in 2-D", "Sorting trick", "Binary search"], "tech": "Sort by width ↑, height ↓; then LIS on heights",
 "problem": ["An envelope fits inside another if both its width and height are strictly smaller. Return the most envelopes you can nest.",
             "Sorting by width reduces the problem to LIS on heights, except equal widths can't nest. Sorting equal widths by height descending stops them from forming an increasing run with each other, so a plain strict LIS on heights is the answer."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ w, h ≤ 10⁵."],
 "example": "[[5, 4], [6, 4], [6, 7], [2, 3]] → 3\n[[1, 1], [1, 1], [1, 1]] → 1",
 "example_note": "First: [2, 3] → [5, 4] → [6, 7].",
 "approaches": [
  {"title": "Sort, then O(n²) DP", "time": "O(n²)", "space": "O(n)",
   "intuition": "after sorting by width, dp[i] = most envelopes nested ending with i, checking both dimensions for every earlier j.",
   "steps": ["Sort by (w, h).", "dp[i] = max(dp[j] + 1) where both dimensions are smaller.", "Return max(dp)."],
   "note": "Times out at n = 10⁵.",
   "code": """func maxEnvelopes(_ envelopes: [[Int]]) -> Int {
    let e = envelopes.sorted { ($0[0], $0[1]) < ($1[0], $1[1]) }
    var dp = [Int](repeating: 1, count: e.count)
    for i in e.indices {
        for j in 0..<i where e[j][0] < e[i][0] && e[j][1] < e[i][1] {
            dp[i] = max(dp[i], dp[j] + 1)
        }
    }
    return dp.max()!
}"""},
  {"title": "Width ↑, height ↓, LIS with tails", "time": "O(n log n)", "space": "O(n)",
   "intuition": "with equal widths in decreasing height, at most one of them can be in any increasing height run. So strict LIS on heights counts only valid nestings.",
   "steps": ["Sort by w ascending, h descending.", "tails over heights: replace the first ≥ h, else append.", "Return tails.count."],
   "note": "The descending tie-break is the whole trick.",
   "code": """func maxEnvelopes(_ envelopes: [[Int]]) -> Int {
    let e = envelopes.sorted {
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var tails: [Int] = []
    for env in e {
        let h = env[1]
        var lo = 0, hi = tails.count
        while lo < hi {  // first tail >= h
            let m = (lo + hi) / 2
            if tails[m] < h { lo = m + 1 } else { hi = m }
        }
        if lo == tails.count { tails.append(h) } else { tails[lo] = h }
    }
    return tails.count
}"""},
 ],
 "dry": {"intro": "[[5, 4], [6, 4], [6, 7], [2, 3]] · approach 2",
  "headers": ["Sorted", "h", "tails"],
  "rows": [["[2, 3]","3","3"],["[5, 4]","4","3 4"],["[6, 7]","7","3 4 7"],["[6, 4]","4","3 4 7 (4 replaces 4) → 3 ✓"]],
  "hit": 3,
  "note": "Sorted with h ascending, [6, 4] then [6, 7] would wrongly give 4."},
 "side": [["Sort + O(n²)", "O(n²)", "O(n)", "Small n"],
          ["w ↑ h ↓ + tails", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Nest items <b>strictly in two dimensions</b> → sort one ascending with ties descending, LIS on the other.",
 "edges": "All identical → 1 · equal widths · equal heights.",
 "related": "#300 Longest Increasing Subsequence · #1691 Maximum Height by Stacking Cuboids · #646 Maximum Length of Pair Chain",
 "recall": "sort (w ↑, h ↓); LIS on h with tails.",
}

PROBLEMS = [LIS, NUM_LIS, STR_CHAIN, PAIR_CHAIN, ARITH, ENVELOPES]

TOPIC = {
    "num": "29",
    "name": "Longest Increasing Subsequence",
    "slug": "lis",
    "lead": "LIS problems pick a subsequence where every element <b>extends</b> the previous one: larger, one letter longer, starting after it ends, same step. The base DP is dp[i] = 1 + max dp[j] over earlier j that i can follow, in O(n²). When \"can follow\" is plain \"smaller\", the <b>tails</b> array (smallest end for each length, kept sorted) cuts it to O(n log n). Most variants change the sort order or the state, then reuse one of these two engines.",
    "cheat_title": "LIS at a glance",
    "cheat": {
        "headers": ["Problem shape", "Sort / state", "Engine"],
        "rows": [
            ["Longest strictly increasing", "as given", "tails + binary search"],
            ["How many longest", "len[i], cnt[i]", "O(n²) or Fenwick"],
            ["Chains by adding one letter", "sort by length; map", "dp keyed by word"],
            ["Chain of intervals", "sort by end", "greedy (or LIS DP)"],
            ["Fixed step", "dp[i][difference]", "O(n²) pairs"],
            ["Strict in two dimensions", "w ↑, ties h ↓", "tails on h"],
        ],
        "note": "Strictly increasing: replace the first tail <code>&gt;= x</code>. Non-decreasing: replace the first tail <code>&gt; x</code>. tails gives the length only; to rebuild the sequence, store a parent index per element.",
    },
}
