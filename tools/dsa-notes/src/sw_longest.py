# Sliding Window · Variable Size, Longest (8 problems). Tested via /home/claude/tests/sw_ports.py.

LSWRC = {
 "id": "longest-substring-no-repeat", "lc": 3, "title": "Longest Substring Without Repeating Characters", "diff": "Medium",
 "tags": ["Variable window", "Last index"], "tech": "Jump left past the repeat",
 "problem": ["Return the length of the longest substring of <code>s</code> with <b>no repeated characters</b>.",
             "Like a queue where no two people may share a name: when a duplicate joins, everyone up to and including the earlier one with that name leaves."],
 "bullets": ["0 ≤ n ≤ 5 × 10⁴; letters, digits, symbols and spaces (ASCII)."],
 "example": "\"abcabcbb\" → 3   (\"abc\")\n\"bbbbb\"    → 1\n\"pwwkew\"   → 3   (\"wke\")",
 "example_note": "Substring, not subsequence: \"pwke\" doesn't count.",
 "approaches": [
  {"title": "Grow from every start with a Set", "time": "O(n · a)", "space": "O(a)",
   "intuition": "from each start, extend until a character repeats. a is the alphabet size (at most 128), which caps each run.",
   "steps": ["New Set for each start.", "Extend while insert succeeds.", "Record the length."],
   "note": "Rescans overlapping windows.",
   "code": """func lengthOfLongestSubstring(_ s: String) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            if !seen.insert(a[j]).inserted { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"title": "Shrink with a Set", "time": "O(n)", "space": "O(a)",
   "intuition": "keep the window's characters in a Set. When a[r] is already inside, remove from the left until it isn't.",
   "steps": ["While a[r] in the Set: remove a[l], l += 1.", "Insert a[r]; record r − l + 1."],
   "note": "Each character enters and leaves once: at most 2n steps.",
   "code": """func lengthOfLongestSubstring(_ s: String) -> Int {
    let a = Array(s.utf8)
    var seen = Set<UInt8>(), l = 0, best = 0
    for r in a.indices {
        while seen.contains(a[r]) {
            seen.remove(a[l])
            l += 1
        }
        seen.insert(a[r])
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Jump with last-seen indices", "time": "O(n)", "space": "O(1)",
   "intuition": "remember where each character was last seen. On a repeat inside the window, move l straight to one past that position instead of stepping.",
   "steps": ["last[c] ≥ l → l = last[c] + 1.", "last[c] = r; record r − l + 1."],
   "note": "Exactly one step per character; 128 Ints of memory.",
   "code": """func lengthOfLongestSubstring(_ s: String) -> Int {
    var last = [Int](repeating: -1, count: 128)  // ASCII
    var l = 0, best = 0
    for (r, c) in s.utf8.enumerated() {
        if last[Int(c)] >= l { l = last[Int(c)] + 1 }  // jump
        last[Int(c)] = r
        best = max(best, r - l + 1)
    }
    return best
}""",
   "why": "<b>Why check last[c] ≥ l?</b> An old position to the left of the window doesn't matter; jumping back to it would move l backwards and grow an invalid window."},
 ],
 "dry": {"intro": "s = <code>\"abcabcbb\"</code> · approach 3",
  "headers": ["r", "c", "l after", "Window", "best"],
  "rows": [["0–2","a, b, c","0","abc","3"],["3","a","1 (jump)","bca","3"],["4","b","2","cab","3"],["5","c","3","abc","3"],["6","b","5","cb","3"],["7","b","7","b","3 ✓"]],
  "hit": 5, "mono": [3], "note": "l only moves forward, and in jumps."},
 "side": [["Grow from each start", "O(n · a)", "O(a)", "Opening answer"],
          ["Shrink with Set", "O(n)", "O(a)", "Generic template"],
          ["Last-index jump", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Longest window with <b>no repeats</b>\" → variable window; on a repeat, jump l past its last position.",
 "edges": "Empty string → 0 · spaces and symbols are characters · all equal → 1 · ignore stale last[c] &lt; l.",
 "related": "#159 Longest Substring with At Most Two Distinct Characters · #340 … At Most K Distinct · #992 Subarrays with K Different Integers",
 "recall": "last[c] ≥ l → l = last[c] + 1; last[c] = r; best = max(best, r − l + 1). O(n).",
}

CHAR_REPLACE = {
 "id": "longest-repeating-replacement", "lc": 424, "title": "Longest Repeating Character Replacement", "diff": "Medium",
 "tags": ["Variable window", "Max frequency"], "tech": "len − maxFreq ≤ k",
 "problem": ["You may change at most <b>k</b> characters of <code>s</code> to any uppercase letter. Return the length of the longest substring of one repeated letter you can get.",
             "Like repainting fence planks: keep the most common colour and repaint the rest. A stretch works if the planks to repaint are at most k."],
 "bullets": ["1 ≤ n ≤ 10⁵; uppercase letters; 0 ≤ k ≤ n."],
 "example": "\"ABAB\",    k = 2 → 4\n\"AABABBA\", k = 1 → 4   (\"AABA\" → \"AAAA\")",
 "example_note": "A window is fixable when length − (count of its most common letter) ≤ k.",
 "approaches": [
  {"title": "Every start, grow with counts", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend and keep counts plus the max count; the window is fixable while length − maxCount ≤ k.",
   "steps": ["Reset counts per start.", "Extend; update maxCount.", "Fixable → record the length."],
   "note": "Quadratic.",
   "code": """func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var count = [Int](repeating: 0, count: 26), maxF = 0
        for j in i..<a.count {
            let c = Int(a[j]) - 65
            count[c] += 1
            maxF = max(maxF, count[c])
            if (j - i + 1) - maxF <= k { best = max(best, j - i + 1) }
        }
    }
    return best
}"""},
  {"title": "Shrink while not fixable", "time": "O(26 · n)", "space": "O(1)",
   "intuition": "grow r; while the window needs more than k changes, drop a[l]. Recompute the max count from the 26 counters.",
   "steps": ["count[a[r]] += 1.", "While len − count.max() &gt; k: drop a[l].", "Record r − l + 1."],
   "note": "The textbook variable window.",
   "code": """func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    var l = 0, best = 0
    for r in a.indices {
        count[Int(a[r]) - 65] += 1
        while (r - l + 1) - count.max()! > k {
            count[Int(a[l]) - 65] -= 1
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Never-shrinking window", "time": "O(n)", "space": "O(1)",
   "intuition": "the answer only improves when the max count grows. So keep the window's size as the best so far: when it isn't fixable, slide it one step (l += 1) instead of shrinking. The final size is the answer.",
   "steps": ["maxF = max(maxF, count[a[r]]).", "len − maxF &gt; k → drop a[l], l += 1 (size stays).", "Return n − l."],
   "note": "maxF may be stale (too high) after sliding; that's fine.",
   "code": """func characterReplacement(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    var l = 0, maxF = 0
    for r in a.indices {
        let c = Int(a[r]) - 65
        count[c] += 1
        maxF = max(maxF, count[c])
        if (r - l + 1) - maxF > k {  // slide, don't shrink
            count[Int(a[l]) - 65] -= 1
            l += 1
        }
    }
    return a.count - l  // the window's final size
}""",
   "why": "<b>Why a stale maxF is safe:</b> a bigger window needs a bigger maxF. While maxF is unchanged, the window just slides at its best size; it grows only when some letter's count beats the old maxF."},
 ],
 "dry": {"intro": "s = <code>\"AABABBA\"</code>, k = 1 · approach 3",
  "headers": ["r", "c", "maxF", "Action", "l", "Size"],
  "rows": [["0–3","A A B A","3","grow","0","4"],["4","B","3","5 − 3 &gt; 1 → slide","1","4"],["5","B","3","slide","2","4"],["6","A","3","slide","3","4 → 7 − 3 = 4 ✓"]],
  "hit": 3, "note": "Once the size reaches 4 it never shrinks; it would grow only if a letter reached count 4."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Shrink, max of 26", "O(26 · n)", "O(1)", "Textbook window"],
          ["Never shrink", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Longest window after at most k changes\" → valid when <b>length − maxFreq ≤ k</b>; the window can slide instead of shrink.",
 "edges": "k = 0 → longest run · k ≥ n → n · one letter only · ties for most frequent.",
 "related": "#1004 Max Consecutive Ones III · #2024 Maximize the Confusion of an Exam · #340 Longest Substring with At Most K Distinct Characters",
 "recall": "count[a[r]]++, maxF = max; if len − maxF > k: drop a[l], l++. Answer n − l. O(n).",
}

ONES_III = {
 "id": "max-consecutive-ones-iii", "lc": 1004, "title": "Max Consecutive Ones III", "diff": "Medium",
 "tags": ["Variable window", "Zero budget"], "tech": "At most k zeros inside",
 "problem": ["Binary array; you may flip at most <b>k</b> zeros to ones. Return the longest run of ones you can make.",
             "Like bridging gaps in a path with k planks: the longest walk is the longest stretch containing at most k gaps."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ k ≤ n."],
 "example": "[1,1,1,0,0,0,1,1,1,1,0], k = 2 → 6\n[0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1],\nk = 3 → 10",
 "example_note": "Rephrased: longest subarray with at most k zeros.",
 "approaches": [
  {"title": "Grow from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend while the zeros used stay within k.",
   "steps": ["Count zeros while extending.", "More than k → stop; record lengths."],
   "note": "Quadratic.",
   "code": """func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var best = 0
    for i in nums.indices {
        var zeros = 0
        for j in i..<nums.count {
            if nums[j] == 0 { zeros += 1 }
            if zeros > k { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"title": "Shrink while too many zeros", "time": "O(n)", "space": "O(1)",
   "intuition": "count zeros in the window; while there are more than k, move l, uncounting zeros that leave.",
   "steps": ["zeros += (a[r] == 0).", "While zeros &gt; k: drop a[l].", "Record r − l + 1."],
   "note": "Classic template.",
   "code": """func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var l = 0, zeros = 0, best = 0
    for r in nums.indices {
        if nums[r] == 0 { zeros += 1 }
        while zeros > k {
            if nums[l] == 0 { zeros -= 1 }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Never-shrinking window with a budget", "time": "O(n)", "space": "O(1)",
   "intuition": "spend k on each zero. When the budget goes negative, slide the window one step (refund if a zero leaves) instead of shrinking. Its size never drops, so the final size is the answer.",
   "steps": ["Zero enters → budget −= 1.", "Budget &lt; 0 → a[l] leaves (refund if 0), l += 1.", "Return n − l."],
   "note": "Same idea as Character Replacement.",
   "code": """func longestOnes(_ nums: [Int], _ k: Int) -> Int {
    var budget = k, l = 0
    for x in nums {
        if x == 0 { budget -= 1 }
        if budget < 0 {  // slide, keeping the size
            if nums[l] == 0 { budget += 1 }
            l += 1
        }
    }
    return nums.count - l
}""",
   "why": "<b>Why n − l?</b> The window starts empty and grows by one on every step where the budget holds; otherwise it slides at the same size. Its final size equals the largest valid size seen."},
 ],
 "dry": {"intro": "<code>[1,1,1,0,0,0,1,1,1,1,0]</code>, k = 2 · approach 3",
  "headers": ["r", "x", "Budget", "Action", "l", "Size"],
  "rows": [["0–4","1 1 1 0 0","0","grow","0","5"],["5","0","−1","slide","1","5"],["6–7","1, 1","−1","slide (1s leave)","3","5"],["8","1","0","slide (a 0 leaves)","4","5"],["9","1","0","grow","4","6"],["10","0","0 after refund","slide","5","6 ✓"]],
  "hit": 5, "note": "The best window [0, 0, 1, 1, 1, 1] is indices 4–9."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Shrink while > k", "O(n)", "O(1)", "Classic template"],
          ["Never shrink", "O(n)", "O(1)", "Shortest code"]],
 "trigger": "\"Longest run with at most k exceptions\" → window with an <b>exception budget</b>.",
 "edges": "k = 0 → longest run of ones · k ≥ number of zeros → n · all zeros → k.",
 "related": "#485 Max Consecutive Ones · #487 Max Consecutive Ones II · #424 Longest Repeating Character Replacement",
 "recall": "Zero → budget−−; if budget < 0: refund if a[l] == 0, l++. Answer n − l. O(n), O(1).",
}

FRUITS = {
 "id": "fruit-into-baskets", "lc": 904, "title": "Fruit Into Baskets", "diff": "Medium",
 "tags": ["Variable window", "At most 2 kinds"], "tech": "Longest window with ≤ 2 types",
 "problem": ["Walk along a row of trees, picking one fruit per tree. You have <b>two baskets</b>, each holding one fruit type. Start anywhere, stop at the first tree whose type fits neither basket. Return the most fruit you can pick.",
             "Rephrased: the longest subarray with <b>at most two distinct values</b>."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ fruits[i] &lt; n."],
 "example": "[1, 2, 1]       → 3\n[0, 1, 2, 2]    → 3   ([1, 2, 2])\n[1, 2, 3, 2, 2] → 4   ([2, 3, 2, 2])",
 "example_note": "The story hides a standard window question.",
 "approaches": [
  {"title": "Grow from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend until a third type appears.",
   "steps": ["Set of types per start.", "More than 2 → stop."],
   "note": "Quadratic.",
   "code": """func totalFruit(_ fruits: [Int]) -> Int {
    var best = 0
    for i in fruits.indices {
        var types = Set<Int>()
        for j in i..<fruits.count {
            types.insert(fruits[j])
            if types.count > 2 { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"title": "Counts map, shrink above 2 types", "time": "O(n)", "space": "O(1)",
   "intuition": "count types in the window; while there are 3 keys, drop from the left and delete keys at zero.",
   "steps": ["counts[x] += 1.", "While counts.count &gt; 2: drop fruits[l].", "Record the length."],
   "note": "Works for any \"at most k types\" by changing 2.",
   "code": """func totalFruit(_ fruits: [Int]) -> Int {
    var counts: [Int: Int] = [:]
    var l = 0, best = 0
    for (r, x) in fruits.enumerated() {
        counts[x, default: 0] += 1
        while counts.count > 2 {
            let y = fruits[l]
            counts[y]! -= 1
            if counts[y] == 0 { counts[y] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Last two types + trailing run", "time": "O(n)", "space": "O(1)",
   "intuition": "the window only needs the two types in it and the length of the trailing run of the latest type. A third type starts a new window: that run plus the new fruit.",
   "steps": ["x is one of the two types → cur += 1; else cur = run + 1.", "x is the latest type → run += 1; else run = 1, types shift.", "Track the max."],
   "note": "No map at all.",
   "code": """func totalFruit(_ fruits: [Int]) -> Int {
    var a = -1, b = -1  // the two types; b is the latest
    var run = 0         // trailing run of type b
    var cur = 0, best = 0
    for x in fruits {
        cur = (x == a || x == b) ? cur + 1 : run + 1
        if x == b {
            run += 1
        } else {
            run = 1
            a = b; b = x
        }
        best = max(best, cur)
    }
    return best
}""",
   "why": "<b>Why run + 1?</b> When a third type arrives, the new window can only keep the unbroken trailing block of the latest type, plus the new fruit."},
 ],
 "dry": {"intro": "fruits = <code>[1, 2, 3, 2, 2]</code> · approach 3",
  "headers": ["x", "Types (a, b)", "run", "cur", "best"],
  "rows": [["1","(−, 1)","1","1","1"],["2","(1, 2)","1","2","2"],["3","(2, 3)","1","run 1 + 1 = 2","2"],["2","(3, 2)","1","3","3"],["2","(3, 2)","2","4","4 ✓"]],
  "hit": 4, "note": "At 3, only the trailing [2] survives: the new window is [2, 3]."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Counts map", "O(n)", "O(1)", "Generalises to k types"],
          ["Last two types", "O(n)", "O(1)", "Exactly two"]],
 "trigger": "A story about baskets, colours, kinds → often \"longest window with <b>at most k distinct</b> values\".",
 "edges": "One type → n · all different → 2 · the third type resets to the trailing run.",
 "related": "#159 Longest Substring with At Most Two Distinct Characters · #340 … At Most K Distinct Characters · #992 Subarrays with K Different Integers",
 "recall": "Counts map, shrink while > 2 keys; or track two types and the trailing run (cur = run + 1 on a new type).",
}

TWO_DISTINCT = {
 "id": "at-most-two-distinct", "lc": 159, "title": "Longest Substring with At Most Two Distinct Characters", "diff": "Medium",
 "tags": ["Variable window", "Last index"], "tech": "Evict the stalest character",
 "problem": ["Return the length of the longest substring with <b>at most two distinct characters</b>.",
             "Fruit Into Baskets with letters. This version keeps each character's last position, so the character to drop is the one seen least recently."],
 "bullets": ["1 ≤ n ≤ 10⁵; English letters.", "LeetCode Premium."],
 "example": "\"eceba\"    → 3   (\"ece\")\n\"ccaabbb\"  → 5   (\"aabbb\")",
 "example_note": "Same rule as #904, over characters.",
 "approaches": [
  {"title": "Grow from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "extend from each start until a third character appears.",
   "steps": ["Set per start; stop at 3 distinct."],
   "note": "Quadratic.",
   "code": """func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            seen.insert(a[j])
            if seen.count > 2 { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"title": "Counts map, shrink above 2", "time": "O(n)", "space": "O(1)",
   "intuition": "count characters in the window; while 3 are present, drop from the left.",
   "steps": ["counts[c] += 1.", "While 3 keys: drop a[l].", "Record the length."],
   "note": "Same code as Fruit Into Baskets.",
   "code": """func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    let a = Array(s.utf8)
    var counts: [UInt8: Int] = [:]
    var l = 0, best = 0
    for r in a.indices {
        counts[a[r], default: 0] += 1
        while counts.count > 2 {
            counts[a[l]]! -= 1
            if counts[a[l]] == 0 { counts[a[l]] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Last positions, evict the stalest", "time": "O(n)", "space": "O(1)",
   "intuition": "store each character's last index. With a third character, the one whose last index is smallest must go, and l jumps to just after it.",
   "steps": ["last[c] = r.", "Three keys → remove the key with the smallest index; l = that + 1.", "Record the length."],
   "note": "l moves in one jump instead of a loop.",
   "code": """func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    var last: [Character: Int] = [:]
    var l = 0, best = 0
    for (r, c) in s.enumerated() {
        last[c] = r
        if last.count > 2 {
            let (stale, at) = last.min { $0.value < $1.value }!
            last[stale] = nil
            l = at + 1  // jump past its last occurrence
        }
        best = max(best, r - l + 1)
    }
    return best
}""",
   "why": "<b>Generalising:</b> for at most k characters the min search costs O(k) per eviction; an ordered map (Java's LinkedHashMap) keeps it O(1)."},
 ],
 "dry": {"intro": "s = <code>\"eceba\"</code> · approach 3",
  "headers": ["r", "c", "last", "Evict", "Window", "best"],
  "rows": [["0–2","e c e","e: 2, c: 1","—","ece","3"],["3","b","e: 2, b: 3","c (at 1) → l = 2","eb","3"],["4","a","b: 3, a: 4","e (at 2) → l = 3","ba","3 ✓"]],
  "hit": 2, "mono": [2, 4], "note": "c is evicted, not e: e was seen more recently."},
 "side": [["Every start", "O(n²)", "O(1)", "Opening answer"],
          ["Counts map", "O(n)", "O(1)", "Generic template"],
          ["Evict stalest", "O(n)", "O(1)", "Jumping left edge"]],
 "trigger": "\"Longest window with at most <b>2</b> (or k) distinct\" → counts map, or last positions and evict the stalest.",
 "edges": "n ≤ 2 → n · one letter · the evicted letter isn't always the leftmost one in the window.",
 "related": "#904 Fruit Into Baskets · #340 … At Most K Distinct Characters · #3 Longest Substring Without Repeating Characters",
 "recall": "last[c] = r; if 3 keys, remove the one with the smallest index and set l = that + 1. O(n).",
}

K_DISTINCT = {
 "id": "at-most-k-distinct", "lc": 340, "title": "Longest Substring with At Most K Distinct Characters", "diff": "Medium",
 "tags": ["Variable window", "Counts map"], "tech": "Shrink while > k keys",
 "problem": ["Return the length of the longest substring with <b>at most k distinct characters</b>.",
             "The general form of #159 and #904: the window keeps a count of each character and gives back from the left whenever a (k + 1)-th kind shows up."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; 0 ≤ k ≤ 50.", "LeetCode Premium."],
 "example": "\"eceba\", k = 2 → 3   (\"ece\")\n\"aa\",    k = 1 → 2\n\"abc\",   k = 0 → 0",
 "example_note": "k = 0 allows nothing.",
 "approaches": [
  {"tier": "Brute force", "title": "Grow from every start", "time": "O(n²)", "space": "O(k)",
   "intuition": "from each start, extend while at most k distinct characters are present.",
   "steps": ["Set per start; stop at k + 1 distinct."],
   "note": "Quadratic.",
   "code": """func lengthOfLongestSubstringKDistinct(_ s: String,
                                        _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            seen.insert(a[j])
            if seen.count > k { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"tier": "Optimal", "title": "Counts map, shrink while over k", "time": "O(n)", "space": "O(k)",
   "intuition": "the window holds counts per character; the number of keys is the number of distinct characters. Over k → drop from the left until a key disappears.",
   "steps": ["counts[c] += 1.", "While counts.count &gt; k: drop a[l], delete zero keys.", "Record r − l + 1."],
   "note": "Each character enters and leaves once.",
   "code": """func lengthOfLongestSubstringKDistinct(_ s: String,
                                        _ k: Int) -> Int {
    let a = Array(s.utf8)
    var counts: [UInt8: Int] = [:]
    var l = 0, best = 0
    for r in a.indices {
        counts[a[r], default: 0] += 1
        while counts.count > k {
            counts[a[l]]! -= 1
            if counts[a[l]] == 0 { counts[a[l]] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}""",
   "why": "<b>Follow-up (a stream too long to store):</b> keep each character's last index instead of counts. On overflow, evict the stalest character; an ordered map makes that O(1)."},
 ],
 "dry": {"intro": "s = <code>\"eceba\"</code>, k = 2 · approach 2",
  "headers": ["r", "c", "counts", "l", "Window", "best"],
  "rows": [["0–2","e c e","e: 2, c: 1","0","ece","3"],["3","b","e: 1, b: 1","2","eb","3"],["4","a","b: 1, a: 1","3","ba","3 ✓"]],
  "hit": 2, "mono": [2, 4], "note": "At r = 3, dropping e (one of two) and then c empties c's key."},
 "side": [["Every start", "O(n²)", "O(k)", "Opening answer"],
          ["Counts, shrink", "O(n)", "O(k)", "Default answer"]],
 "trigger": "\"At most k distinct\" in the longest window → counts map; <b>number of keys</b> = distinct count.",
 "edges": "k = 0 → 0 · k ≥ distinct letters → n · delete zero-count keys.",
 "related": "#159 … At Most Two Distinct Characters · #904 Fruit Into Baskets · #992 Subarrays with K Different Integers",
 "recall": "counts[a[r]]++; while counts.count > k: counts[a[l]]−−, delete at 0, l++; best = max. O(n).",
}

MOST_FREQUENT = {
 "id": "frequency-most-frequent", "lc": 1838, "title": "Frequency of the Most Frequent Element", "diff": "Medium",
 "tags": ["Sort + window", "Cost formula"], "tech": "a[r] · len − sum ≤ k",
 "problem": ["One operation adds 1 to any element. With at most <b>k</b> operations, what's the highest frequency any value can reach?",
             "Like topping up glasses to the level of the fullest one in a group: after sorting, the cheapest group to level up is a run of neighbours just below the target."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ 10⁵.", "Values can only go up."],
 "example": "[1, 2, 4],     k = 5 → 3   (all to 4)\n[1, 4, 8, 13], k = 5 → 2\n[3, 9, 6],     k = 2 → 1",
 "example_note": "Raising 1 and 2 to 4 costs 3 + 2 = 5.",
 "approaches": [
  {"title": "Sort, grow left from each target", "time": "O(n²)", "space": "O(1)",
   "intuition": "after sorting, for each target a[r], include smaller neighbours from right to left while the total raise fits in k.",
   "steps": ["Sort.", "For each r: add a[r] − a[l] for l = r − 1, r − 2… while within k."],
   "note": "Quadratic after the sort.",
   "code": """func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var best = 0
    for r in a.indices {
        var cost = 0, l = r
        while l > 0 && cost + (a[r] - a[l - 1]) <= k {
            cost += a[r] - a[l - 1]
            l -= 1
        }
        best = max(best, r - l + 1)
    }
    return best
}"""},
  {"title": "Prefix sums + binary search the left edge", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the cost to raise a[l…r] to a[r] is a[r] · (r − l + 1) − sum(l…r). It shrinks as l moves right, so binary search the smallest affordable l.",
   "steps": ["Sort; prefix sums.", "Binary search l in 0…r.", "best = max(best, r − l + 1)."],
   "note": "No window state; each r is independent.",
   "code": """func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var prefix = [0]
    for x in a { prefix.append(prefix.last! + x) }
    var best = 0
    for r in a.indices {
        var lo = 0, hi = r  // smallest affordable l
        while lo < hi {
            let mid = (lo + hi) / 2
            let cost = a[r] * (r - mid + 1) - (prefix[r + 1] - prefix[mid])
            if cost <= k { hi = mid } else { lo = mid + 1 }
        }
        best = max(best, r - lo + 1)
    }
    return best
}"""},
  {"title": "Sort + sliding window on the cost", "time": "O(n log n)", "space": "O(1)",
   "intuition": "as r moves right the target grows, so the best l never moves left. Keep the window sum; shrink while a[r] · len − sum &gt; k.",
   "steps": ["Sort.", "sum += a[r].", "While a[r] · len − sum &gt; k: sum −= a[l], l += 1."],
   "note": "The sort dominates; the window is O(n).",
   "code": """func maxFrequency(_ nums: [Int], _ k: Int) -> Int {
    let a = nums.sorted()
    var l = 0, sum = 0, best = 0
    for r in a.indices {
        sum += a[r]
        while a[r] * (r - l + 1) - sum > k {  // too costly
            sum -= a[l]
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}""",
   "why": "<b>Why neighbours in sorted order?</b> To make m values equal to a[r], the cheapest choice is the m − 1 largest values below it, i.e. the ones right before it. <b>Overflow:</b> a[r] · len ≤ 10¹⁰, fine for a 64-bit Int."},
 ],
 "dry": {"intro": "nums = <code>[1, 4, 8, 13]</code>, k = 5 · approach 3",
  "headers": ["r", "a[r]", "Cost of window", "l after", "best"],
  "rows": [["0","1","0","0","1"],["1","4","4 · 2 − 5 = 3","0","2"],["2","8","8 · 3 − 13 = 11 → shrink → 4","1","2"],["3","13","13 · 3 − 25 = 14 → shrink → 5","2","2 ✓"]],
  "hit": 3, "mono": [2], "note": "Each window of two costs ≤ 5; no window of three does."},
 "side": [["Grow left per target", "O(n²)", "O(1)", "Opening answer"],
          ["Binary search", "O(n log n)", "O(n)", "Independent queries"],
          ["Sliding window", "O(n log n)", "O(1)", "Default answer"]],
 "trigger": "\"Make values equal with limited increments\" → <b>sort</b>, then a window where <b>target · len − sum ≤ budget</b>.",
 "edges": "k large enough for all → n · all equal → n · overflow of a[r] · len in 32-bit languages.",
 "related": "#2968 Apply Operations to Maximize Frequency Score · #1004 Max Consecutive Ones III · #2009 Minimum Number of Operations to Make Array Continuous",
 "recall": "Sort; sum += a[r]; while a[r] · len − sum > k: sum −= a[l], l++; best = max(len). O(n log n).",
}

K_REPEATING = {
 "id": "at-least-k-repeating", "lc": 395, "title": "Longest Substring with At Least K Repeating Characters", "diff": "Medium",
 "tags": ["Divide and conquer", "Window per unique count"], "tech": "Split on rare letters",
 "problem": ["Return the length of the longest substring in which <b>every character appears at least k times</b>.",
             "Like picking a team where every nationality has at least k players: anyone from a group too small to qualify can't be on any team, so split the line at them."],
 "bullets": ["1 ≤ n ≤ 10⁴; lowercase letters; 1 ≤ k ≤ 10⁵."],
 "example": "\"aaabb\",  k = 3 → 3   (\"aaa\")\n\"ababbc\", k = 2 → 5   (\"ababb\")",
 "example_note": "A plain window fails: adding a letter can fix or break validity, so it doesn't shrink cleanly.",
 "approaches": [
  {"title": "Every substring with counts", "time": "O(26 · n²)", "space": "O(1)",
   "intuition": "from each start, extend and check that every present letter has count ≥ k.",
   "steps": ["Counts per start.", "After each extension, check all 26 counts."],
   "note": "Quadratic.",
   "code": """func longestSubstring(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var count = [Int](repeating: 0, count: 26)
        for j in i..<a.count {
            count[Int(a[j]) - 97] += 1
            if count.allSatisfy({ $0 == 0 || $0 >= k }) {
                best = max(best, j - i + 1)
            }
        }
    }
    return best
}"""},
  {"title": "Split on letters that appear fewer than k times", "time": "O(26 · n)", "space": "O(26 · depth)",
   "intuition": "a letter with total count &lt; k can't be in any answer. Split the string at it and solve each piece; if no such letter exists, the whole piece is valid.",
   "steps": ["Shorter than k → 0.", "Find a letter with count &lt; k; split on it; recurse.", "None → return the length."],
   "note": "Each level removes at least one letter for good, so depth ≤ 26.",
   "code": """func longestSubstring(_ s: String, _ k: Int) -> Int {
    longest(Array(s.utf8)[...], k)
}

private func longest(_ a: ArraySlice<UInt8>, _ k: Int) -> Int {
    if a.count < k { return 0 }
    var count = [Int](repeating: 0, count: 26)
    for c in a { count[Int(c) - 97] += 1 }
    if let rare = a.first(where: { count[Int($0) - 97] < k }) {
        return a.split(separator: rare)
            .map { longest($0, k) }.max() ?? 0
    }
    return a.count  // every letter appears ≥ k times
}"""},
  {"title": "One window per number of distinct letters", "time": "O(26 · n)", "space": "O(1)",
   "intuition": "fix h = how many distinct letters the answer has (1…26). With h fixed, the window rule becomes monotone: shrink while there are more than h distinct letters. Check when exactly h are present and all h have count ≥ k.",
   "steps": ["For h in 1…26: run a window.", "Track unique and how many letters reach k.", "unique == h == atLeastK → record."],
   "note": "Adds a dimension to make the window work.",
   "code": """func longestSubstring(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for h in 1...26 {
        var count = [Int](repeating: 0, count: 26)
        var l = 0, unique = 0, atLeastK = 0
        for r in a.indices {
            let c = Int(a[r]) - 97
            if count[c] == 0 { unique += 1 }
            count[c] += 1
            if count[c] == k { atLeastK += 1 }
            while unique > h {
                let d = Int(a[l]) - 97
                if count[d] == k { atLeastK -= 1 }
                count[d] -= 1
                if count[d] == 0 { unique -= 1 }
                l += 1
            }
            if unique == h && atLeastK == h {
                best = max(best, r - l + 1)
            }
        }
    }
    return best
}""",
   "why": "<b>Why fix h?</b> \"Every letter ≥ k\" isn't monotone: growing can fix or break it, so the window doesn't know when to shrink. \"At most h distinct\" is monotone, so fixing h restores the template."},
 ],
 "dry": {"intro": "s = <code>\"ababbc\"</code>, k = 2 · approach 2",
  "headers": ["Piece", "Rare letter", "Result"],
  "rows": [["ababbc","c (count 1)","split → \"ababb\""],["ababb","none (a: 2, b: 3)","valid → 5 ✓"]],
  "hit": 1, "mono": [0], "note": "The empty piece after c returns 0."},
 "side": [["Every substring", "O(26 · n²)", "O(1)", "Opening answer"],
          ["Split on rare letters", "O(26 · n)", "O(26 · depth)", "Short and elegant"],
          ["Window per h", "O(26 · n)", "O(1)", "Window-only answer"]],
 "trigger": "A window condition that <b>isn't monotone</b> → fix an extra parameter (number of distinct letters) or divide and conquer.",
 "edges": "k = 1 → n · k &gt; n → 0 · a rare letter at either end · all letters rare → 0.",
 "related": "#340 Longest Substring with At Most K Distinct Characters · #1763 Longest Nice Substring · #424 Longest Repeating Character Replacement",
 "recall": "Split on any letter with count < k and recurse; or for h in 1…26 run a window with ≤ h distinct and check all h reach k. O(26 · n).",
}

PROBLEMS = [LSWRC, CHAR_REPLACE, ONES_III, FRUITS, TWO_DISTINCT, K_DISTINCT, MOST_FREQUENT, K_REPEATING]
