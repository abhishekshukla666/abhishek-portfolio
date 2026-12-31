# Binary Search · Standard (7) and Modified (5). Tested via /home/claude/tests/bs_ports.py.

BINARY_SEARCH = {
 "id": "binary-search", "lc": 704, "title": "Binary Search", "diff": "Easy",
 "tags": ["Closed interval", "lo ≤ hi"], "tech": "Halve the range each step",
 "problem": ["<code>nums</code> is sorted ascending with distinct values. Return the index of <code>target</code>, or −1, in O(log n).",
             "Like finding a word in a dictionary: open the middle, decide which half the word must be in, and never look at the other half again."],
 "bullets": ["1 ≤ n ≤ 10⁴; values in ±10⁴, all distinct."],
 "example": "[-1, 0, 3, 5, 9, 12], target = 9\n→ 4\n[-1, 0, 3, 5, 9, 12], target = 2\n→ -1",
 "example_note": "10⁴ elements need at most 14 comparisons.",
 "approaches": [
  {"title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "check every element.",
   "steps": ["Return the first index holding target."],
   "note": "Ignores the sorting.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex(of: target) ?? -1
}"""},
  {"title": "Recursive halving", "time": "O(log n)", "space": "O(log n)",
   "intuition": "compare with the middle; recurse into the only half that can hold target.",
   "steps": ["Empty range → −1.", "Middle equals → found; smaller → right half; bigger → left half."],
   "note": "Clear, but uses the call stack.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    func find(_ lo: Int, _ hi: Int) -> Int {
        if lo > hi { return -1 }
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        return nums[mid] < target ? find(mid + 1, hi)
                                  : find(lo, mid - 1)
    }
    return find(0, nums.count - 1)
}"""},
  {"title": "Iterative, closed interval [lo, hi]", "time": "O(log n)", "space": "O(1)",
   "intuition": "keep the invariant \"if target exists, it's in [lo, hi]\". Each comparison discards half of that range.",
   "steps": ["while lo ≤ hi: mid = lo + (hi − lo) / 2.", "Equal → mid; smaller → lo = mid + 1; bigger → hi = mid − 1.", "Range empty → −1."],
   "note": "The template the rest of the topic builds on.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {  // [lo, hi] may still hold target
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return -1
}""",
   "why": "<b>Why lo + (hi − lo) / 2?</b> In languages with 32-bit ints, lo + hi can overflow. Swift's Int is 64-bit and traps on overflow, so it's safe here, but the habit costs nothing."},
 ],
 "dry": {"intro": "nums = <code>[-1, 0, 3, 5, 9, 12]</code>, target = 9 · approach 3",
  "headers": ["lo", "hi", "mid", "nums[mid]", "Action"],
  "rows": [["0","5","2","3","3 &lt; 9 → lo = 3"],["3","5","4","9","found → 4 ✓"]],
  "hit": 1, "note": "Two comparisons for six elements."},
 "side": [["Linear scan", "O(n)", "O(1)", "Unsorted data"],
          ["Recursive", "O(log n)", "O(log n)", "Explaining the idea"],
          ["Iterative", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "<b>Sorted</b> data and a lookup → binary search; state the invariant on [lo, hi].",
 "edges": "Target smaller or larger than everything · one element · target at either end.",
 "related": "#35 Search Insert Position · #34 Find First and Last Position · #33 Search in Rotated Sorted Array",
 "recall": "lo = 0, hi = n − 1; while lo ≤ hi: mid; equal → mid; less → lo = mid + 1; more → hi = mid − 1. −1.",
}

PERFECT_SQUARE = {
 "id": "valid-perfect-square", "lc": 367, "title": "Valid Perfect Square", "diff": "Easy",
 "tags": ["Search a number", "Newton"], "tech": "Binary search on the root",
 "problem": ["Is <code>num</code> a perfect square? Don't use a built-in square root.",
             "Like guessing a side length: try a middle value, square it, and halve the range of possible sides until one fits exactly or none can."],
 "bullets": ["1 ≤ num ≤ 2³¹ − 1."],
 "example": "16 → true   (4 × 4)\n14 → false\n1  → true",
 "example_note": "The search space is the answer itself: 1…num.",
 "approaches": [
  {"title": "Try roots upward", "time": "O(√n)", "space": "O(1)",
   "intuition": "increase i until i · i reaches num.",
   "steps": ["While i · i &lt; num: i += 1.", "Equal → true."],
   "note": "About 46,000 steps at the limit.",
   "code": """func isPerfectSquare(_ num: Int) -> Bool {
    var i = 1
    while i * i < num { i += 1 }
    return i * i == num
}"""},
  {"title": "Binary search on the root", "time": "O(log n)", "space": "O(1)",
   "intuition": "mid · mid grows with mid, so binary search for a mid whose square is exactly num.",
   "steps": ["lo = 1, hi = num.", "Square equal → true; too small → lo = mid + 1; too big → hi = mid − 1."],
   "note": "Searching a number range, not an array.",
   "code": """func isPerfectSquare(_ num: Int) -> Bool {
    var lo = 1, hi = num
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        let square = mid * mid  // ≤ 2^62: fits a 64-bit Int
        if square == num { return true }
        if square < num { lo = mid + 1 } else { hi = mid - 1 }
    }
    return false
}"""},
  {"title": "Newton's method", "time": "O(log n)", "space": "O(1)",
   "intuition": "start at x = num and repeatedly replace x with (x + num / x) / 2, the average of x and num / x. It drops toward √num very quickly; stop when x · x ≤ num.",
   "steps": ["x = num.", "While x · x &gt; num: x = (x + num / x) / 2.", "x · x == num?"],
   "note": "Integer division makes it settle on ⌊√num⌋.",
   "code": """func isPerfectSquare(_ num: Int) -> Bool {
    var x = num
    while x * x > num {
        x = (x + num / x) / 2
    }
    return x * x == num
}""",
   "why": "<b>Overflow note:</b> with num up to 2³¹ − 1, mid · mid and x · x stay below 2⁶² in Swift's 64-bit Int. In Java or C++ with int, compare mid with num / mid instead."},
 ],
 "dry": {"intro": "num = <code>16</code> · approach 3",
  "headers": ["x", "x · x &gt; 16?", "Next x = (x + 16 / x) / 2"],
  "rows": [["16","yes","(16 + 1) / 2 = 8"],["8","yes","(8 + 2) / 2 = 5"],["5","yes","(5 + 3) / 2 = 4"],["4","no (16)","stop → true ✓"]],
  "hit": 3, "note": "Four steps; binary search would take about four as well, but Newton converges much faster on large numbers."},
 "side": [["Try roots", "O(√n)", "O(1)", "Opening answer"],
          ["Binary search", "O(log n)", "O(1)", "Default answer"],
          ["Newton", "O(log n)", "O(1)", "Fast follow-up"]],
 "trigger": "\"Find an integer x with a monotone property\" → <b>binary search on the value</b>, not on an array.",
 "edges": "num = 1 · large num (overflow in 32-bit) · just below / above a square.",
 "related": "#69 Sqrt(x) · #633 Sum of Square Numbers · #441 Arranging Coins",
 "recall": "Binary search mid in 1…num on mid · mid; or Newton: x = (x + num / x) / 2 while x · x > num.",
}

SEARCH_INSERT = {
 "id": "search-insert-position", "lc": 35, "title": "Search Insert Position", "diff": "Easy",
 "tags": ["Lower bound", "Half-open"], "tech": "First index with value ≥ target",
 "problem": ["<code>nums</code> is sorted with distinct values. Return the index of <code>target</code>, or where it would be inserted to keep the order.",
             "Like finding where a new book goes on an alphabetised shelf: the first slot whose book is not before it."],
 "bullets": ["1 ≤ n ≤ 10⁴; distinct values."],
 "example": "[1, 3, 5, 6], 5 → 2\n[1, 3, 5, 6], 2 → 1\n[1, 3, 5, 6], 7 → 4",
 "example_note": "The answer can be n (after everything).",
 "approaches": [
  {"title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "the first index whose value is ≥ target.",
   "steps": ["Scan; none found → n."],
   "note": "Ignores the sorting.",
   "code": """func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex { $0 >= target } ?? nums.count
}"""},
  {"title": "Closed interval, return lo", "time": "O(log n)", "space": "O(1)",
   "intuition": "run the usual search. When it fails, lo has stopped at the first element bigger than target: exactly the insert position.",
   "steps": ["Usual [lo, hi] search.", "Found → mid; else return lo."],
   "note": "Reuses Binary Search, plus one observation.",
   "code": """func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return lo  // first index with nums[i] > target
}"""},
  {"title": "Lower bound on [lo, hi)", "time": "O(log n)", "space": "O(1)",
   "intuition": "search for the first index with nums[i] ≥ target. hi = n is a valid answer (insert at the end), so the range is half-open.",
   "steps": ["lo = 0, hi = n; while lo &lt; hi.", "nums[mid] &lt; target → lo = mid + 1; else hi = mid.", "Return lo."],
   "note": "The \"first true\" template: no equality case needed.",
   "code": """func searchInsert(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count  // answer is in [lo, hi]
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] < target { lo = mid + 1 } else { hi = mid }
    }
    return lo
}""",
   "why": "<b>Two templates to know:</b> closed [lo, hi] with lo ≤ hi for \"find exactly\"; half-open [lo, hi) with lo &lt; hi and hi = mid for \"first index where a condition becomes true\". Most later problems use the second."},
 ],
 "dry": {"intro": "nums = <code>[1, 3, 5, 6]</code>, target = 2 · approach 3",
  "headers": ["lo", "hi", "mid", "nums[mid]", "Action"],
  "rows": [["0","4","2","5","≥ 2 → hi = 2"],["0","2","1","3","≥ 2 → hi = 1"],["0","1","0","1","&lt; 2 → lo = 1"],["1","1","—","—","→ 1 ✓"]],
  "hit": 3, "note": "lo and hi meet at the first value ≥ 2."},
 "side": [["Linear", "O(n)", "O(1)", "Tiny arrays"],
          ["Closed interval", "O(log n)", "O(1)", "Reuse plain search"],
          ["Lower bound", "O(log n)", "O(1)", "Default template"]],
 "trigger": "\"Where would it go\" / \"first element ≥ x\" → <b>lower bound</b> on a half-open range.",
 "edges": "Insert at 0 · insert at n · target present.",
 "related": "#704 Binary Search · #34 Find First and Last Position · #744 Find Smallest Letter Greater Than Target",
 "recall": "lo = 0, hi = n; while lo < hi: nums[mid] < target ? lo = mid + 1 : hi = mid. Return lo.",
}

FIRST_BAD = {
 "id": "first-bad-version", "lc": 278, "title": "First Bad Version", "diff": "Easy",
 "tags": ["First true", "API calls"], "tech": "Boundary of false…true",
 "problem": ["Versions 1…n; once a version is bad, every later one is bad. Using the API <code>isBadVersion(v)</code>, find the first bad version with as few calls as possible.",
             "Like finding when a bug crept into a codebase by testing builds: test the middle build, and keep the half that still contains the switch from good to bad."],
 "bullets": ["1 ≤ bad ≤ n ≤ 2³¹ − 1.", "The answer always exists."],
 "example": "n = 5, bad = 4\nisBadVersion(3) → false\nisBadVersion(5) → true\nisBadVersion(4) → true\n→ 4",
 "example_note": "This is \"find the first true\" on a sorted boolean array.",
 "approaches": [
  {"tier": "Brute force", "title": "Test versions in order", "time": "O(n) calls", "space": "O(1)",
   "intuition": "call the API on 1, 2, 3… until it says bad.",
   "steps": ["First v with isBadVersion(v) → return it."],
   "note": "Up to 2 × 10⁹ calls.",
   "code": """class Solution: VersionControl {
    func firstBadVersion(_ n: Int) -> Int {
        var v = 1
        while !isBadVersion(v) { v += 1 }
        return v
    }
}"""},
  {"tier": "Optimal", "title": "Binary search for the first true", "time": "O(log n) calls", "space": "O(1)",
   "intuition": "the answer is in [lo, hi]. A bad mid could be the first, so keep it (hi = mid); a good mid can't, so drop it (lo = mid + 1).",
   "steps": ["lo = 1, hi = n; while lo &lt; hi.", "isBadVersion(mid) → hi = mid; else lo = mid + 1.", "Return lo."],
   "note": "At most 31 calls for n = 2³¹ − 1.",
   "code": """class Solution: VersionControl {
    func firstBadVersion(_ n: Int) -> Int {
        var lo = 1, hi = n
        while lo < hi {
            let mid = lo + (hi - lo) / 2
            if isBadVersion(mid) { hi = mid } else { lo = mid + 1 }
        }
        return lo  // lo == hi: the first bad version
    }
}""",
   "why": "<b>Why <code>lo &lt; hi</code> and hi = mid?</b> The answer is always inside [lo, hi]; stopping when they meet means no extra API call to confirm it. With lo ≤ hi you'd need to track the answer separately."},
 ],
 "dry": {"intro": "n = 5, first bad = 4 · approach 2",
  "headers": ["lo", "hi", "mid", "isBadVersion(mid)", "Action"],
  "rows": [["1","5","3","false","lo = 4"],["4","5","4","true","hi = 4"],["4","4","—","—","→ 4 ✓"]],
  "hit": 2, "note": "Two API calls."},
 "side": [["Test in order", "O(n) calls", "O(1)", "Never at this size"],
          ["First true", "O(log n) calls", "O(1)", "Default answer"]],
 "trigger": "A <b>monotone yes/no</b> over a range (false…false true…true) → binary search for the first true.",
 "edges": "First version bad · last version bad · n = 1 · huge n (use lo + (hi − lo) / 2).",
 "related": "#35 Search Insert Position · #374 Guess Number Higher or Lower · #875 Koko Eating Bananas",
 "recall": "lo = 1, hi = n; while lo < hi: bad(mid) ? hi = mid : lo = mid + 1. Return lo.",
}

GUESS_NUMBER = {
 "id": "guess-number", "lc": 374, "title": "Guess Number Higher or Lower", "diff": "Easy",
 "tags": ["Interactive", "Three-way answer"], "tech": "Narrow by the hint",
 "problem": ["A number was picked from 1…n. The API <code>guess(num)</code> returns −1 if num is higher than the pick, 1 if it's lower, and 0 if it's right. Find the pick.",
             "The classic party game: each answer of \"higher\" or \"lower\" throws away half of the remaining numbers."],
 "bullets": ["1 ≤ pick ≤ n ≤ 2³¹ − 1.", "Careful: −1 means <b>your guess</b> is too high."],
 "example": "n = 10, pick = 6\nguess(5) → 1   (go higher)\nguess(8) → -1  (go lower)\nguess(6) → 0\n→ 6",
 "example_note": "The sign describes the pick relative to your guess.",
 "approaches": [
  {"tier": "Brute force", "title": "Guess 1, 2, 3, …", "time": "O(n) calls", "space": "O(1)",
   "intuition": "ask every number in order until the API says 0.",
   "steps": ["guess(v) == 0 → return v."],
   "note": "Wastes the higher/lower hints.",
   "code": """class Solution: GuessGame {
    func guessNumber(_ n: Int) -> Int {
        var v = 1
        while guess(v) != 0 { v += 1 }
        return v
    }
}"""},
  {"tier": "Optimal", "title": "Binary search with the hint", "time": "O(log n) calls", "space": "O(1)",
   "intuition": "guess the middle; the answer tells you which half to keep.",
   "steps": ["0 → done.", "−1 (too high) → hi = mid − 1.", "1 (too low) → lo = mid + 1."],
   "note": "Store the API result once per step.",
   "code": """class Solution: GuessGame {
    func guessNumber(_ n: Int) -> Int {
        var lo = 1, hi = n
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            switch guess(mid) {
            case 0: return mid
            case -1: hi = mid - 1  // mid is too high
            default: lo = mid + 1  // mid is too low
            }
        }
        return -1  // unreachable: a pick always exists
    }
}""",
   "why": "<b>Why not ternary search?</b> Splitting into thirds needs two calls per step to cut the range to a third, which is more calls overall than binary search's one call per half."},
 ],
 "dry": {"intro": "n = 10, pick = 6 · approach 2",
  "headers": ["lo", "hi", "mid", "guess(mid)", "Action"],
  "rows": [["1","10","5","1","lo = 6"],["6","10","8","−1","hi = 7"],["6","7","6","0","→ 6 ✓"]],
  "hit": 2, "note": "Three calls."},
 "side": [["Guess in order", "O(n) calls", "O(1)", "Never"],
          ["Binary search", "O(log n) calls", "O(1)", "Default answer"]],
 "trigger": "An oracle that says <b>higher / lower / equal</b> → closed-interval binary search on its answer.",
 "edges": "pick = 1 or n · n = 1 · reading −1 the wrong way round.",
 "related": "#278 First Bad Version · #375 Guess Number Higher or Lower II · #704 Binary Search",
 "recall": "lo = 1, hi = n; switch guess(mid): 0 → mid, −1 → hi = mid − 1, 1 → lo = mid + 1.",
}

NEXT_LETTER = {
 "id": "smallest-letter-greater", "lc": 744, "title": "Find Smallest Letter Greater Than Target", "diff": "Easy",
 "tags": ["Upper bound", "Wrap around"], "tech": "First letter > target, else wrap",
 "problem": ["<code>letters</code> is sorted (with repeats) and has at least two different letters. Return the smallest letter strictly greater than <code>target</code>; if none, wrap around to letters[0].",
             "Like finding the next train after a given time on a circular daily timetable: the first one later today, or else the first one tomorrow."],
 "bullets": ["2 ≤ n ≤ 10⁴; lowercase letters, sorted."],
 "example": "[\"c\", \"f\", \"j\"], \"a\" → \"c\"\n[\"c\", \"f\", \"j\"], \"c\" → \"f\"\n[\"x\", \"x\", \"y\", \"y\"], \"z\" → \"x\"",
 "example_note": "Strictly greater: \"c\" doesn't count for target \"c\".",
 "approaches": [
  {"tier": "Brute force", "title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "first letter &gt; target, else the first letter.",
   "steps": ["first(where: &gt; target) ?? letters[0]."],
   "note": "One line, but linear.",
   "code": """func nextGreatestLetter(_ letters: [Character],
                        _ target: Character) -> Character {
    letters.first { $0 > target } ?? letters[0]
}"""},
  {"tier": "Optimal", "title": "Upper bound, then wrap", "time": "O(log n)", "space": "O(1)",
   "intuition": "find the first index with letters[i] &gt; target (an upper bound). If it's n, wrap to 0 with % n.",
   "steps": ["letters[mid] ≤ target → lo = mid + 1; else hi = mid.", "Return letters[lo % n]."],
   "note": "Upper bound is lower bound with ≤ instead of &lt;.",
   "code": """func nextGreatestLetter(_ letters: [Character],
                        _ target: Character) -> Character {
    var lo = 0, hi = letters.count
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if letters[mid] <= target { lo = mid + 1 } else { hi = mid }
    }
    return letters[lo % letters.count]  // n wraps to 0
}""",
   "why": "<b>Lower vs upper bound:</b> lower bound = first index with value ≥ x (condition <code>&lt; x</code> moves lo); upper bound = first index with value &gt; x (condition <code>≤ x</code> moves lo). Upper − lower = number of copies of x."},
 ],
 "dry": {"intro": "letters = [c, f, j] · approach 2",
  "headers": ["target", "Probes (lo, hi, mid → letter)", "lo", "Answer"],
  "rows": [["c","(0, 3, 1 → f) → hi = 1; (0, 1, 0 → c) → lo = 1","1","f"],["j","(0, 3, 1 → f) → lo = 2; (2, 3, 2 → j) → lo = 3","3","3 % 3 = 0 → c ✓"]],
  "hit": 1, "note": "lo = n means \"nothing greater\": wrap to the first letter."},
 "side": [["Linear", "O(n)", "O(1)", "Tiny input"],
          ["Upper bound + wrap", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "\"Smallest element <b>strictly greater</b> than x\" → upper bound; circular → wrap with % n.",
 "edges": "Target beyond the last letter (wrap) · repeated letters · target before the first letter.",
 "related": "#35 Search Insert Position · #34 Find First and Last Position · #2300 Successful Pairs of Spells and Potions",
 "recall": "lo = 0, hi = n; letters[mid] ≤ target ? lo = mid + 1 : hi = mid. Return letters[lo % n].",
}

FIRST_LAST = {
 "id": "first-last-position", "lc": 34, "title": "Find First and Last Position of Element in Sorted Array", "diff": "Medium",
 "tags": ["Lower bound", "Two searches"], "tech": "lowerBound(t), lowerBound(t + 1) − 1",
 "problem": ["<code>nums</code> is sorted (with duplicates). Return [first, last] index of <code>target</code>, or [−1, −1], in O(log n).",
             "Like finding where a surname's pages start and end in a phone book: one search for the first page with that name, another for the first page after it."],
 "bullets": ["0 ≤ n ≤ 10⁵; values in ±10⁹."],
 "example": "[5, 7, 7, 8, 8, 10], 8 → [3, 4]\n[5, 7, 7, 8, 8, 10], 6 → [-1, -1]\n[], 0 → [-1, -1]",
 "example_note": "Must stay O(log n) even when every element equals target.",
 "approaches": [
  {"title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "first and last index of target.",
   "steps": ["firstIndex and lastIndex."],
   "note": "Linear.",
   "code": """func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    guard let first = nums.firstIndex(of: target) else {
        return [-1, -1]
    }
    return [first, nums.lastIndex(of: target)!]
}"""},
  {"title": "Find any copy, then expand", "time": "O(log n + k)", "space": "O(1)",
   "intuition": "binary search finds some copy; walk left and right while the neighbours match.",
   "steps": ["Binary search for target.", "Expand both ways."],
   "note": "Degrades to O(n) when target fills the array.",
   "code": """func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    var lo = 0, hi = nums.count - 1, hit = -1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { hit = mid; break }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    guard hit != -1 else { return [-1, -1] }
    var l = hit, r = hit
    while l > 0 && nums[l - 1] == target { l -= 1 }
    while r < nums.count - 1 && nums[r + 1] == target { r += 1 }
    return [l, r]
}"""},
  {"title": "Two lower bounds", "time": "O(log n)", "space": "O(1)",
   "intuition": "first = first index ≥ target. The last copy sits just before the first index ≥ target + 1.",
   "steps": ["first = lowerBound(target); not equal → [−1, −1].", "last = lowerBound(target + 1) − 1."],
   "note": "One helper, two calls; integers make target + 1 the next value.",
   "code": """func searchRange(_ nums: [Int], _ target: Int) -> [Int] {
    func lowerBound(_ x: Int) -> Int {  // first i: nums[i] >= x
        var lo = 0, hi = nums.count
        while lo < hi {
            let mid = lo + (hi - lo) / 2
            if nums[mid] < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    let first = lowerBound(target)
    guard first < nums.count && nums[first] == target else {
        return [-1, -1]
    }
    return [first, lowerBound(target + 1) - 1]
}""",
   "why": "<b>Count of a value</b> in a sorted array = lowerBound(x + 1) − lowerBound(x), or upperBound − lowerBound for non-integer keys."},
 ],
 "dry": {"intro": "nums = <code>[5, 7, 7, 8, 8, 10]</code>, target = 8 · approach 3",
  "headers": ["Call", "Probes (mid → value)", "Result"],
  "rows": [["lowerBound(8)","3 → 8, 1 → 7, 2 → 7","3"],["lowerBound(9)","3 → 8, 5 → 10, 4 → 8","5 → last = 4 ✓"]],
  "hit": 1, "mono": [1], "note": "Six probes in total, no matter how many 8s there are."},
 "side": [["Linear", "O(n)", "O(1)", "Tiny input"],
          ["Find + expand", "O(log n + k)", "O(1)", "Few duplicates"],
          ["Two lower bounds", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "<b>Range of equal values</b> in a sorted array → lower bound of x and of x + 1 (or upper bound).",
 "edges": "Empty array · target absent · whole array equal to target · target at the ends.",
 "related": "#35 Search Insert Position · #744 Find Smallest Letter Greater Than Target · #2089 Find Target Indices After Sorting Array",
 "recall": "first = lowerBound(t); if missing → [−1, −1]; last = lowerBound(t + 1) − 1. O(log n).",
}

ROTATED = {
 "id": "search-rotated", "lc": 33, "title": "Search in Rotated Sorted Array", "diff": "Medium",
 "tags": ["Rotated array", "One sorted half"], "tech": "Pick the sorted half, test the range",
 "problem": ["A sorted array of distinct values was rotated at an unknown pivot (e.g. [0,1,2,4,5,6,7] → [4,5,6,7,0,1,2]). Find <code>target</code>'s index in O(log n), or −1.",
             "Like a clock face read from a random hour: split it anywhere, and one side is always in order. Check whether the target fits that ordered side."],
 "bullets": ["1 ≤ n ≤ 5000; distinct values."],
 "example": "[4, 5, 6, 7, 0, 1, 2], 0 → 4\n[4, 5, 6, 7, 0, 1, 2], 3 → -1\n[1], 0 → -1",
 "example_note": "At least one of [lo, mid] and [mid, hi] is always sorted.",
 "approaches": [
  {"title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "look at every element.",
   "steps": ["firstIndex(of:)."],
   "note": "Ignores the structure.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    nums.firstIndex(of: target) ?? -1
}"""},
  {"title": "Find the rotation point, then search one side", "time": "O(log n)", "space": "O(1)",
   "intuition": "binary search for the minimum's index p (the rotation point). [p…n − 1] and [0…p − 1] are both sorted; search the one whose range contains target.",
   "steps": ["p = index of the minimum (compare with nums[hi]).", "target in nums[p]…nums[n − 1] → search there; else 0…p − 1.", "Plain binary search."],
   "note": "Two clean searches.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {  // index of the minimum
        let mid = lo + (hi - lo) / 2
        if nums[mid] > nums[hi] { lo = mid + 1 } else { hi = mid }
    }
    let p = lo, last = nums.count - 1
    (lo, hi) = (nums[p] <= target && target <= nums[last])
        ? (p, last) : (0, p - 1)
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[mid] < target { lo = mid + 1 } else { hi = mid - 1 }
    }
    return -1
}"""},
  {"title": "One pass: decide which half is sorted", "time": "O(log n)", "space": "O(1)",
   "intuition": "at each mid, the half that's in order can be range-checked. If target lies in it, go there; otherwise go to the other half.",
   "steps": ["nums[lo] ≤ nums[mid] → left half sorted: target in [nums[lo], nums[mid]) → hi = mid − 1, else lo = mid + 1.", "Otherwise right half sorted: target in (nums[mid], nums[hi]] → lo = mid + 1, else hi = mid − 1."],
   "note": "The standard answer.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return mid }
        if nums[lo] <= nums[mid] {  // left half is sorted
            if nums[lo] <= target && target < nums[mid] {
                hi = mid - 1
            } else {
                lo = mid + 1
            }
        } else {  // right half is sorted
            if nums[mid] < target && target <= nums[hi] {
                lo = mid + 1
            } else {
                hi = mid - 1
            }
        }
    }
    return -1
}""",
   "why": "<b>Why ≤ in nums[lo] ≤ nums[mid]?</b> When lo == mid (two elements left), the left \"half\" is just one element, which is sorted. Using &lt; would wrongly treat it as the rotated side."},
 ],
 "dry": {"intro": "nums = <code>[4, 5, 6, 7, 0, 1, 2]</code>, target = 0 · approach 3",
  "headers": ["lo", "hi", "mid", "Sorted half", "Action"],
  "rows": [["0","6","3 (7)","left [4…7]","0 not in it → lo = 4"],["4","6","5 (1)","left [0…1]","0 in [0, 1) → hi = 4"],["4","4","4 (0)","—","found → 4 ✓"]],
  "hit": 2, "note": "Each step range-checks only the sorted half."},
 "side": [["Linear", "O(n)", "O(1)", "Opening answer"],
          ["Rotation point + search", "O(log n)", "O(1)", "Two simple steps"],
          ["Sorted-half check", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "<b>Rotated</b> sorted array → one half around mid is always sorted; range-check that half.",
 "edges": "No rotation · rotation by 1 · two elements · target at the rotation point.",
 "related": "#81 Search in Rotated Sorted Array II · #153 Find Minimum in Rotated Sorted Array · #154 Find Minimum II",
 "recall": "If nums[lo] ≤ nums[mid]: left sorted, check target in [lo, mid); else right sorted, check (mid, hi].",
}

ROTATED_II = {
 "id": "search-rotated-ii", "lc": 81, "title": "Search in Rotated Sorted Array II", "diff": "Medium",
 "tags": ["Rotated array", "Duplicates"], "tech": "Shrink both ends on a tie",
 "problem": ["Same as Search in Rotated Sorted Array, but values may <b>repeat</b>. Return whether target exists.",
             "With duplicates, nums[lo] == nums[mid] == nums[hi] gives no clue which side is sorted. Then the only safe move is to drop both ends and look again."],
 "bullets": ["1 ≤ n ≤ 5000.", "Follow-up: how do duplicates affect the running time?"],
 "example": "[2, 5, 6, 0, 0, 1, 2], 0 → true\n[2, 5, 6, 0, 0, 1, 2], 3 → false\n[1, 0, 1, 1, 1], 0 → true",
 "example_note": "In the last case, lo, mid and hi all hold 1.",
 "approaches": [
  {"tier": "Brute force", "title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "contains(target).",
   "steps": ["Scan."],
   "note": "Also the worst case of the optimal version.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Bool {
    nums.contains(target)
}"""},
  {"tier": "Optimal", "title": "Sorted-half check, shrink on a three-way tie", "time": "O(log n) avg, O(n) worst", "space": "O(1)",
   "intuition": "the #33 logic works whenever nums[lo], nums[mid], nums[hi] aren't all equal. When they are, neither half can be proven sorted, but nums[lo] and nums[hi] aren't the target (mid already isn't), so drop both.",
   "steps": ["nums[mid] == target → true.", "nums[lo] == nums[mid] == nums[hi] → lo += 1, hi −= 1.", "Else the #33 sorted-half check."],
   "note": "All-equal arrays like [1, 1, 1, …, 1] make it linear.",
   "code": """func search(_ nums: [Int], _ target: Int) -> Bool {
    var lo = 0, hi = nums.count - 1
    while lo <= hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] == target { return true }
        if nums[lo] == nums[mid] && nums[mid] == nums[hi] {
            lo += 1; hi -= 1  // can't tell: shrink both ends
        } else if nums[lo] <= nums[mid] {  // left sorted
            if nums[lo] <= target && target < nums[mid] {
                hi = mid - 1
            } else { lo = mid + 1 }
        } else {  // right sorted
            if nums[mid] < target && target <= nums[hi] {
                lo = mid + 1
            } else { hi = mid - 1 }
        }
    }
    return false
}""",
   "why": "<b>Follow-up answer:</b> duplicates break the guarantee that one comparison reveals the sorted half, so the worst case becomes O(n). No algorithm can avoid that: [1, 1, …, 0, …, 1] hides the 0 anywhere."},
 ],
 "dry": {"intro": "nums = <code>[1, 0, 1, 1, 1]</code>, target = 0 · approach 2",
  "headers": ["lo", "hi", "mid", "lo / mid / hi values", "Action"],
  "rows": [["0","4","2","1 / 1 / 1","tie → lo = 1, hi = 3"],["1","3","2","0 / 1 / 1","left sorted; 0 in [0, 1) → hi = 1"],["1","1","1","0","found ✓"]],
  "hit": 2, "note": "Without the tie rule, step 1 would wrongly pick the left half as sorted."},
 "side": [["Linear", "O(n)", "O(1)", "Simple"],
          ["Shrink on tie", "O(log n) avg", "O(1)", "Default answer"]],
 "trigger": "Rotated array <b>with duplicates</b> → #33 plus \"lo, mid, hi all equal → shrink both ends\".",
 "edges": "All equal · target equals the repeated value · rotation splitting a run of duplicates.",
 "related": "#33 Search in Rotated Sorted Array · #154 Find Minimum in Rotated Sorted Array II · #153 Find Minimum in Rotated Sorted Array",
 "recall": "Equal → true; lo == mid == hi → shrink both; else the sorted-half check. Worst O(n).",
}

FIND_MIN = {
 "id": "find-min-rotated", "lc": 153, "title": "Find Minimum in Rotated Sorted Array", "diff": "Medium",
 "tags": ["Rotated array", "Compare with hi"], "tech": "nums[mid] > nums[hi] → min is right",
 "problem": ["A sorted array of distinct values was rotated 1…n times. Return its minimum in O(log n).",
             "Like finding where a downhill step hides in an otherwise rising staircase: compare the middle step with the last one to see which side the drop is on."],
 "bullets": ["1 ≤ n ≤ 5000; distinct values."],
 "example": "[3, 4, 5, 1, 2]       → 1\n[4, 5, 6, 7, 0, 1, 2] → 0\n[11, 13, 15, 17]      → 11",
 "example_note": "Rotating n times leaves the array unrotated.",
 "approaches": [
  {"title": "Linear scan", "time": "O(n)", "space": "O(1)",
   "intuition": "nums.min().",
   "steps": ["Scan for the smallest."],
   "note": "Linear.",
   "code": """func findMin(_ nums: [Int]) -> Int {
    nums.min()!
}"""},
  {"title": "Compare with the first element", "time": "O(log n)", "space": "O(1)",
   "intuition": "if the array isn't rotated, nums[0] is the minimum. Otherwise, elements ≥ nums[0] belong to the left run; find the first element smaller than nums[0].",
   "steps": ["nums[0] ≤ nums[last] → return nums[0].", "First index with nums[i] &lt; nums[0]."],
   "note": "Needs the unrotated special case.",
   "code": """func findMin(_ nums: [Int]) -> Int {
    if nums[0] <= nums[nums.count - 1] { return nums[0] }
    var lo = 0, hi = nums.count - 1
    while lo < hi {  // first index with nums[i] < nums[0]
        let mid = lo + (hi - lo) / 2
        if nums[mid] >= nums[0] { lo = mid + 1 } else { hi = mid }
    }
    return nums[lo]
}"""},
  {"title": "Compare with nums[hi]", "time": "O(log n)", "space": "O(1)",
   "intuition": "if nums[mid] &gt; nums[hi], the drop (and the minimum) is to the right of mid. Otherwise mid…hi is sorted, so the minimum is at mid or to its left.",
   "steps": ["lo &lt; hi loop.", "nums[mid] &gt; nums[hi] → lo = mid + 1.", "Else hi = mid. Return nums[lo]."],
   "note": "No special case for an unrotated array.",
   "code": """func findMin(_ nums: [Int]) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] > nums[hi] {
            lo = mid + 1  // the drop is right of mid
        } else {
            hi = mid      // mid...hi sorted: min is at mid or left
        }
    }
    return nums[lo]
}""",
   "why": "<b>Why nums[hi], not nums[lo]?</b> nums[mid] &gt; nums[lo] is true both when the left side is sorted and when there's no rotation at all, so it can't tell you where the minimum is. nums[hi] always can."},
 ],
 "dry": {"intro": "nums = <code>[3, 4, 5, 1, 2]</code> · approach 3",
  "headers": ["lo", "hi", "mid", "nums[mid] vs nums[hi]", "Action"],
  "rows": [["0","4","2","5 &gt; 2","lo = 3"],["3","4","3","1 ≤ 2","hi = 3"],["3","3","—","—","→ 1 ✓"]],
  "hit": 2, "note": "Two comparisons."},
 "side": [["Linear", "O(n)", "O(1)", "Opening answer"],
          ["Compare with first", "O(log n)", "O(1)", "Needs a special case"],
          ["Compare with hi", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Minimum (or rotation point) of a rotated sorted array → compare <b>nums[mid] with nums[hi]</b>.",
 "edges": "Not rotated · one element · two elements · minimum at the last index.",
 "related": "#154 Find Minimum in Rotated Sorted Array II · #33 Search in Rotated Sorted Array · #162 Find Peak Element",
 "recall": "lo < hi: nums[mid] > nums[hi] ? lo = mid + 1 : hi = mid. Return nums[lo].",
}

PEAK = {
 "id": "find-peak-element", "lc": 162, "title": "Find Peak Element", "diff": "Medium",
 "tags": ["Unsorted search", "Follow the slope"], "tech": "Walk uphill",
 "problem": ["Return the index of any <b>peak</b>: an element strictly greater than its neighbours (outside the array counts as −∞). Neighbours are never equal. Must be O(log n).",
             "Like hiking in fog: if the ground rises to your right, there must be a summit somewhere to the right, because the land eventually drops to −∞."],
 "bullets": ["1 ≤ n ≤ 1000; nums[i] ≠ nums[i + 1]."],
 "example": "[1, 2, 3, 1]          → 2\n[1, 2, 1, 3, 5, 6, 4] → 1 or 5",
 "example_note": "Any peak is accepted.",
 "approaches": [
  {"tier": "Brute force", "title": "First downhill step", "time": "O(n)", "space": "O(1)",
   "intuition": "the first i with nums[i] &gt; nums[i + 1] is a peak (everything before it rises). No drop → the last index.",
   "steps": ["Scan for the first drop."],
   "note": "Simple, but linear.",
   "code": """func findPeakElement(_ nums: [Int]) -> Int {
    for i in 0..<(nums.count - 1) where nums[i] > nums[i + 1] {
        return i
    }
    return nums.count - 1
}"""},
  {"tier": "Optimal", "title": "Binary search on the slope", "time": "O(log n)", "space": "O(1)",
   "intuition": "compare mid with mid + 1. Rising → a peak exists to the right (lo = mid + 1). Falling → mid or something left of it is a peak (hi = mid).",
   "steps": ["lo &lt; hi loop.", "nums[mid] &lt; nums[mid + 1] → lo = mid + 1.", "Else hi = mid. Return lo."],
   "note": "Binary search without a sorted array: only a guarantee about one side.",
   "code": """func findPeakElement(_ nums: [Int]) -> Int {
    var lo = 0, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if nums[mid] < nums[mid + 1] {
            lo = mid + 1  // uphill to the right
        } else {
            hi = mid      // downhill: a peak at mid or left
        }
    }
    return lo
}""",
   "why": "<b>Why is mid + 1 always valid?</b> With lo &lt; hi, mid &lt; hi ≤ n − 1. <b>The lesson:</b> binary search needs a rule that discards half safely, not a sorted array."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 1, 3, 5, 6, 4]</code> · approach 2",
  "headers": ["lo", "hi", "mid", "nums[mid] vs nums[mid + 1]", "Action"],
  "rows": [["0","6","3","3 &lt; 5","lo = 4"],["4","6","5","6 &gt; 4","hi = 5"],["4","5","4","5 &lt; 6","lo = 5"],["5","5","—","—","→ 5 ✓"]],
  "hit": 3, "note": "It finds the peak 6; the peak 2 at index 1 is just as valid."},
 "side": [["First drop", "O(n)", "O(1)", "Small n"],
          ["Slope search", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "A local max / min in O(log n) without sorting → binary search on the <b>slope</b> (mid vs mid + 1).",
 "edges": "n = 1 → 0 · strictly increasing → n − 1 · strictly decreasing → 0.",
 "related": "#852 Peak Index in a Mountain Array · #1095 Find in Mountain Array · #1901 Find a Peak Element II",
 "recall": "lo < hi: nums[mid] < nums[mid + 1] ? lo = mid + 1 : hi = mid. Return lo.",
}

MOUNTAIN = {
 "id": "find-in-mountain-array", "lc": 1095, "title": "Find in Mountain Array", "diff": "Hard",
 "tags": ["Interactive", "Three searches"], "tech": "Peak, then left, then right",
 "problem": ["A mountain array strictly rises to a peak, then strictly falls. Through the API <code>MountainArray.get(i)</code> / <code>length()</code>, return the <b>smallest</b> index of target, or −1. At most 100 get calls.",
             "Like looking for an altitude on a single-peak trail: find the summit first, then search the ascent (which is sorted up) before the descent (sorted down)."],
 "bullets": ["3 ≤ length ≤ 10⁴.", "More than 100 calls to get is a wrong answer."],
 "example": "[1, 2, 3, 4, 5, 3, 1], 3 → 2\n[0, 1, 2, 4, 2, 1], 3     → -1",
 "example_note": "3 appears at 2 and 5; return the smaller index.",
 "approaches": [
  {"tier": "Brute force", "title": "Scan with get", "time": "O(n) calls", "space": "O(1)",
   "intuition": "call get(i) left to right.",
   "steps": ["First i with get(i) == target."],
   "note": "Fails the 100-call limit for long arrays.",
   "code": """func findInMountainArray(_ target: Int,
                         _ mountainArr: MountainArray) -> Int {
    for i in 0..<mountainArr.length()
    where mountainArr.get(i) == target {
        return i
    }
    return -1
}"""},
  {"tier": "Optimal", "title": "Find the peak, then two binary searches", "time": "O(log n) calls", "space": "O(1)",
   "intuition": "1) slope search for the peak (Find Peak Element). 2) ascending binary search on 0…peak; found → done (it's the smaller index). 3) else descending binary search on peak + 1…n − 1, with the comparisons flipped.",
   "steps": ["Peak: get(mid) &lt; get(mid + 1) → lo = mid + 1, else hi = mid.", "Search left side (ascending).", "Search right side (descending)."],
   "note": "About 3 · 14 ≈ 42 calls for n = 10⁴.",
   "code": """func findInMountainArray(_ target: Int,
                         _ mountainArr: MountainArray) -> Int {
    let n = mountainArr.length()
    var lo = 0, hi = n - 1
    while lo < hi {  // 1) peak
        let mid = lo + (hi - lo) / 2
        if mountainArr.get(mid) < mountainArr.get(mid + 1) {
            lo = mid + 1
        } else { hi = mid }
    }
    let peak = lo
    func find(_ lo: Int, _ hi: Int, ascending: Bool) -> Int {
        var lo = lo, hi = hi
        while lo <= hi {
            let mid = lo + (hi - lo) / 2
            let v = mountainArr.get(mid)
            if v == target { return mid }
            if (v < target) == ascending { lo = mid + 1 }
            else { hi = mid - 1 }
        }
        return -1
    }
    let left = find(0, peak, ascending: true)  // 2) smaller index first
    return left != -1 ? left : find(peak + 1, n - 1, ascending: false)
}""",
   "why": "<b>One helper for both directions:</b> on the descending side, \"value &lt; target\" means target is to the left. <code>(v &lt; target) == ascending</code> flips the rule in one expression."},
 ],
 "dry": {"intro": "[1, 2, 3, 4, 5, 3, 1], target = 3 · approach 2",
  "headers": ["Phase", "Range", "Result"],
  "rows": [["Peak search","0…6","peak = 4 (value 5)"],["Ascending search","0…4","mid 2 → 3 = target ✓"],["Descending search","—","skipped"]],
  "hit": 1, "note": "Searching the ascent first guarantees the smaller index."},
 "side": [["Scan with get", "O(n) calls", "O(1)", "Breaks the limit"],
          ["Peak + two searches", "O(log n) calls", "O(1)", "Default answer"]],
 "trigger": "Bitonic (up then down) data → <b>find the turning point</b>, then binary search each monotone side.",
 "edges": "Target is the peak · target only on the descent · target missing · prefer the smaller index.",
 "related": "#162 Find Peak Element · #852 Peak Index in a Mountain Array · #33 Search in Rotated Sorted Array",
 "recall": "Peak by slope search; ascending search on 0…peak; if not found, descending search on peak + 1…n − 1.",
}

STANDARD = [BINARY_SEARCH, PERFECT_SQUARE, SEARCH_INSERT, FIRST_BAD, GUESS_NUMBER, NEXT_LETTER, FIRST_LAST]
MODIFIED = [ROTATED, ROTATED_II, FIND_MIN, PEAK, MOUNTAIN]
