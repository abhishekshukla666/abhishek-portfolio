# Sliding Window · Variable Size, Shortest (3) and Counting Subarrays (3 new + Fixed Bounds reused).
# Tested via /home/claude/tests/sw_ports.py.

MIN_SUBARRAY = {
 "id": "min-size-subarray-sum", "lc": 209, "title": "Minimum Size Subarray Sum", "diff": "Medium",
 "tags": ["Shortest window", "Positive values"], "tech": "Grow until valid, shrink while valid",
 "problem": ["All values are <b>positive</b>. Return the length of the shortest subarray with sum ≥ <code>target</code>, or 0 if none exists.",
             "Like filling a bag to a target weight with items in a row: add items on the right until heavy enough, then take items off the left while it stays heavy enough."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁴; 1 ≤ target ≤ 10⁹.", "Follow-up: an O(n log n) solution too."],
 "example": "target = 7, [2, 3, 1, 2, 4, 3] → 2\n  ([4, 3])\ntarget = 4, [1, 4, 4]          → 1\ntarget = 11, [1, 1, 1, 1, 1]   → 0",
 "example_note": "Positive values make the sum grow with the window, which is what the window needs.",
 "approaches": [
  {"title": "Grow from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend until the sum reaches the target; that's the shortest window starting there.",
   "steps": ["Running sum per start.", "Stop at the first sum ≥ target; record the length."],
   "note": "Quadratic.",
   "code": """func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var best = Int.max
    for i in nums.indices {
        var sum = 0
        for j in i..<nums.count {
            sum += nums[j]
            if sum >= target { best = min(best, j - i + 1); break }
        }
    }
    return best == Int.max ? 0 : best
}"""},
  {"title": "Prefix sums + binary search", "time": "O(n log n)", "space": "O(n)",
   "intuition": "prefix sums are strictly increasing (values are positive). For each start i, binary search the first end with prefix[j] ≥ prefix[i] + target.",
   "steps": ["Build prefix sums.", "Lower bound of prefix[i] + target.", "Found → length j − i."],
   "note": "The follow-up answer.",
   "code": """func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    var best = Int.max
    for i in nums.indices {
        let want = prefix[i] + target
        var lo = i + 1, hi = prefix.count  // first prefix >= want
        while lo < hi {
            let mid = (lo + hi) / 2
            if prefix[mid] < want { lo = mid + 1 } else { hi = mid }
        }
        if lo < prefix.count { best = min(best, lo - i) }
    }
    return best == Int.max ? 0 : best
}"""},
  {"title": "Shrink while the sum is enough", "time": "O(n)", "space": "O(1)",
   "intuition": "grow r. Whenever the sum reaches the target, record the length and drop from the left, repeating while it still holds.",
   "steps": ["sum += a[r].", "While sum ≥ target: record r − l + 1; sum −= a[l]; l += 1.", "No record → 0."],
   "note": "The shortest-window template.",
   "code": """func minSubArrayLen(_ target: Int, _ nums: [Int]) -> Int {
    var l = 0, sum = 0, best = Int.max
    for r in nums.indices {
        sum += nums[r]
        while sum >= target {  // valid: record, then shrink
            best = min(best, r - l + 1)
            sum -= nums[l]
            l += 1
        }
    }
    return best == Int.max ? 0 : best
}""",
   "why": "<b>Why positive values matter:</b> with negatives, removing from the left could raise the sum, so \"shrink while valid\" stops being safe. Then you'd need prefix sums with a monotonic deque (#862)."},
 ],
 "dry": {"intro": "target = 7, nums = <code>[2, 3, 1, 2, 4, 3]</code> · approach 3",
  "headers": ["r", "sum", "Shrink steps (length recorded)", "best"],
  "rows": [["0–2","6","—","∞"],["3","8","[2, 3, 1, 2] = 4","4"],["4","10","[3, 1, 2, 4] = 4, [1, 2, 4] = 3","3"],["5","9","[2, 4, 3] = 3, [4, 3] = 2","2 ✓"]],
  "hit": 3, "note": "Each element is added once and removed at most once."},
 "side": [["Grow from each start", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix + binary search", "O(n log n)", "O(n)", "Follow-up"],
          ["Shrink while valid", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Shortest subarray with sum ≥ target\", <b>positive</b> values → grow until valid, shrink while valid.",
 "edges": "No answer → 0 · one element ≥ target → 1 · whole array needed · negatives break the window (#862).",
 "related": "#862 Shortest Subarray with Sum at Least K · #76 Minimum Window Substring · #1658 Minimum Operations to Reduce X to Zero",
 "recall": "sum += a[r]; while sum ≥ target: best = min(len), sum −= a[l], l++. Return best or 0. O(n).",
}

MIN_WINDOW = {
 "id": "minimum-window-substring", "lc": 76, "title": "Minimum Window Substring", "diff": "Hard",
 "tags": ["Shortest window", "Missing counter"], "tech": "need counts + missing",
 "problem": ["Return the shortest substring of <code>s</code> that contains every character of <code>t</code>, <b>including duplicates</b>, or \"\" if none. The answer is unique.",
             "Like gathering a shopping list from shelves in a row: walk right until everything is in the basket, then drop items from the left as long as the basket is still complete."],
 "bullets": ["1 ≤ |s|, |t| ≤ 10⁵; upper- and lowercase letters.", "Target: O(m + n)."],
 "example": "s = \"ADOBECODEBANC\", t = \"ABC\"\n→ \"BANC\"\ns = \"a\", t = \"aa\" → \"\"",
 "example_note": "t = \"aa\" needs two a's.",
 "approaches": [
  {"title": "Grow from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend until the window covers t, tracking how many required characters are still missing.",
   "steps": ["Fresh counts per start.", "Covered → record and stop."],
   "note": "Quadratic in |s|.",
   "code": """func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    var bestL = 0, bestLen = Int.max
    for i in a.indices {
        var have = [Int](repeating: 0, count: 128)
        var missing = t.utf8.count
        for j in i..<a.count {
            let c = Int(a[j])
            if have[c] < need[c] { missing -= 1 }
            have[c] += 1
            if missing == 0 {
                if j - i + 1 < bestLen { bestL = i; bestLen = j - i + 1 }
                break
            }
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}"""},
  {"title": "Sliding window with a missing counter", "time": "O(m + n)", "space": "O(1)",
   "intuition": "need[c] = how many more c's the window needs (negative = surplus). missing = total still needed. Grow r; when missing hits 0, record and shrink from the left until a needed character is lost.",
   "steps": ["need[c] &gt; 0 when it enters → missing −= 1; need[c] −= 1.", "While missing == 0: record; need[a[l]] += 1; if it becomes &gt; 0, missing += 1; l += 1.", "Return the best window."],
   "note": "128-slot arrays cover all ASCII.",
   "code": """func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    var missing = t.utf8.count, l = 0
    var bestL = 0, bestLen = Int.max
    for r in a.indices {
        let c = Int(a[r])
        if need[c] > 0 { missing -= 1 }  // a needed character
        need[c] -= 1
        while missing == 0 {
            if r - l + 1 < bestLen { bestL = l; bestLen = r - l + 1 }
            let d = Int(a[l])
            need[d] += 1
            if need[d] > 0 { missing += 1 }  // lost a needed one
            l += 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}"""},
  {"title": "Window over relevant positions only", "time": "O(m + n)", "space": "O(n)",
   "intuition": "characters not in t never change validity. List the positions of characters that are in t and run the same window over that list.",
   "steps": ["pos = indices i where s[i] is in t.", "Run approach 2 over pos.", "Window length uses the real indices."],
   "note": "Same complexity; faster when s is mostly irrelevant characters.",
   "code": """func minWindow(_ s: String, _ t: String) -> String {
    let a = Array(s.utf8)
    var need = [Int](repeating: 0, count: 128)
    for c in t.utf8 { need[Int(c)] += 1 }
    let pos = a.indices.filter { need[Int(a[$0])] > 0 }
    var missing = t.utf8.count, li = 0
    var bestL = 0, bestLen = Int.max
    for r in pos {
        let c = Int(a[r])
        if need[c] > 0 { missing -= 1 }
        need[c] -= 1
        while missing == 0 {
            let l = pos[li]
            if r - l + 1 < bestLen { bestL = l; bestLen = r - l + 1 }
            need[Int(a[l])] += 1
            if need[Int(a[l])] > 0 { missing += 1 }
            li += 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: a[bestL..<(bestL + bestLen)], as: UTF8.self)
}""",
   "why": "<b>Why <code>missing</code> instead of comparing counts?</b> It turns \"does the window cover t?\" into one integer check per step. need[c] goes negative for surplus or irrelevant characters, which is harmless."},
 ],
 "dry": {"intro": "s = <code>\"ADOBECODEBANC\"</code>, t = <code>\"ABC\"</code> · approach 2",
  "headers": ["r", "Window when missing = 0", "Recorded", "Shrinks to"],
  "rows": [["5 (C)","ADOBEC","ADOBEC (6)","DOBEC: A lost"],["10 (A)","DOBECODEBA","—","CODEBA: B kept… C lost at l = 6"],["12 (C)","ODEBANC","EBANC (5), BANC (4)","ANC: B lost ✓"]],
  "hit": 2, "mono": [1, 2, 3], "note": "Best window \"BANC\"."},
 "side": [["Grow from each start", "O(n²)", "O(1)", "Opening answer"],
          ["Window + missing", "O(m + n)", "O(1)", "Default answer"],
          ["Relevant positions", "O(m + n)", "O(n)", "Sparse matches"]],
 "trigger": "Shortest window <b>covering</b> a multiset → need counts plus a single <b>missing</b> counter; shrink while covered.",
 "edges": "t longer than s → \"\" · duplicates in t · case-sensitive · whole s is the answer.",
 "related": "#209 Minimum Size Subarray Sum · #727 Minimum Window Subsequence · #438 Find All Anagrams in a String",
 "recall": "need from t, missing = |t|. Grow: if need[c] > 0 missing−−; need[c]−−. While missing == 0: record, need[a[l]]++, if > 0 missing++, l++.",
}

MIN_WINDOW_SUBSEQ = {
 "id": "minimum-window-subsequence", "lc": 727, "title": "Minimum Window Subsequence", "diff": "Hard",
 "tags": ["Forward + backward", "DP"], "tech": "Match forward, tighten backward",
 "problem": ["Return the shortest substring W of <code>s1</code> such that <code>s2</code> is a <b>subsequence</b> of W (in order, gaps allowed). On ties, return the leftmost; if none, \"\".",
             "Like spotting a word written in order across a long banner: find where the last letter completes it, then walk back to the latest possible first letter."],
 "bullets": ["1 ≤ |s1| ≤ 2 × 10⁴; 1 ≤ |s2| ≤ 100; lowercase.", "LeetCode Premium."],
 "example": "s1 = \"abcdebdde\", s2 = \"bde\"\n→ \"bcde\"\n  (\"bdde\" is the same length but later)",
 "example_note": "Order matters, unlike Minimum Window Substring.",
 "approaches": [
  {"title": "Match forward from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each position holding s2[0], walk forward matching s2 greedily; the first full match gives the shortest window starting there.",
   "steps": ["Skip starts that aren't s2[0].", "Greedy match forward.", "Keep the shortest (strict &lt; keeps the leftmost)."],
   "note": "Quadratic in |s1|.",
   "code": """func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8)
    var bestL = 0, bestLen = Int.max
    for i in s.indices where s[i] == t[0] {
        var k = 0, j = i
        while j < s.count {
            if s[j] == t[k] {
                k += 1
                if k == t.count { break }
            }
            j += 1
        }
        if k == t.count && j - i + 1 < bestLen {
            bestL = i; bestLen = j - i + 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}"""},
  {"title": "DP: latest start for each prefix of s2", "time": "O(n · m)", "space": "O(m)",
   "intuition": "start[j] = the latest index where a window ending here can start and still contain s2[0..&lt;j] in order. When s[r] == s2[j − 1], start[j] inherits start[j − 1].",
   "steps": ["Before processing r, start[0] = r.", "For j from m down to 1: on a match, start[j] = start[j − 1].", "start[m] ≠ −1 → window start[m]…r."],
   "note": "One row of the 2D table, updated right to left.",
   "code": """func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8), m = t.count
    var start = [Int](repeating: -1, count: m + 1)
    var bestL = 0, bestLen = Int.max
    start[0] = 0
    for r in s.indices {
        for j in stride(from: m, through: 1, by: -1)
        where s[r] == t[j - 1] {
            start[j] = start[j - 1]
        }
        start[0] = r + 1
        if start[m] != -1 && r - start[m] + 1 < bestLen {
            bestL = start[m]; bestLen = r - start[m] + 1
        }
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}"""},
  {"title": "Forward to match, backward to tighten", "time": "O(n · m)", "space": "O(1)",
   "intuition": "scan forward until all of s2 is matched (that fixes the end). Then scan backward from the end matching s2 in reverse; this finds the latest start for that end. Resume just after that start.",
   "steps": ["Forward: advance k on matches until k == m.", "Backward from end: match s2 right to left → start.", "Record; continue from start + 1."],
   "note": "No extra memory; usually much faster than the worst case.",
   "code": """func minWindow(_ s1: String, _ s2: String) -> String {
    let s = Array(s1.utf8), t = Array(s2.utf8)
    var bestL = 0, bestLen = Int.max, i = 0
    while i < s.count {
        var k = 0
        while i < s.count {  // forward: complete the match
            if s[i] == t[k] {
                k += 1
                if k == t.count { break }
            }
            i += 1
        }
        if i == s.count { break }
        let end = i
        k = t.count - 1
        while k >= 0 {  // backward: latest possible start
            if s[i] == t[k] { k -= 1 }
            i -= 1
        }
        i += 1
        if end - i + 1 < bestLen { bestL = i; bestLen = end - i + 1 }
        i += 1  // look for windows starting after this one
    }
    guard bestLen != Int.max else { return "" }
    return String(decoding: s[bestL..<(bestL + bestLen)], as: UTF8.self)
}""",
   "why": "<b>Why scan backwards?</b> The forward pass finds the earliest end but not the best start: greedy forward matching can start too early. Matching s2 backwards from the end picks the latest start for that end, which is the shortest window ending there."},
 ],
 "dry": {"intro": "s1 = <code>\"abcdebdde\"</code>, s2 = <code>\"bde\"</code> · approach 3",
  "headers": ["Round", "Forward ends at", "Backward start", "Window", "best"],
  "rows": [["1","4 (e)","1 (b)","bcde (4)","bcde"],["2","8 (e)","5 (b)","bdde (4)","bcde (tie keeps leftmost)"],["3","no full match","—","—","\"bcde\" ✓"]],
  "hit": 2, "mono": [3], "note": "Strict &lt; on the length keeps the earlier of two equal windows."},
 "side": [["Forward from each start", "O(n²)", "O(1)", "Opening answer"],
          ["DP (latest start)", "O(n · m)", "O(m)", "Systematic"],
          ["Forward + backward", "O(n · m)", "O(1)", "Default answer"]],
 "trigger": "Shortest window containing a pattern <b>as a subsequence</b> → match forward to an end, then backward to the latest start.",
 "edges": "No match → \"\" · ties → leftmost · s2 of length 1 → that character · repeated letters in s2.",
 "related": "#76 Minimum Window Substring · #392 Is Subsequence · #792 Number of Matching Subsequences",
 "recall": "Forward until s2 is fully matched (end). Backward from end matching s2 in reverse (start). Record; resume at start + 1.",
}

PRODUCT_LESS = {
 "id": "subarray-product-less-than-k", "lc": 713, "title": "Subarray Product Less Than K", "diff": "Medium",
 "tags": ["Counting window", "r − l + 1"], "tech": "Each r adds r − l + 1",
 "problem": ["Count the contiguous subarrays whose <b>product</b> is strictly less than <code>k</code>. All values are positive.",
             "Like counting affordable baskets on a conveyor: for each new item, every basket ending at it that stays under budget counts. If [l…r] is under budget, so is every shorter basket ending at r."],
 "bullets": ["1 ≤ n ≤ 3 × 10⁴; 1 ≤ nums[i] ≤ 1000; 0 ≤ k ≤ 10⁶."],
 "example": "nums = [10, 5, 2, 6], k = 100 → 8\nnums = [1, 2, 3],     k = 0   → 0",
 "example_note": "[10, 5, 2] has product 100, which isn't less than 100.",
 "approaches": [
  {"tier": "Brute force", "title": "Extend from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, multiply forward and count while the product stays below k; stop at the first failure (values ≥ 1 never bring it back down).",
   "steps": ["product *= a[j].", "≥ k → stop; else count += 1."],
   "note": "The early stop also keeps the product small: no overflow.",
   "code": """func numSubarrayProductLessThanK(_ nums: [Int],
                                 _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var product = 1
        for j in i..<nums.count {
            product *= nums[j]
            if product >= k { break }
            count += 1
        }
    }
    return count
}"""},
  {"tier": "Optimal", "title": "Window, count by right end", "time": "O(n)", "space": "O(1)",
   "intuition": "keep the longest window ending at r with product &lt; k. Every subarray ending at r inside it also qualifies: that's r − l + 1 subarrays.",
   "steps": ["k ≤ 1 → 0 (no product of positive Ints is &lt; 1).", "product *= a[r]; while ≥ k: product /= a[l], l += 1.", "count += r − l + 1."],
   "note": "Division is exact because a[l] is a factor of the product.",
   "code": """func numSubarrayProductLessThanK(_ nums: [Int],
                                 _ k: Int) -> Int {
    guard k > 1 else { return 0 }
    var product = 1, l = 0, count = 0
    for r in nums.indices {
        product *= nums[r]
        while product >= k {
            product /= nums[l]
            l += 1
        }
        count += r - l + 1  // subarrays ending at r
    }
    return count
}""",
   "why": "<b>Why guard k ≤ 1?</b> With k = 1 a single element already fails, and the while loop would divide down past an empty window (l &gt; r). The guard avoids that."},
 ],
 "dry": {"intro": "nums = <code>[10, 5, 2, 6]</code>, k = 100 · approach 2",
  "headers": ["r", "x", "Product after shrink", "l", "Added", "count"],
  "rows": [["0","10","10","0","1","1"],["1","5","50","0","2","3"],["2","2","100 → 10","1","2","5"],["3","6","60","1","3","8 ✓"]],
  "hit": 3, "note": "At r = 3: [6], [2, 6], [5, 2, 6]."},
 "side": [["Extend from each start", "O(n²)", "O(1)", "Opening answer"],
          ["Count by right end", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Count subarrays with a monotone property\" → longest valid window ending at r contributes <b>r − l + 1</b>.",
 "edges": "k ≤ 1 → 0 · single elements ≥ k · all ones (every subarray counts).",
 "related": "#209 Minimum Size Subarray Sum · #2302 Count Subarrays With Score Less Than K · #1248 Count Number of Nice Subarrays",
 "recall": "k ≤ 1 → 0. product *= a[r]; while ≥ k: product /= a[l], l++. count += r − l + 1. O(n).",
}

NICE_SUBARRAYS = {
 "id": "count-nice-subarrays", "lc": 1248, "title": "Count Number of Nice Subarrays", "diff": "Medium",
 "tags": ["Exactly k", "atMost(k) − atMost(k − 1)"], "tech": "Exactly = atMost − atMost",
 "problem": ["A subarray is <b>nice</b> if it contains exactly <b>k odd numbers</b>. Count the nice subarrays.",
             "\"Exactly k\" is awkward for a window (adding an even number keeps it valid, removing one too). \"At most k\" is easy, and exactly k = at most k − at most k − 1."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; 1 ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ n."],
 "example": "[1, 1, 2, 1, 1], k = 3 → 2\n[2, 4, 6], k = 1 → 0\n[2,2,2,1,2,2,1,2,2,2], k = 2 → 16",
 "example_note": "[1, 1, 2, 1] and [1, 2, 1, 1].",
 "approaches": [
  {"title": "Count odds from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend and count odd numbers; count the windows with exactly k.",
   "steps": ["odd += a[j] &amp; 1.", "odd == k → count += 1; odd &gt; k → stop."],
   "note": "Quadratic.",
   "code": """func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var odd = 0
        for j in i..<nums.count {
            odd += nums[j] & 1
            if odd > k { break }
            if odd == k { count += 1 }
        }
    }
    return count
}"""},
  {"title": "Prefix odd counts + a frequency table", "time": "O(n)", "space": "O(n)",
   "intuition": "let odd = odd numbers seen so far. A subarray ending here has k odds when an earlier prefix had odd − k. Count those earlier prefixes.",
   "steps": ["seen[0] = 1.", "odd += x &amp; 1; count += seen[odd − k].", "seen[odd] += 1."],
   "note": "The same prefix + hash idea as Subarray Sum Equals K.",
   "code": """func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    var seen = [Int](repeating: 0, count: nums.count + 1)
    seen[0] = 1  // the empty prefix
    var odd = 0, count = 0
    for x in nums {
        odd += x & 1
        if odd >= k { count += seen[odd - k] }
        seen[odd] += 1
    }
    return count
}"""},
  {"title": "atMost(k) − atMost(k − 1)", "time": "O(n)", "space": "O(1)",
   "intuition": "count subarrays with <b>at most</b> k odds using a window (each r adds r − l + 1). Subtracting at most k − 1 leaves exactly k.",
   "steps": ["atMost(k): window with an odd budget.", "Shrink while over budget.", "Return atMost(k) − atMost(k − 1)."],
   "note": "Reusable for any \"exactly k\" with a monotone measure.",
   "code": """func numberOfSubarrays(_ nums: [Int], _ k: Int) -> Int {
    func atMost(_ k: Int) -> Int {
        var budget = k, l = 0, count = 0
        for r in nums.indices {
            budget -= nums[r] & 1
            while budget < 0 {
                budget += nums[l] & 1
                l += 1
            }
            count += r - l + 1
        }
        return count
    }
    return atMost(k) - atMost(k - 1)
}""",
   "why": "<b>Swift detail:</b> <code>x &amp; 1</code> is 1 for odd numbers and avoids a branch. All values are positive here, so <code>x % 2</code> would work too."},
 ],
 "dry": {"intro": "nums = <code>[1, 1, 2, 1, 1]</code>, k = 3 · approach 2",
  "headers": ["x", "odd", "seen[odd − 3]", "count"],
  "rows": [["1","1","—","0"],["1","2","—","0"],["2","2","—","0"],["1","3","seen[0] = 1","1"],["1","4","seen[1] = 1","2 ✓"]],
  "hit": 4, "note": "seen counts prefixes by their odd count: {0: 1, 1: 1, 2: 2, 3: 1, 4: 1}."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix + table", "O(n)", "O(n)", "Subarray-sum pattern"],
          ["atMost difference", "O(n)", "O(1)", "Window pattern"]],
 "trigger": "Count subarrays with <b>exactly k</b> of something → atMost(k) − atMost(k − 1), or prefix counts + table.",
 "edges": "No odd numbers → 0 · k larger than the number of odds → 0 · runs of even numbers multiply the count.",
 "related": "#560 Subarray Sum Equals K · #930 Binary Subarrays With Sum · #992 Subarrays with K Different Integers",
 "recall": "count = atMost(k) − atMost(k − 1), atMost via a window adding r − l + 1. Or prefix odd counts: count += seen[odd − k].",
}

K_DIFFERENT = {
 "id": "subarrays-k-different", "lc": 992, "title": "Subarrays with K Different Integers", "diff": "Hard",
 "tags": ["Exactly k", "Optional left part"], "tech": "atMost(k) − atMost(k − 1)",
 "problem": ["Count the subarrays with <b>exactly k distinct</b> integers.",
             "\"At most k distinct\" is a normal window; exactly k is the difference of two of them. A one-pass version also counts how many left elements are optional."],
 "bullets": ["1 ≤ n ≤ 2 × 10⁴; 1 ≤ nums[i], k ≤ n."],
 "example": "nums = [1, 2, 1, 2, 3], k = 2 → 7\nnums = [1, 2, 1, 3, 4], k = 3 → 3",
 "example_note": "[1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2].",
 "approaches": [
  {"title": "Grow from every start with a Set", "time": "O(n²)", "space": "O(n)",
   "intuition": "from each start, extend and count windows with exactly k distinct values; stop past k.",
   "steps": ["Set per start.", "== k → count; &gt; k → stop."],
   "note": "Quadratic.",
   "code": """func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var seen = Set<Int>()
        for j in i..<nums.count {
            seen.insert(nums[j])
            if seen.count > k { break }
            if seen.count == k { count += 1 }
        }
    }
    return count
}"""},
  {"title": "atMost(k) − atMost(k − 1)", "time": "O(n)", "space": "O(n)",
   "intuition": "a window counts subarrays with at most k distinct values (r − l + 1 per r). Subtract the at-most-(k − 1) count.",
   "steps": ["Counts array indexed by value (values ≤ n).", "Shrink while distinct &gt; k.", "Two passes, subtract."],
   "note": "The standard answer.",
   "code": """func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    func atMost(_ k: Int) -> Int {
        var count = [Int](repeating: 0, count: nums.count + 1)
        var l = 0, distinct = 0, total = 0
        for r in nums.indices {
            if count[nums[r]] == 0 { distinct += 1 }
            count[nums[r]] += 1
            while distinct > k {
                count[nums[l]] -= 1
                if count[nums[l]] == 0 { distinct -= 1 }
                l += 1
            }
            total += r - l + 1
        }
        return total
    }
    return atMost(k) - atMost(k - 1)
}"""},
  {"title": "One pass with an optional-prefix counter", "time": "O(n)", "space": "O(n)",
   "intuition": "keep l at the latest start where the window still has k distinct values. Elements before l that have a later copy are optional: any of them can start a valid subarray. <code>prefix</code> counts them.",
   "steps": ["Too many distinct → drop a[l] (its only copy); prefix = 0.", "While a[l] has a later copy: drop it, prefix += 1.", "distinct == k → result += prefix + 1."],
   "note": "Half the work of two passes.",
   "code": """func subarraysWithKDistinct(_ nums: [Int], _ k: Int) -> Int {
    var count = [Int](repeating: 0, count: nums.count + 1)
    var l = 0, prefix = 0, distinct = 0, result = 0
    for x in nums {
        if count[x] == 0 { distinct += 1 }
        count[x] += 1
        if distinct > k {  // a[l] is its value's only copy
            count[nums[l]] -= 1
            distinct -= 1; l += 1; prefix = 0
        }
        while count[nums[l]] > 1 {  // a later copy exists
            count[nums[l]] -= 1
            l += 1; prefix += 1
        }
        if distinct == k { result += prefix + 1 }
    }
    return result
}""",
   "why": "<b>Why is a[l] the only copy when distinct &gt; k?</b> The while loop always moves l past elements that have later copies, so after it, a[l]'s value appears exactly once in the window."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 1, 2, 3]</code>, k = 2 · approach 3",
  "headers": ["r", "x", "l", "prefix", "distinct", "Added", "result"],
  "rows": [["0","1","0","0","1","0","0"],["1","2","0","0","2","1","1"],["2","1","1","1","2","2","3"],["3","2","2","2","2","3","6"],["4","3","3","0","2","1","7 ✓"]],
  "hit": 4, "note": "At r = 3 the window [1, 2] can start at index 0, 1 or 2: prefix 2, plus 1."},
 "side": [["Every start", "O(n²)", "O(n)", "Opening answer"],
          ["atMost difference", "O(n)", "O(n)", "Default answer"],
          ["One pass + prefix", "O(n)", "O(n)", "Single pass"]],
 "trigger": "Count subarrays with <b>exactly k distinct</b> → atMost(k) − atMost(k − 1).",
 "edges": "k larger than the distinct count → 0 · all equal and k = 1 → n(n + 1)/2 · values index the counts array (≤ n).",
 "related": "#1248 Count Number of Nice Subarrays · #340 Longest Substring with At Most K Distinct Characters · #2444 Count Subarrays With Fixed Bounds",
 "recall": "exactly(k) = atMost(k) − atMost(k − 1); atMost: shrink while distinct > k, add r − l + 1.",
}

SHORTEST = [MIN_SUBARRAY, MIN_WINDOW, MIN_WINDOW_SUBSEQ]
COUNTING = [PRODUCT_LESS, NICE_SUBARRAYS, K_DIFFERENT]
