# Content for Topic 05 · Two Pointers (AlgoMaster AM-600).

TOPIC = {
    "num": "05",
    "name": "Two Pointers",
    "slug": "twopointers",
    "lead": "Two indices walk the data so that each step rules out many candidates at once. That turns O(n²) pair checks into O(n) scans. The key question each time: why does moving this pointer never skip the answer?",
    "cheat_title": "Pointer shapes",
    "cheat": {
        "headers": ["Shape", "Use when", "Here"],
        "rows": [
            ["Opposite ends  l → ← r", "Sorted input; pairs, sums, widths", "Two Sum II, 3Sum, 4Sum, Container, Trap, Boats"],
            ["One pointer per sequence", "Merge or compare two sequences", "Merge Strings, Word Abbreviation"],
            ["From the back", "Fill without overwriting; undo with backspaces", "Merge Sorted Array, Squares, Backspace"],
            ["Read / write", "Rewrite an array in place", "String Compression"],
            ["Expand from a center", "Palindromes", "Longest Palindromic Substring"],
            ["Runs and last-seen indices", "Count substrings / subarrays in one pass", "Count Binary Substrings, Fixed Bounds"],
        ],
        "note": "Sorting costs O(n log n) but often unlocks an O(n) scan. Strings: index <code>Array(s.utf8)</code> or <code>Array(s)</code>, never <code>String.Index</code> arithmetic.",
    },
}


PROBLEMS = [
# ───────────────────────── Merge Sorted Array
{
 "id": "merge-sorted-array", "lc": 88, "title": "Merge Sorted Array", "diff": "Easy",
 "tags": ["Merge", "Fill from the back"], "tech": "Three pointers from the end",
 "problem": ["<code>nums1</code> holds m sorted values followed by n empty slots (zeros); <code>nums2</code> holds n sorted values. Merge nums2 into nums1 <b>in place</b> so nums1 ends up sorted.",
             "Like merging two sorted queues into a row of seats: start filling the <b>last</b> seat with the tallest person, so nobody already seated gets bumped."],
 "bullets": ["0 ≤ m, n ≤ 200; nums1.count = m + n.", "Follow-up: O(m + n) time."],
 "example": "nums1 = [1, 2, 3, 0, 0, 0], m = 3\nnums2 = [2, 5, 6],          n = 3\nnums1 → [1, 2, 2, 3, 5, 6]",
 "example_note": "The trailing zeros are just space, not values.",
 "approaches": [
  {"title": "Copy in, then sort", "time": "O((m + n) log(m + n))", "space": "O(m + n)",
   "intuition": "put nums2 into the empty slots and sort the whole array.",
   "steps": ["nums1 = first m values + nums2.", "Sort."],
   "note": "Ignores that both inputs are already sorted.",
   "code": """func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    nums1 = Array(nums1[..<m]) + nums2
    nums1.sort()
}"""},
  {"title": "Merge forward from a copy", "time": "O(m + n)", "space": "O(m)",
   "intuition": "copy nums1's real values aside, then do the classic merge into nums1 from the front.",
   "steps": ["<code>a</code> = copy of the first m values.", "Take the smaller front of a or nums2 into nums1[k]."],
   "note": "Linear, but needs the copy: writing forward would overwrite unread values.",
   "code": """func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    let a = Array(nums1[..<m])
    var i = 0, j = 0
    for k in 0..<(m + n) {
        if j == n || (i < m && a[i] <= nums2[j]) {
            nums1[k] = a[i]; i += 1
        } else {
            nums1[k] = nums2[j]; j += 1
        }
    }
}"""},
  {"title": "Merge backward into the free space", "time": "O(m + n)", "space": "O(1)",
   "intuition": "the free slots are at the <b>end</b>. Fill from the back with the larger of the two last values; the write position never overtakes an unread value of nums1.",
   "steps": ["i = m − 1, j = n − 1, k = m + n − 1.", "Larger of nums1[i], nums2[j] goes to k.", "Stop when nums2 is used up."],
   "note": "Leftover nums1 values are already in place.",
   "code": """func merge(_ nums1: inout [Int], _ m: Int,
           _ nums2: [Int], _ n: Int) {
    var i = m - 1, j = n - 1, k = m + n - 1
    while j >= 0 {
        if i >= 0 && nums1[i] > nums2[j] {
            nums1[k] = nums1[i]; i -= 1
        } else {
            nums1[k] = nums2[j]; j -= 1
        }
        k -= 1
    }
}""",
   "why": "<b>Why the loop stops at j &lt; 0:</b> once nums2 is placed, the remaining nums1[0…i] are already sorted and already where they belong. <b>Why it's safe:</b> k − i = j + 1 ≥ 1 while nums2 has values left, so k is always ahead of i."},
 ],
 "dry": {"intro": "the example · approach 3",
  "headers": ["k", "nums1[i]", "nums2[j]", "Placed", "nums1 after"],
  "rows": [["5","3","6","6","[1, 2, 3, 0, 0, 6]"],["4","3","5","5","[1, 2, 3, 0, 5, 6]"],["3","3","2","3","[1, 2, 3, 3, 5, 6]"],["2","2","2","2 (from nums2)","[1, 2, 2, 3, 5, 6] ✓"]],
  "hit": 3, "mono": [4], "note": "On a tie nums2's value goes first; j becomes −1 and the loop stops."},
 "side": [["Copy + sort", "O((m+n) log)", "O(m + n)", "Opening answer"],
          ["Forward merge", "O(m + n)", "O(m)", "Classic merge"],
          ["Backward merge", "O(m + n)", "O(1)", "Default answer"]],
 "trigger": "Merge into an array that has <b>free space at the end</b> → fill from the back, largest first.",
 "edges": "m = 0 (copy nums2 in) · n = 0 (nothing to do) · equal values · all of nums2 smaller than nums1.",
 "related": "#21 Merge Two Sorted Lists · #977 Squares of a Sorted Array · #1213 Intersection of Three Sorted Arrays",
 "recall": "i = m − 1, j = n − 1, k = end. While j ≥ 0: put the larger of nums1[i], nums2[j] at k. O(m + n), O(1).",
},
# ───────────────────────── Merge Strings Alternately
{
 "id": "merge-strings-alternately", "lc": 1768, "title": "Merge Strings Alternately", "diff": "Easy",
 "tags": ["Two sequences", "Leftover tail"], "tech": "Alternate, then append the rest",
 "problem": ["Merge two strings by taking letters <b>alternately</b>, starting with word1. When one runs out, append the rest of the other.",
             "Like shuffling two decks by dropping one card from each in turn; the bigger deck's extra cards go on top at the end."],
 "bullets": ["1 ≤ lengths ≤ 100; lowercase letters."],
 "example": "\"abc\",  \"pqr\"   → \"apbqcr\"\n\"ab\",   \"pqrs\"  → \"apbqrs\"\n\"abcd\", \"pq\"    → \"apbqcd\"",
 "example_note": "The longer word's tail is appended unchanged.",
 "approaches": [
  {"tier": "Direct", "title": "One index over both words", "time": "O(m + n)", "space": "O(m + n)",
   "intuition": "walk i from 0 while either word still has a letter at i; take word1[i] then word2[i] when they exist.",
   "steps": ["Loop while <code>i &lt; a.count || i &lt; b.count</code>.", "Append the letters that exist at i."],
   "note": "No special case for the tail.",
   "code": """func mergeAlternately(_ word1: String,
                      _ word2: String) -> String {
    let a = Array(word1), b = Array(word2)
    var out = "", i = 0
    out.reserveCapacity(a.count + b.count)
    while i < a.count || i < b.count {
        if i < a.count { out.append(a[i]) }
        if i < b.count { out.append(b[i]) }
        i += 1
    }
    return out
}"""},
  {"tier": "Idiomatic", "title": "zip, then the leftover tail", "time": "O(m + n)", "space": "O(m + n)",
   "intuition": "<code>zip</code> pairs letters until the shorter word ends. Only one of the two <code>dropFirst</code> calls can leave anything.",
   "steps": ["Append each zipped pair.", "Append word1 after word2.count letters, and vice versa."],
   "note": "No index arithmetic at all.",
   "code": """func mergeAlternately(_ word1: String,
                      _ word2: String) -> String {
    var out = ""
    for (x, y) in zip(word1, word2) {
        out.append(x)
        out.append(y)
    }
    out += word1.dropFirst(word2.count)  // one of these
    out += word2.dropFirst(word1.count)  // is empty
    return out
}""",
   "why": "<b>Swift detail:</b> <code>String.count</code> is O(n) because it counts Characters, and <code>dropFirst(k)</code> walks k Characters. Both are fine here since each is used once."},
 ],
 "dry": {"intro": "word1 = <code>\"ab\"</code>, word2 = <code>\"pqrs\"</code> · approach 1",
  "headers": ["i", "a[i]", "b[i]", "out"],
  "rows": [["0","a","p","ap"],["1","b","q","apbq"],["2","—","r","apbqr"],["3","—","s","apbqrs ✓"]],
  "hit": 3, "mono": [3], "note": "From i = 2 only word2 still has letters."},
 "side": [["One index", "O(m + n)", "O(m + n)", "Any language"],
          ["zip + tail", "O(m + n)", "O(m + n)", "Idiomatic Swift"]],
 "trigger": "Interleave two sequences → one pointer per sequence (or zip), then <b>append the leftover tail</b>.",
 "edges": "Equal lengths (no tail) · one word of length 1 · very different lengths.",
 "related": "#88 Merge Sorted Array · #281 Zigzag Iterator · #1669 Merge In Between Linked Lists",
 "recall": "zip the two words, append each pair, then append word1.dropFirst(word2.count) and word2.dropFirst(word1.count). O(m + n).",
},
# ───────────────────────── Squares of a Sorted Array
{
 "id": "squares-sorted", "lc": 977, "title": "Squares of a Sorted Array", "diff": "Easy",
 "tags": ["Opposite ends", "Fill from the back"], "tech": "Largest square is at an end",
 "problem": ["Given a sorted array (with negatives), return the <b>squares</b> of its values, also sorted, in O(n).",
             "Like a seesaw: the heaviest squares sit at the two ends, so keep taking the heavier end and placing it at the back."],
 "bullets": ["1 ≤ n ≤ 10⁴; −10⁴ ≤ nums[i] ≤ 10⁴; sorted non-decreasing."],
 "example": "Input:  [-4, -1, 0, 3, 10]\nOutput: [0, 1, 9, 16, 100]\n\nInput:  [-7, -3, 2, 3, 11]\nOutput: [4, 9, 9, 49, 121]",
 "example_note": "Squaring flips the order of the negatives.",
 "approaches": [
  {"title": "Square, then sort", "time": "O(n log n)", "space": "O(n)",
   "intuition": "square everything and sort the result.",
   "steps": ["<code>map { $0 * $0 }</code>.", "Sort."],
   "note": "Ignores that the input is sorted.",
   "code": """func sortedSquares(_ nums: [Int]) -> [Int] {
    nums.map { $0 * $0 }.sorted()
}"""},
  {"title": "Split at zero, merge outward", "time": "O(n)", "space": "O(n)",
   "intuition": "negatives squared are sorted in <b>reverse</b>, non-negatives in order. Start at the boundary and merge the two runs outward, smallest first.",
   "steps": ["j = first index with nums[j] ≥ 0; i = j − 1.", "Append the smaller square of nums[i], nums[j]; move that pointer outward."],
   "note": "Needs to find the split point first.",
   "code": """func sortedSquares(_ nums: [Int]) -> [Int] {
    let n = nums.count
    var j = nums.firstIndex { $0 >= 0 } ?? n
    var i = j - 1
    var out: [Int] = []
    out.reserveCapacity(n)
    while i >= 0 || j < n {
        if j == n || (i >= 0 && -nums[i] < nums[j]) {
            out.append(nums[i] * nums[i]); i -= 1
        } else {
            out.append(nums[j] * nums[j]); j += 1
        }
    }
    return out
}"""},
  {"title": "Two ends, fill from the back", "time": "O(n)", "space": "O(n)",
   "intuition": "the largest square is always at one of the two ends. Compare |nums[l]| and |nums[r]|, write the bigger square at the back, and move that pointer inward.",
   "steps": ["l = 0, r = n − 1, k from n − 1 down to 0.", "Bigger absolute value → out[k]; move that end."],
   "note": "No split point; the same loop handles all-negative or all-positive input.",
   "code": """func sortedSquares(_ nums: [Int]) -> [Int] {
    var out = [Int](repeating: 0, count: nums.count)
    var l = 0, r = nums.count - 1
    for k in stride(from: nums.count - 1, through: 0, by: -1) {
        if abs(nums[l]) > abs(nums[r]) {
            out[k] = nums[l] * nums[l]; l += 1
        } else {
            out[k] = nums[r] * nums[r]; r -= 1
        }
    }
    return out
}""",
   "why": "<b>Why from the back?</b> The smallest square can be anywhere in the middle, but the largest is always at an end. Fill the position you can be sure about."},
 ],
 "dry": {"intro": "nums = <code>[-4, -1, 0, 3, 10]</code> · approach 3",
  "headers": ["k", "nums[l]", "nums[r]", "Written", "out"],
  "rows": [["4","−4","10","100 (r)","[_, _, _, _, 100]"],["3","−4","3","16 (l)","[_, _, _, 16, 100]"],["2","−1","3","9 (r)","[_, _, 9, 16, 100]"],["1","−1","0","1 (l)","[_, 1, 9, 16, 100]"],["0","0","0","0","[0, 1, 9, 16, 100] ✓"]],
  "hit": 4, "mono": [4], "note": "Each step fixes one position, largest first."},
 "side": [["Square + sort", "O(n log n)", "O(n)", "Opening answer"],
          ["Split + merge outward", "O(n)", "O(n)", "Merge thinking"],
          ["Two ends, from the back", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Sorted input whose <b>extremes</b> map to the largest outputs → two pointers at the ends, fill the result from the back.",
 "edges": "All negative · all non-negative · single element · duplicates like [−3, 3].",
 "related": "#88 Merge Sorted Array · #360 Sort Transformed Array · #658 Find K Closest Elements",
 "recall": "l = 0, r = n − 1; for k from the back: bigger |value| → out[k] = its square, move that end. O(n).",
},
# ───────────────────────── Two Sum
{
 "id": "two-sum", "lc": 1, "title": "Two Sum", "diff": "Easy",
 "tags": ["Complement", "Hash map"], "tech": "Look up target − x",
 "problem": ["Return the <b>indices</b> of the two numbers that add up to <code>target</code>. Exactly one answer exists; you can't use the same element twice.",
             "Like finding a dance partner by height: each person asks \"is someone of height target − mine already here?\""],
 "bullets": ["2 ≤ n ≤ 10⁴; values and target in ±10⁹.", "The input is <b>not</b> sorted."],
 "example": "nums = [2, 7, 11, 15], target = 9\n→ [0, 1]\n\nnums = [3, 2, 4], target = 6\n→ [1, 2]",
 "example_note": "In the second case 3 + 3 isn't allowed: there's only one 3.",
 "approaches": [
  {"title": "Try every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "check all i &lt; j.",
   "steps": ["Two loops; sum equals target → return."],
   "note": "5 × 10⁷ checks at the limit.",
   "code": """func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    for i in nums.indices {
        for j in (i + 1)..<nums.count
        where nums[i] + nums[j] == target {
            return [i, j]
        }
    }
    return []
}"""},
  {"title": "Sort the indices, then two pointers", "time": "O(n log n)", "space": "O(n)",
   "intuition": "sorting values would lose the original indices, so sort the <b>indices</b> by value. Then walk inward from both ends.",
   "steps": ["<code>idx</code> = indices sorted by value.", "Sum too small → l += 1; too big → r −= 1."],
   "note": "Shows the two-pointer idea on unsorted input.",
   "code": """func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    let idx = nums.indices.sorted { nums[$0] < nums[$1] }
    var l = 0, r = idx.count - 1
    while l < r {
        let sum = nums[idx[l]] + nums[idx[r]]
        if sum == target { return [idx[l], idx[r]] }
        if sum < target { l += 1 } else { r -= 1 }
    }
    return []
}"""},
  {"title": "Hash map of seen values", "time": "O(n)", "space": "O(n)",
   "intuition": "for each x, the partner must be target − x. Check whether it's been seen; if not, record x with its index.",
   "steps": ["<code>seen[target - x]</code> exists → return both indices.", "Else <code>seen[x] = i</code>."],
   "note": "Checking before inserting stops x from pairing with itself.",
   "code": """func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
    var seen: [Int: Int] = [:]  // value → index
    for (i, x) in nums.enumerated() {
        if let j = seen[target - x] { return [j, i] }
        seen[x] = i
    }
    return []
}""",
   "why": "<b>When to prefer two pointers:</b> if the input is already sorted (Two Sum II) or memory is tight, two pointers give O(n) time with O(1) space."},
 ],
 "dry": {"intro": "nums = <code>[3, 2, 4]</code>, target = 6 · approach 3",
  "headers": ["i", "x", "Need", "In seen?", "seen after"],
  "rows": [["0","3","3","no (not yet)","{3: 0}"],["1","2","4","no","{3: 0, 2: 1}"],["2","4","2","yes, index 1","→ [1, 2] ✓"]],
  "hit": 2, "mono": [4], "note": "At i = 0, 3 needs 3, but 3 isn't in seen yet, so it can't pair with itself."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer"],
          ["Sorted indices + 2 ptrs", "O(n log n)", "O(n)", "Bridge to Two Sum II"],
          ["Hash map", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Pair with a given sum, unsorted → <b>hash the complement</b>. Sorted → two pointers.",
 "edges": "Duplicates (3 + 3 with two 3s works) · negative values · the answer uses the last element.",
 "related": "#167 Two Sum II · #15 3Sum · #653 Two Sum IV - Input is a BST",
 "recall": "For each x: if seen[target − x] exists return it; else seen[x] = i. O(n).",
},
# ───────────────────────── Backspace String Compare
{
 "id": "backspace-compare", "lc": 844, "title": "Backspace String Compare", "diff": "Easy",
 "tags": ["From the back", "Skip counter"], "tech": "Walk backwards, count backspaces",
 "problem": ["<code>#</code> means backspace. Are <code>s</code> and <code>t</code> equal after typing both into empty text editors? Backspace on empty text does nothing.",
             "Like reading a typed message from the end: every # you see tells you to ignore one more letter to its left."],
 "bullets": ["1 ≤ lengths ≤ 200; lowercase letters and '#'.", "Follow-up: O(n) time and O(1) space."],
 "example": "\"ab#c\", \"ad#c\" → true   (both \"ac\")\n\"ab##\", \"c#d#\" → true   (both \"\")\n\"a#c\",  \"b\"    → false",
 "example_note": "Extra backspaces on empty text are ignored.",
 "approaches": [
  {"title": "Delete letters one by one", "time": "O(n²)", "space": "O(n)",
   "intuition": "find each # and delete it along with the letter before it, until none are left.",
   "steps": ["Find the first #.", "Remove it and the character before it (if any).", "Compare the results."],
   "note": "Each removal shifts the array.",
   "code": """func backspaceCompare(_ s: String, _ t: String) -> Bool {
    typed(s) == typed(t)
}

private func typed(_ s: String) -> [Character] {
    var a = Array(s)
    while let k = a.firstIndex(of: "#") {
        a.remove(at: k)                    // the '#'
        if k > 0 { a.remove(at: k - 1) }  // the letter
    }
    return a
}"""},
  {"title": "Build each result with a stack", "time": "O(m + n)", "space": "O(m + n)",
   "intuition": "type each string into a stack: letters push, # pops.",
   "steps": ["Letter → append.", "# → removeLast if not empty.", "Compare stacks."],
   "note": "Clear and linear, but stores both results.",
   "code": """func backspaceCompare(_ s: String, _ t: String) -> Bool {
    typed(s) == typed(t)
}

private func typed(_ s: String) -> [Character] {
    var stack: [Character] = []
    for ch in s {
        if ch != "#" { stack.append(ch) }
        else if !stack.isEmpty { stack.removeLast() }
    }
    return stack
}"""},
  {"title": "Two pointers from the end", "time": "O(m + n)", "space": "O(1)",
   "intuition": "read both strings backwards. A # can only delete letters to its left, so counting #s while moving left tells you which letters survive. Compare survivors one by one.",
   "steps": ["Move each pointer to its next surviving letter.", "One string done → equal only if both are.", "Letters differ → false."],
   "note": "Answers the follow-up.",
   "code": """func backspaceCompare(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    var i = a.count - 1, j = b.count - 1
    while true {
        i = nextKept(a, i)
        j = nextKept(b, j)
        if i < 0 || j < 0 { return i < 0 && j < 0 }
        if a[i] != b[j] { return false }
        i -= 1; j -= 1
    }
}

// The next index (moving left) whose letter survives.
private func nextKept(_ a: [UInt8], _ start: Int) -> Int {
    var k = start, skip = 0
    while k >= 0 {
        if a[k] == UInt8(ascii: "#") { skip += 1 }
        else if skip > 0 { skip -= 1 }
        else { break }
        k -= 1
    }
    return k
}""",
   "why": "<b>Why backwards?</b> Reading forwards, you can't know whether a letter survives until you've seen what comes after it. Reading backwards, every # you've seen applies to the letters you meet next."},
 ],
 "dry": {"intro": "s = <code>\"ab#c\"</code>, t = <code>\"ad#c\"</code> · approach 3",
  "headers": ["Step", "i in s", "j in t", "Compare"],
  "rows": [["1","3 → c","3 → c","equal"],["2","2 is #, skip b → 0 (a)","2 is #, skip d → 0 (a)","equal"],["3","−1","−1","both done → true ✓"]],
  "hit": 2, "note": "The # at index 2 deletes the letter at index 1 in both strings."},
 "side": [["Delete one by one", "O(n²)", "O(n)", "Simulates the story"],
          ["Stack", "O(m + n)", "O(m + n)", "Clear default"],
          ["Backwards, skip count", "O(m + n)", "O(1)", "The follow-up answer"]],
 "trigger": "An edit that affects what's <b>before</b> it (backspace, undo) → scan from the end with a skip counter.",
 "edges": "More #s than letters · strings that end in # · one string becomes empty and the other doesn't.",
 "related": "#1047 Remove All Adjacent Duplicates In String · #2390 Removing Stars From a String · #1598 Crawler Log Folder",
 "recall": "From the end, skip letters covered by #s (count them); compare survivors pairwise; both must run out together. O(1) space.",
},
# ───────────────────────── Valid Word Abbreviation
{
 "id": "valid-word-abbreviation", "lc": 408, "title": "Valid Word Abbreviation", "diff": "Easy",
 "tags": ["Two sequences", "Parse numbers"], "tech": "Numbers skip letters",
 "problem": ["An abbreviation replaces runs of letters with their length. Does <code>abbr</code> match <code>word</code>? Numbers can't have leading zeros, and \"0\" is invalid.",
             "Like a crossword clue \"i12iz4n\": the numbers are blank squares you skip, the letters must match exactly."],
 "bullets": ["1 ≤ |word| ≤ 20; 1 ≤ |abbr| ≤ 10.", "LeetCode Premium."],
 "example": "\"internationalization\", \"i12iz4n\" → true\n\"apple\", \"a2e\"  → false\n\"a\",     \"01\"   → false",
 "example_note": "a2e covers only 4 letters; apple has 5.",
 "approaches": [
  {"tier": "Expand", "title": "Expand the abbreviation, then compare", "time": "O(n + m)", "space": "O(L)",
   "intuition": "turn every number into that many wildcards, so \"a2e\" becomes \"a??e\". Then the lengths must match and every non-wildcard must equal the word's letter.",
   "steps": ["Digits build a number; a leading 0 → false.", "Before a letter, add num wildcards.", "Compare lengths, then letters."],
   "note": "L is the expanded length; \"a999999999\" would build a huge array.",
   "code": """func validWordAbbreviation(_ word: String,
                           _ abbr: String) -> Bool {
    var pattern: [Character] = []
    var num = 0
    for ch in abbr {
        if let d = ch.wholeNumberValue {
            if num == 0 && d == 0 { return false }  // leading 0
            num = num * 10 + d
        } else {
            pattern += Array(repeating: "?", count: num)
            pattern.append(ch)
            num = 0
        }
    }
    pattern += Array(repeating: "?", count: num)
    let w = Array(word)
    guard pattern.count == w.count else { return false }
    return zip(pattern, w).allSatisfy { $0 == "?" || $0 == $1 }
}"""},
  {"tier": "Optimal", "title": "Two pointers, skip by the number", "time": "O(n + m)", "space": "O(1)",
   "intuition": "walk word with i and abbr with j. A letter must match word[i]; a number moves i forward by that many letters.",
   "steps": ["Digit: reject a leading 0, read the whole number, i += num.", "Letter: must equal word[i]; advance both.", "Valid only if both end together."],
   "note": "Never builds anything.",
   "code": """func validWordAbbreviation(_ word: String,
                           _ abbr: String) -> Bool {
    let w = Array(word.utf8), a = Array(abbr.utf8)
    let digits = UInt8(ascii: "0")...UInt8(ascii: "9")
    var i = 0, j = 0
    while i < w.count && j < a.count {
        if digits.contains(a[j]) {
            if a[j] == UInt8(ascii: "0") { return false }
            var num = 0
            while j < a.count && digits.contains(a[j]) {
                num = num * 10 + Int(a[j] - UInt8(ascii: "0"))
                j += 1
            }
            i += num  // skip num letters
        } else {
            if w[i] != a[j] { return false }
            i += 1; j += 1
        }
    }
    return i == w.count && j == a.count
}""",
   "why": "<b>Why check both at the end?</b> A number can jump i past the end (\"a\" with \"2\"), or abbr can have letters left over. Only exact simultaneous ends mean a match."},
 ],
 "dry": {"intro": "word = <code>\"internationalization\"</code> (20 letters), abbr = <code>\"i12iz4n\"</code> · approach 2",
  "headers": ["abbr token", "Action", "i after"],
  "rows": [["i","matches word[0]","1"],["12","skip 12 letters","13"],["i","matches word[13]","14"],["z","matches word[14]","15"],["4","skip 4 letters","19"],["n","matches word[19]","20 = end ✓"]],
  "hit": 5, "note": "Both pointers end exactly at their lengths, so it's valid."},
 "side": [["Expand to a pattern", "O(n + m)", "O(L)", "Easy to reason about"],
          ["Two pointers", "O(n + m)", "O(1)", "Default answer"]],
 "trigger": "Compare a <b>compressed</b> form against the original → one pointer each; numbers jump the original's pointer.",
 "edges": "Leading zero (\"01\") or a bare \"0\" → false · a number jumping past the end · leftover letters in abbr · multi-digit numbers.",
 "related": "#527 Word Abbreviation · #320 Generalized Abbreviation · #443 String Compression",
 "recall": "i over word, j over abbr. Digit: reject leading 0, read number, i += num. Letter: must match. True only if both end together.",
},
# ───────────────────────── Count Binary Substrings
{
 "id": "count-binary-substrings", "lc": 696, "title": "Count Binary Substrings", "diff": "Easy",
 "tags": ["Runs", "Adjacent groups"], "tech": "min of adjacent run lengths",
 "problem": ["Count the substrings that have <b>equal numbers of 0s and 1s</b>, with all the 0s together and all the 1s together (like \"0011\" or \"10\"). Repeats at different positions count separately.",
             "Like pairing up two teams that stand next to each other in a line: two neighbouring groups of 3 and 5 can form 3 balanced pairs across their boundary."],
 "bullets": ["1 ≤ n ≤ 10⁵; only '0' and '1'."],
 "example": "Input:  \"00110011\" → 6\n  0011, 01, 1100, 10, 0011, 01\nInput:  \"10101\"    → 4",
 "example_note": "\"00110011\" as a whole doesn't count: the 0s aren't together.",
 "approaches": [
  {"title": "One candidate per start", "time": "O(n²)", "space": "O(n)",
   "intuition": "from each start i, the only possible substring is: the rest of i's run, then the same number of the other digit right after.",
   "steps": ["first = length of the run from i.", "Count up to <code>first</code> opposite digits after it.", "Equal → one more substring."],
   "note": "A long run is rescanned from every position inside it.",
   "code": """func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var count = 0
    for i in a.indices {
        var first = 0, second = 0, j = i
        while j < a.count && a[j] == a[i] { first += 1; j += 1 }
        while j < a.count && a[j] != a[i] && second < first {
            second += 1; j += 1
        }
        if second == first { count += 1 }
    }
    return count
}"""},
  {"title": "Run lengths, then pair neighbours", "time": "O(n)", "space": "O(n)",
   "intuition": "collapse the string into run lengths: \"00110011\" → [2, 2, 2, 2]. Two neighbouring runs of lengths x and y give exactly min(x, y) valid substrings.",
   "steps": ["Build the run lengths.", "Sum min(groups[i − 1], groups[i])."],
   "note": "Makes the counting rule visible.",
   "code": """func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var groups = [1]
    for i in a.indices.dropFirst() {
        if a[i] == a[i - 1] { groups[groups.count - 1] += 1 }
        else { groups.append(1) }
    }
    return zip(groups, groups.dropFirst())
        .reduce(0) { $0 + min($1.0, $1.1) }
}"""},
  {"title": "Only the last two runs", "time": "O(n)", "space": "O(1)",
   "intuition": "the sum only ever needs the previous run and the current run. When the digit changes, add min(prev, cur) and shift.",
   "steps": ["Same digit → cur += 1.", "Change → total += min(prev, cur); prev = cur; cur = 1.", "Add the last pair at the end."],
   "note": "Constant space.",
   "code": """func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var prev = 0, cur = 1, total = 0
    for i in a.indices.dropFirst() {
        if a[i] == a[i - 1] {
            cur += 1
        } else {
            total += min(prev, cur)  // across the last boundary
            prev = cur
            cur = 1
        }
    }
    return total + min(prev, cur)
}""",
   "why": "<b>Why min(x, y)?</b> Around a boundary between runs of x and y, a valid substring takes k from each side for k = 1 … min(x, y). Every valid substring straddles exactly one boundary, so nothing is counted twice."},
 ],
 "dry": {"intro": "s = <code>\"00110011\"</code> · approach 3",
  "headers": ["i", "Digit", "Change?", "prev", "cur", "total"],
  "rows": [["1","0","no","0","2","0"],["2","1","yes, + min(0, 2)","2","1","0"],["4","0","yes, + min(2, 2)","2","1","2"],["6","1","yes, + min(2, 2)","2","1","4"],["end","—","+ min(2, 2)","2","2","6 ✓"]],
  "hit": 4, "note": "Rows where only cur grows (i = 3, 5, 7) are left out."},
 "side": [["One candidate per start", "O(n²)", "O(n)", "Opening answer"],
          ["Run lengths", "O(n)", "O(n)", "Shows the rule"],
          ["Last two runs", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Count substrings defined by <b>runs</b> of equal characters → compress into run lengths; neighbouring runs combine.",
 "edges": "A single run (\"0000\") → 0 · alternating digits → n − 1 · n = 1 → 0.",
 "related": "#1759 Count Number of Homogenous Substrings · #1869 Longer Contiguous Segments of Ones than Zeros · #2414 Length of the Longest Alphabetical Continuous Substring",
 "recall": "Track prev and cur run lengths; at each digit change add min(prev, cur); add the final min at the end. O(n), O(1).",
},
# ───────────────────────── Two Sum II
{
 "id": "two-sum-ii", "lc": 167, "title": "Two Sum II - Input Array Is Sorted", "diff": "Medium",
 "tags": ["Opposite ends", "Sorted"], "tech": "Too small → left++, too big → right−−",
 "problem": ["<code>numbers</code> is sorted. Return the <b>1-based</b> indices of the two numbers that add up to <code>target</code>, using only O(1) extra space.",
             "Like balancing a scale with one weight from each end of a sorted shelf: too light, swap the left weight for a heavier one; too heavy, swap the right for a lighter one."],
 "bullets": ["2 ≤ n ≤ 3 × 10⁴; exactly one answer.", "Return [index1, index2] with index1 &lt; index2."],
 "example": "numbers = [2, 7, 11, 15], target = 9\n→ [1, 2]\n\nnumbers = [-1, 0], target = -1\n→ [1, 2]",
 "example_note": "2 + 7 = 9; indices are 1-based.",
 "approaches": [
  {"title": "Try every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "check all i &lt; j.",
   "steps": ["Two loops; sum equals target → return 1-based indices."],
   "note": "Ignores the sorting.",
   "code": """func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    for i in numbers.indices {
        for j in (i + 1)..<numbers.count
        where numbers[i] + numbers[j] == target {
            return [i + 1, j + 1]
        }
    }
    return []
}"""},
  {"title": "Binary search for the complement", "time": "O(n log n)", "space": "O(1)",
   "intuition": "for each i, binary search the rest of the array for target − numbers[i].",
   "steps": ["need = target − numbers[i].", "Binary search in i + 1 … n − 1."],
   "note": "Uses the sorting, but only half as well as it could.",
   "code": """func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    for i in numbers.indices {
        let need = target - numbers[i]
        var lo = i + 1, hi = numbers.count - 1
        while lo <= hi {
            let mid = (lo + hi) / 2
            if numbers[mid] == need { return [i + 1, mid + 1] }
            if numbers[mid] < need { lo = mid + 1 }
            else { hi = mid - 1 }
        }
    }
    return []
}"""},
  {"title": "Two pointers from both ends", "time": "O(n)", "space": "O(1)",
   "intuition": "start with the smallest and largest. Too small → the left value can't work with anything (r is its biggest partner), so move l. Too big → move r.",
   "steps": ["l = 0, r = n − 1.", "Sum &lt; target → l += 1; &gt; target → r −= 1; equal → done."],
   "note": "Each step discards a whole value.",
   "code": """func twoSum(_ numbers: [Int], _ target: Int) -> [Int] {
    var l = 0, r = numbers.count - 1
    while l < r {
        let sum = numbers[l] + numbers[r]
        if sum == target { return [l + 1, r + 1] }
        if sum < target { l += 1 } else { r -= 1 }
    }
    return []
}""",
   "why": "<b>Why nothing is skipped:</b> if numbers[l] + numbers[r] &lt; target, then numbers[l] + numbers[k] &lt; target for every k ≤ r. So l pairs with nothing left and can be dropped. The \"too big\" case is the mirror image."},
 ],
 "dry": {"intro": "numbers = <code>[2, 7, 11, 15]</code>, target = 9 · approach 3",
  "headers": ["l", "r", "Sum", "Action"],
  "rows": [["0","3","2 + 15 = 17","too big → r −= 1"],["0","2","2 + 11 = 13","too big → r −= 1"],["0","1","2 + 7 = 9","→ [1, 2] ✓"]],
  "hit": 2, "note": "15 and 11 were each ruled out with a single comparison."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer"],
          ["Binary search", "O(n log n)", "O(1)", "Halfway there"],
          ["Two pointers", "O(n)", "O(1)", "Default answer"]],
 "trigger": "<b>Sorted</b> array, pair with a target sum → two pointers from both ends.",
 "edges": "1-based output · negative values · duplicates like [3, 3] with target 6 · answer at the two ends.",
 "related": "#1 Two Sum · #15 3Sum · #16 3Sum Closest · #923 3Sum With Multiplicity",
 "recall": "l = 0, r = n − 1; sum < target → l++, sum > target → r−−; equal → [l + 1, r + 1]. O(n), O(1).",
},
# ───────────────────────── Container With Most Water
{
 "id": "container-most-water", "lc": 11, "title": "Container With Most Water", "diff": "Medium",
 "tags": ["Opposite ends", "Move the shorter"], "tech": "Move the shorter wall",
 "problem": ["Vertical lines stand at each index with heights <code>height[i]</code>. Pick two lines that, with the x-axis, hold the <b>most water</b>: width × the shorter height.",
             "Like holding a tarp between two poles: the shorter pole decides the height, so the only hope of doing better is to replace the shorter pole."],
 "bullets": ["2 ≤ n ≤ 10⁵; 0 ≤ height[i] ≤ 10⁴."],
 "example": "Input:  [1, 8, 6, 2, 5, 4, 8, 3, 7]\nOutput: 49   (lines 1 and 8: 7 × 7)\n\nInput:  [1, 1]\nOutput: 1",
 "example_note": "Width 7 (index 8 − 1) times min(8, 7) = 7.",
 "approaches": [
  {"tier": "Brute force", "title": "Every pair of lines", "time": "O(n²)", "space": "O(1)",
   "intuition": "compute the area for every i &lt; j and keep the largest.",
   "steps": ["Area = min(h[i], h[j]) × (j − i).", "Track the maximum."],
   "note": "5 × 10⁹ pairs at the limit.",
   "code": """func maxArea(_ height: [Int]) -> Int {
    var best = 0
    for i in height.indices {
        for j in (i + 1)..<height.count {
            let area = min(height[i], height[j]) * (j - i)
            best = max(best, area)
        }
    }
    return best
}"""},
  {"tier": "Optimal", "title": "Two pointers, move the shorter line", "time": "O(n)", "space": "O(1)",
   "intuition": "start with the widest container. Every other container is narrower, so it can only win with a taller short side. Moving the taller line can't raise the minimum; moving the shorter one might.",
   "steps": ["l = 0, r = n − 1; record the area.", "Move whichever line is shorter.", "Stop when they meet."],
   "note": "n − 1 steps in total.",
   "code": """func maxArea(_ height: [Int]) -> Int {
    var l = 0, r = height.count - 1, best = 0
    while l < r {
        let area = min(height[l], height[r]) * (r - l)
        best = max(best, area)
        if height[l] < height[r] { l += 1 } else { r -= 1 }
    }
    return best
}""",
   "why": "<b>Why discarding the shorter line is safe:</b> say height[l] ≤ height[r]. Any container using l with another line inside is narrower and still capped at height[l], so it's no bigger than the one just measured. l can never do better, so drop it."},
 ],
 "dry": {"intro": "height = <code>[1, 8, 6, 2, 5, 4, 8, 3, 7]</code>",
  "headers": ["l", "r", "Heights", "Area", "Best", "Move"],
  "rows": [["0","8","1, 7","1 × 8 = 8","8","l (shorter)"],["1","8","8, 7","7 × 7 = 49","49","r"],["1","7","8, 3","3 × 6 = 18","49","r"],["1","6","8, 8","8 × 5 = 40","49","r (tie)"],["1","5 … 2","8, 4 / 5 / 2 / 6","≤ 16","49 ✓","r each time"]],
  "hit": 4, "note": "8 checks instead of 36; the answer is found on the second."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer"],
          ["Two pointers", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Maximise something limited by the <b>smaller of two ends</b> times their distance → start wide, move the limiting end.",
 "edges": "Ties (move either one) · all heights equal → widest pair · zero heights · only two lines.",
 "related": "#42 Trapping Rain Water · #84 Largest Rectangle in Histogram · #2realised placeholder",
 "recall": "l = 0, r = n − 1; area = min × width; move the shorter line. O(n), O(1).",
},
# ───────────────────────── 3Sum
{
 "id": "3sum", "lc": 15, "title": "3Sum", "diff": "Medium",
 "tags": ["Sort + two pointers", "Skip duplicates"], "tech": "Fix one, two-pointer the rest",
 "problem": ["Return all <b>unique</b> triplets [a, b, c] from nums with a + b + c = 0. Triplets must not repeat, even if values do.",
             "Like picking three friends whose debts cancel out: fix the first person, then search the sorted rest for a pair that balances them."],
 "bullets": ["3 ≤ n ≤ 3000; −10⁵ ≤ nums[i] ≤ 10⁵."],
 "example": "Input:  [-1, 0, 1, 2, -1, -4]\nOutput: [[-1, -1, 2], [-1, 0, 1]]\n\nInput:  [0, 0, 0]\nOutput: [[0, 0, 0]]",
 "example_note": "[-1, 0, 1] appears once even though there are two −1s.",
 "approaches": [
  {"title": "Every triple + a Set", "time": "O(n³)", "space": "O(k)",
   "intuition": "check every i &lt; j &lt; k; store each match sorted in a Set to remove repeats.",
   "steps": ["Three loops.", "Sum 0 → insert the sorted triple."],
   "note": "4.5 × 10⁹ triples at the limit.",
   "code": """func threeSum(_ nums: [Int]) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for i in 0..<n {
        for j in (i + 1)..<n {
            for k in (j + 1)..<n
            where nums[i] + nums[j] + nums[k] == 0 {
                found.insert([nums[i], nums[j], nums[k]].sorted())
            }
        }
    }
    return Array(found)
}"""},
  {"title": "Fix one, hash the third", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each i, it's Two Sum on the rest with target −nums[i]: keep a Set of values seen after i.",
   "steps": ["For j &gt; i: need = −nums[i] − nums[j].", "need seen → record the sorted triple.", "Add nums[j] to seen."],
   "note": "Quadratic, but still needs the Set to remove repeats.",
   "code": """func threeSum(_ nums: [Int]) -> [[Int]] {
    var found = Set<[Int]>()
    for i in nums.indices {
        var seen = Set<Int>()
        for j in (i + 1)..<nums.count {
            let need = -nums[i] - nums[j]
            if seen.contains(need) {
                found.insert([nums[i], nums[j], need].sorted())
            }
            seen.insert(nums[j])
        }
    }
    return Array(found)
}"""},
  {"title": "Sort, fix one, two pointers", "time": "O(n²)", "space": "O(1) extra",
   "intuition": "sort. For each a[i], find pairs summing to −a[i] with two pointers. Skipping equal neighbours removes duplicates without any Set.",
   "steps": ["a[i] &gt; 0 → stop: the rest are all positive.", "Skip a[i] equal to a[i − 1].", "Two pointers on i + 1 … n − 1; after a match, skip repeated a[l]."],
   "note": "The answer interviewers expect.",
   "code": """func threeSum(_ nums: [Int]) -> [[Int]] {
    let a = nums.sorted()
    var result: [[Int]] = []
    for i in a.indices {
        if a[i] > 0 { break }  // no way back to 0
        if i > 0 && a[i] == a[i - 1] { continue }  // repeat
        var l = i + 1, r = a.count - 1
        while l < r {
            let sum = a[i] + a[l] + a[r]
            if sum < 0 { l += 1 }
            else if sum > 0 { r -= 1 }
            else {
                result.append([a[i], a[l], a[r]])
                l += 1; r -= 1
                while l < r && a[l] == a[l - 1] { l += 1 }
            }
        }
    }
    return result
}""",
   "why": "<b>Why skip only a[l]?</b> After a match, a[l] changes; if it changed, r must change too for the sum to hold, and the r loop takes care of that naturally. Skipping repeated first values (a[i]) stops whole duplicate rounds."},
 ],
 "dry": {"intro": "sorted a = <code>[-4, -1, -1, 0, 1, 2]</code> · approach 3",
  "headers": ["a[i]", "l, r", "Sum", "Action"],
  "rows": [["−4","−1, 2","−3","l += 1 (repeats until l = r)"],["−1","−1, 2","0","record [−1, −1, 2]; move both"],["−1","0, 1","0","record [−1, 0, 1]"],["−1 (again)","—","—","skip: same first value"],["0","1, 2","3","r −= 1; l meets r → done ✓"]],
  "hit": 4, "note": "Two triplets, each found once."},
 "side": [["Every triple + Set", "O(n³)", "O(k)", "Opening answer"],
          ["Fix one + hash", "O(n²)", "O(n)", "Two Sum reuse"],
          ["Sort + two pointers", "O(n²)", "O(1)", "Default answer"]],
 "trigger": "k numbers summing to a target, <b>unique</b> results → sort, fix the first k − 2, two-pointer the last two, skip equal neighbours.",
 "edges": "All zeros → one triplet · no answer → [] · many duplicates · all positive → stop at once.",
 "related": "#1 Two Sum · #16 3Sum Closest · #18 4Sum · #259 3Sum Smaller",
 "recall": "Sort; for each new a[i] ≤ 0: two pointers on the rest for −a[i]; after a hit move both and skip repeated a[l]. O(n²).",
},
# ───────────────────────── 4Sum
{
 "id": "4sum", "lc": 18, "title": "4Sum", "diff": "Medium",
 "tags": ["Sort + two pointers", "k-Sum"], "tech": "Fix two, two-pointer the rest",
 "problem": ["Return all <b>unique</b> quadruplets [a, b, c, d] from nums with a + b + c + d = target.",
             "3Sum with one more friend: fix two people, then two pointers find the remaining pair."],
 "bullets": ["1 ≤ n ≤ 200; values and target in ±10⁹."],
 "example": "nums = [1, 0, -1, 0, -2, 2], target = 0\n→ [[-2, -1, 1, 2], [-2, 0, 0, 2],\n   [-1, 0, 0, 1]]\n\nnums = [2, 2, 2, 2, 2], target = 8\n→ [[2, 2, 2, 2]]",
 "example_note": "Each quadruplet appears once, in any order.",
 "approaches": [
  {"title": "Every quadruple + a Set", "time": "O(n⁴)", "space": "O(k)",
   "intuition": "check every i &lt; j &lt; k &lt; l; insert matches sorted into a Set.",
   "steps": ["Four loops.", "Sum equals target → insert the sorted quad."],
   "note": "6.5 × 10⁷ quads at n = 200: slow but feasible.",
   "code": """func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for a in 0..<n {
        for b in (a + 1)..<n {
            for c in (b + 1)..<n {
                for d in (c + 1)..<n {
                    let q = [nums[a], nums[b], nums[c], nums[d]]
                    if q.reduce(0, +) == target {
                        found.insert(q.sorted())
                    }
                }
            }
        }
    }
    return Array(found)
}"""},
  {"title": "Fix two, hash the fourth", "time": "O(n³)", "space": "O(n)",
   "intuition": "fix i and j, then it's Two Sum on the rest: a Set of values seen between j and k.",
   "steps": ["need = target − nums[i] − nums[j] − nums[k].", "need seen → insert the sorted quad.", "Add nums[k] to seen."],
   "note": "Still needs the Set to remove repeats.",
   "code": """func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let n = nums.count
    var found = Set<[Int]>()
    for i in 0..<n {
        for j in (i + 1)..<n {
            var seen = Set<Int>()
            for k in (j + 1)..<n {
                let need = target - nums[i] - nums[j] - nums[k]
                if seen.contains(need) {
                    let q = [nums[i], nums[j], nums[k], need]
                    found.insert(q.sorted())
                }
                seen.insert(nums[k])
            }
        }
    }
    return Array(found)
}"""},
  {"title": "Sort, fix two, two pointers", "time": "O(n³)", "space": "O(1) extra",
   "intuition": "3Sum with one more fixed index. Skip equal neighbours for i, j and l, so each quadruplet is produced exactly once.",
   "steps": ["Sort.", "Skip repeated a[i] and a[j].", "Two pointers on j + 1 … n − 1 for the remaining pair."],
   "note": "No Set needed.",
   "code": """func fourSum(_ nums: [Int], _ target: Int) -> [[Int]] {
    let a = nums.sorted(), n = a.count
    var result: [[Int]] = []
    for i in 0..<n {
        if i > 0 && a[i] == a[i - 1] { continue }
        for j in (i + 1)..<n {
            if j > i + 1 && a[j] == a[j - 1] { continue }
            var l = j + 1, r = n - 1
            while l < r {
                let sum = a[i] + a[j] + a[l] + a[r]
                if sum < target { l += 1 }
                else if sum > target { r -= 1 }
                else {
                    result.append([a[i], a[j], a[l], a[r]])
                    l += 1; r -= 1
                    while l < r && a[l] == a[l - 1] { l += 1 }
                }
            }
        }
    }
    return result
}""",
   "why": "<b>Overflow:</b> four values of 10⁹ sum to 4 × 10⁹. Swift's Int is 64-bit, so this is safe; in Java or C++ you'd need a long. <b>Generalising:</b> k-Sum = fix one value and recurse into (k − 1)-Sum, with two pointers as the base case."},
 ],
 "dry": {"intro": "sorted a = <code>[-2, -1, 0, 0, 1, 2]</code>, target = 0 · approach 3",
  "headers": ["a[i], a[j]", "Pair found by two pointers", "Note"],
  "rows": [["−2, −1","1, 2","[−2, −1, 1, 2]"],["−2, 0","0, 2","[−2, 0, 0, 2]"],["−2, 0 (second 0)","—","skipped: same a[j]"],["−1, 0","0, 1","[−1, 0, 0, 1]"],["0, … and 1, 2","none","second 0 as a[i] skipped ✓"]],
  "hit": 4, "note": "Pairs (i, j) that find nothing are left out."},
 "side": [["Every quad + Set", "O(n⁴)", "O(k)", "Opening answer"],
          ["Fix two + hash", "O(n³)", "O(n)", "Two Sum reuse"],
          ["Sort + two pointers", "O(n³)", "O(1)", "Default answer"]],
 "trigger": "k-Sum with unique results → sort, fix k − 2 values (skipping repeats), two-pointer the last pair.",
 "edges": "n &lt; 4 → [] · all values equal · large values (64-bit is fine) · negative target.",
 "related": "#15 3Sum · #454 4Sum II · #16 3Sum Closest",
 "recall": "Sort; skip repeated a[i] and a[j]; two pointers for the last pair; after a hit skip repeated a[l]. O(n³).",
},
# ───────────────────────── String Compression
{
 "id": "string-compression", "lc": 443, "title": "String Compression", "diff": "Medium",
 "tags": ["Read / write", "In place"], "tech": "Read runs, write letter + count",
 "problem": ["Compress <code>chars</code> <b>in place</b>: each run of a repeated letter becomes the letter followed by its count (count omitted when 1; multi-digit counts take several slots). Return the new length.",
             "Like rewriting a shopping list \"apple, apple, apple\" as \"apple ×3\" on the same sheet: the rewrite is never longer, so you can write over what you've already read."],
 "bullets": ["1 ≤ n ≤ 2000.", "Must use O(1) extra space."],
 "example": "[a, a, b, b, c, c, c] → 6\n  [a, 2, b, 2, c, 3]\n[a]                   → 1\n[a, b × 12]           → 4\n  [a, b, 1, 2]",
 "example_note": "Only the first returned-length slots matter.",
 "approaches": [
  {"tier": "Extra array", "title": "Build the result, copy back", "time": "O(n)", "space": "O(n)",
   "intuition": "scan run by run, append letter and count to a new array, then copy it into chars.",
   "steps": ["Find the end of each run.", "Append the letter, plus the digits if the run is longer than 1.", "Copy back; return its length."],
   "note": "Breaks the O(1) space rule.",
   "code": """func compress(_ chars: inout [Character]) -> Int {
    var out: [Character] = []
    var i = 0
    while i < chars.count {
        var j = i
        while j < chars.count && chars[j] == chars[i] { j += 1 }
        out.append(chars[i])
        if j - i > 1 { out += Array(String(j - i)) }
        i = j
    }
    chars = out
    return out.count
}"""},
  {"tier": "Optimal", "title": "Read and write pointers", "time": "O(n)", "space": "O(1)",
   "intuition": "read moves over a whole run; write puts the letter and its digits at the front. A run of length r writes at most r slots, so write never overtakes read.",
   "steps": ["Find the run [start, read).", "Write the letter; then each digit of the run length if &gt; 1.", "Return write."],
   "note": "The required answer.",
   "code": """func compress(_ chars: inout [Character]) -> Int {
    var write = 0, read = 0
    while read < chars.count {
        let ch = chars[read], start = read
        while read < chars.count && chars[read] == ch {
            read += 1
        }
        chars[write] = ch
        write += 1
        let run = read - start
        if run > 1 {
            for digit in String(run) {
                chars[write] = digit
                write += 1
            }
        }
    }
    return write
}""",
   "why": "<b>Why it never overwrites unread data:</b> a run of length r ≥ 2 needs 1 + digits(r) slots, and 1 + digits(r) ≤ r for every r ≥ 2 (2 → 2, 10 → 3, 100 → 4). A run of 1 needs exactly 1 slot."},
 ],
 "dry": {"intro": "chars = <code>[a, a, b, b, c, c, c]</code> · approach 2",
  "headers": ["Run", "read after", "Written", "write after", "chars (front)"],
  "rows": [["a × 2","2","a, 2","2","[a, 2, …]"],["b × 2","4","b, 2","4","[a, 2, b, 2, …]"],["c × 3","7","c, 3","6","[a, 2, b, 2, c, 3] ✓"]],
  "hit": 2, "mono": [4], "note": "Return 6; chars[6] is left as it was."},
 "side": [["Extra array", "O(n)", "O(n)", "If space isn't limited"],
          ["Read / write", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Rewrite an array <b>in place</b> where the output is never longer than what's been read → a read pointer and a slower write pointer.",
 "edges": "A run of 10+ (several digits) · single character · all different (no counts) · whole array one run.",
 "related": "#38 Count and Say · #26 Remove Duplicates from Sorted Array · #271 Encode and Decode Strings",
 "recall": "read finds a run; write the letter, then String(run) digits if run > 1. Return write. O(n), O(1).",
},
# ───────────────────────── Boats to Save People
{
 "id": "boats-save-people", "lc": 881, "title": "Boats to Save People", "diff": "Medium",
 "tags": ["Greedy", "Opposite ends"], "tech": "Heaviest + lightest if it fits",
 "problem": ["Each boat carries <b>at most two people</b> with total weight ≤ <code>limit</code>. Return the <b>minimum</b> number of boats to carry everyone.",
             "Like a lift that takes two at most: the heaviest person always needs a ride, so let them take the lightest person along whenever there's room."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; 1 ≤ people[i] ≤ limit ≤ 3 × 10⁴."],
 "example": "people = [1, 2], limit = 3       → 1\npeople = [3, 2, 2, 1], limit = 3 → 3\npeople = [3, 5, 3, 4], limit = 5 → 4",
 "example_note": "[3, 2, 2, 1]: (1, 2), (2), (3).",
 "approaches": [
  {"title": "Heaviest picks the heaviest partner that fits", "time": "O(n²)", "space": "O(n)",
   "intuition": "take the heaviest person; pair them with the heaviest remaining person who still fits, removing both from a sorted list.",
   "steps": ["Sort.", "Pop the heaviest.", "Remove the heaviest partner with weight ≤ limit − heavy, if any."],
   "note": "Correct, but each removal is O(n).",
   "code": """func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    var a = people.sorted()
    var boats = 0
    while let heavy = a.popLast() {
        // heaviest remaining person who fits alongside
        if let k = a.lastIndex(where: { $0 + heavy <= limit }) {
            a.remove(at: k)
        }
        boats += 1
    }
    return boats
}"""},
  {"title": "Sort, then two pointers", "time": "O(n log n)", "space": "O(n)",
   "intuition": "the heaviest always boards. If even the lightest can't fit with them, nobody can, so they go alone. Otherwise put the lightest in too.",
   "steps": ["Sort; i = lightest, j = heaviest.", "a[i] + a[j] ≤ limit → i += 1.", "j −= 1; boats += 1."],
   "note": "The standard answer.",
   "code": """func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    let a = people.sorted()
    var i = 0, j = a.count - 1, boats = 0
    while i <= j {
        if a[i] + a[j] <= limit { i += 1 }  // lightest joins
        j -= 1                              // heaviest boards
        boats += 1
    }
    return boats
}"""},
  {"title": "Counting sort + the same greedy", "time": "O(n + limit)", "space": "O(limit)",
   "intuition": "weights are at most 3 × 10⁴, so count people by weight instead of sorting. Then run the same heaviest-plus-lightest greedy over the counts.",
   "steps": ["count[w] = people of weight w.", "hi = heaviest left boards; lo = lightest left joins if lo + hi ≤ limit.", "Repeat until nobody is left."],
   "note": "Linear when limit is small compared with n log n.",
   "code": """func numRescueBoats(_ people: [Int], _ limit: Int) -> Int {
    var count = [Int](repeating: 0, count: limit + 1)
    for w in people { count[w] += 1 }
    var lo = 1, hi = limit, left = people.count, boats = 0
    while left > 0 {
        while count[hi] == 0 { hi -= 1 }
        count[hi] -= 1; left -= 1              // heaviest
        while lo <= limit && count[lo] == 0 { lo += 1 }
        if left > 0 && lo + hi <= limit {      // lightest
            count[lo] -= 1; left -= 1
        }
        boats += 1
    }
    return boats
}""",
   "why": "<b>Why the greedy is optimal:</b> the heaviest person needs a boat anyway. If anyone can share it, the lightest can; and using the lightest leaves heavier people as free as possible for later boats. An exchange argument turns any optimal plan into this one."},
 ],
 "dry": {"intro": "people = <code>[3, 2, 2, 1]</code>, limit = 3 · approach 2 (sorted: 1, 2, 2, 3)",
  "headers": ["i", "j", "a[i] + a[j]", "Boat", "Boats"],
  "rows": [["0","3","1 + 3 = 4 &gt; 3","3 alone","1"],["0","2","1 + 2 = 3","1 and 2","2"],["1","1","same person","2 alone","3 ✓"]],
  "hit": 2, "note": "When i = j, the last person rides alone."},
 "side": [["Heaviest partner, list", "O(n²)", "O(n)", "Shows the greedy"],
          ["Sort + two pointers", "O(n log n)", "O(n)", "Default answer"],
          ["Counting + greedy", "O(n + limit)", "O(limit)", "Small weight range"]],
 "trigger": "Pair items under a <b>capacity</b>, at most two per group → sort; the largest always goes, add the smallest if it fits.",
 "edges": "Everyone at exactly limit → n boats · everyone tiny → ⌈n / 2⌉ · a single person · i = j at the end.",
 "related": "#1877 Minimize Maximum Pair Sum in Array · #2410 Maximum Matching of Players With Trainers · #455 Assign Cookies",
 "recall": "Sort; i = lightest, j = heaviest. If a[i] + a[j] ≤ limit, i++. Always j−−, boats++. O(n log n).",
},
# ───────────────────────── Longest Palindromic Substring
{
 "id": "longest-palindromic-substring", "lc": 5, "title": "Longest Palindromic Substring", "diff": "Medium",
 "tags": ["Expand from center", "DP"], "tech": "Grow outward from each center",
 "problem": ["Return the <b>longest substring</b> of s that reads the same forwards and backwards.",
             "Like ripples from a stone: start at a point and spread outward while both sides still match."],
 "bullets": ["1 ≤ n ≤ 1000; digits and English letters."],
 "example": "Input:  \"babad\" → \"bab\" (\"aba\" also ok)\nInput:  \"cbbd\"  → \"bb\"",
 "example_note": "Even-length palindromes like \"bb\" have a center between two letters.",
 "approaches": [
  {"title": "Check every substring", "time": "O(n³)", "space": "O(n)",
   "intuition": "for every (i, j) longer than the best so far, check whether it's a palindrome.",
   "steps": ["Two loops over i ≤ j.", "Palindrome check with two pointers inward."],
   "note": "n² substrings × O(n) check.",
   "code": """func longestPalindrome(_ s: String) -> String {
    let a = Array(s)
    var start = 0, len = 1
    for i in a.indices {
        for j in i..<a.count where j - i + 1 > len {
            if isPalindrome(a, i, j) { start = i; len = j - i + 1 }
        }
    }
    return String(a[start..<start + len])
}

private func isPalindrome(_ a: [Character],
                          _ i: Int, _ j: Int) -> Bool {
    var l = i, r = j
    while l < r {
        if a[l] != a[r] { return false }
        l += 1; r -= 1
    }
    return true
}"""},
  {"title": "DP table of palindromes", "time": "O(n²)", "space": "O(n²)",
   "intuition": "s[i…j] is a palindrome if its ends match and the inside s[i+1…j−1] is one. Fill the table from short substrings to long (i from the end).",
   "steps": ["dp[i][j] = a[i] == a[j] && (j − i &lt; 3 || dp[i+1][j−1]).", "Track the longest true cell."],
   "note": "A million Bools at n = 1000.",
   "code": """func longestPalindrome(_ s: String) -> String {
    let a = Array(s), n = a.count
    var dp = Array(repeating: [Bool](repeating: false, count: n),
                   count: n)
    var start = 0, len = 1
    for i in stride(from: n - 1, through: 0, by: -1) {
        for j in i..<n where a[i] == a[j] {
            if j - i < 3 || dp[i + 1][j - 1] {
                dp[i][j] = true
                if j - i + 1 > len { start = i; len = j - i + 1 }
            }
        }
    }
    return String(a[start..<start + len])
}"""},
  {"title": "Expand around each center", "time": "O(n²)", "space": "O(1)",
   "intuition": "every palindrome has a center: a letter (odd length) or a gap (even length). From each of the 2n − 1 centers, expand while both sides match.",
   "steps": ["For each c: expand(c, c) and expand(c, c + 1).", "Expand while in bounds and letters match.", "Keep the longest."],
   "note": "Same time as DP, no table.",
   "code": """func longestPalindrome(_ s: String) -> String {
    let a = Array(s)
    var start = 0, len = 1
    func expand(_ l: Int, _ r: Int) {
        var l = l, r = r
        while l >= 0 && r < a.count && a[l] == a[r] {
            l -= 1; r += 1
        }
        if r - l - 1 > len { start = l + 1; len = r - l - 1 }
    }
    for c in a.indices {
        expand(c, c)      // odd length
        expand(c, c + 1)  // even length
    }
    return String(a[start..<start + len])
}""",
   "why": "<b>Why r − l − 1?</b> The loop stops one step past the palindrome on both sides, so it spans l + 1 … r − 1. <b>Beyond:</b> Manacher's algorithm reuses mirrored expansions to reach O(n); worth naming, rarely expected in code."},
 ],
 "dry": {"intro": "s = <code>\"babad\"</code> · approach 3",
  "headers": ["Center", "Expands to", "Length", "Best"],
  "rows": [["0 (b)","b","1","b"],["gap 0–1","b ≠ a","0","b"],["1 (a)","bab","3","bab"],["2 (b)","aba","3","bab (not longer)"],["3, 4","aba is the most","≤ 3","bab ✓"]],
  "hit": 4, "note": "\"aba\" ties but doesn't replace \"bab\"; both are valid answers."},
 "side": [["Every substring", "O(n³)", "O(n)", "Opening answer"],
          ["DP table", "O(n²)", "O(n²)", "DP practice"],
          ["Expand around center", "O(n²)", "O(1)", "Default answer"]],
 "trigger": "Palindromic <b>substrings</b> → expand around all 2n − 1 centers (odd and even).",
 "edges": "n = 1 · all letters equal · even-length answer (\"cbbd\") · the whole string is a palindrome.",
 "related": "#647 Palindromic Substrings · #516 Longest Palindromic Subsequence · #214 Shortest Palindrome",
 "recall": "For each center c: expand(c, c) and expand(c, c + 1) while ends match; length = r − l − 1. O(n²), O(1).",
},
# ───────────────────────── Trapping Rain Water
{
 "id": "trapping-rain-water", "lc": 42, "title": "Trapping Rain Water", "diff": "Hard",
 "tags": ["Opposite ends", "Running max"], "tech": "Lower side's max decides",
 "problem": ["Bars of width 1 have heights <code>height[i]</code>. How much rain water is trapped between them?",
             "Water at a spot rises to the lower of the tallest wall on its left and the tallest wall on its right, like a valley between two hills."],
 "bullets": ["1 ≤ n ≤ 2 × 10⁴; 0 ≤ height[i] ≤ 10⁵."],
 "example": "Input:  [0,1,0,2,1,0,1,3,2,1,2,1]\nOutput: 6\n\nInput:  [4, 2, 0, 3, 2, 5]\nOutput: 9",
 "example_note": "Water at i = min(max left, max right) − height[i].",
 "approaches": [
  {"title": "Scan both sides for every bar", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each i, find the tallest bar on its left and on its right (including itself); the water is the lower one minus height[i].",
   "steps": ["leftMax = max of height[0…i].", "rightMax = max of height[i…].", "Add min − height[i]."],
   "note": "Recomputes the maxima for every bar.",
   "code": """func trap(_ height: [Int]) -> Int {
    var water = 0
    for i in height.indices {
        let leftMax = height[...i].max()!
        let rightMax = height[i...].max()!
        water += min(leftMax, rightMax) - height[i]
    }
    return water
}"""},
  {"title": "Prefix and suffix maxima", "time": "O(n)", "space": "O(n)",
   "intuition": "precompute leftMax[i] in one pass from the left and rightMax[i] in one pass from the right; then apply the formula.",
   "steps": ["leftMax[i] = max(leftMax[i − 1], h[i]).", "rightMax[i] = max(rightMax[i + 1], h[i]).", "Sum min − h[i]."],
   "note": "Three linear passes.",
   "code": """func trap(_ height: [Int]) -> Int {
    let n = height.count
    var leftMax = height, rightMax = height
    for i in 1..<n {
        leftMax[i] = max(leftMax[i - 1], height[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        rightMax[i] = max(rightMax[i + 1], height[i])
    }
    var water = 0
    for i in 0..<n {
        water += min(leftMax[i], rightMax[i]) - height[i]
    }
    return water
}"""},
  {"title": "Two pointers with running maxima", "time": "O(n)", "space": "O(1)",
   "intuition": "if height[l] &lt; height[r], the right side already has a wall taller than height[l], so the water at l depends only on leftMax. Settle l and move it; otherwise settle r.",
   "steps": ["Lower side moves.", "Update that side's max.", "Add max − height at that spot."],
   "note": "One pass, two variables.",
   "code": """func trap(_ height: [Int]) -> Int {
    var l = 0, r = height.count - 1
    var leftMax = 0, rightMax = 0, water = 0
    while l < r {
        if height[l] < height[r] {
            leftMax = max(leftMax, height[l])
            water += leftMax - height[l]
            l += 1
        } else {
            rightMax = max(rightMax, height[r])
            water += rightMax - height[r]
            r -= 1
        }
    }
    return water
}""",
   "why": "<b>Why leftMax alone is enough:</b> when height[l] &lt; height[r], the real right maximum for l is at least height[r] &gt; height[l]. leftMax ≤ max seen on the left, which is &lt; height[r] or we'd have moved r instead, so min(leftMax, rightMax) = leftMax. <b>Alternative:</b> a monotonic stack fills water layer by layer."},
 ],
 "dry": {"intro": "height = <code>[4, 2, 0, 3, 2, 5]</code> · approach 3",
  "headers": ["Side", "Index", "Height", "leftMax", "Water here", "Total"],
  "rows": [["l","0","4","4","0","0"],["l","1","2","4","2","2"],["l","2","0","4","4","6"],["l","3","3","4","1","7"],["l","4","2","4","2","9 ✓"]],
  "hit": 4, "note": "height[r] = 5 is taller than everything on the left, so l does all the moving."},
 "side": [["Scan both sides", "O(n²)", "O(1)", "Opening answer"],
          ["Prefix / suffix max", "O(n)", "O(n)", "Clear and safe"],
          ["Two pointers", "O(n)", "O(1)", "Default answer"]],
 "trigger": "A value at i depends on the <b>max to its left and right</b> → prefix/suffix arrays, or two pointers moving the lower side.",
 "edges": "Fewer than 3 bars → 0 · strictly increasing or decreasing → 0 · flat plateaus · one huge wall in the middle.",
 "related": "#11 Container With Most Water · #407 Trapping Rain Water II · #84 Largest Rectangle in Histogram",
 "recall": "Move the lower side; update its max; add max − height. O(n), O(1).",
},
# ───────────────────────── Count Subarrays With Fixed Bounds
{
 "id": "fixed-bounds", "lc": 2444, "title": "Count Subarrays With Fixed Bounds", "diff": "Hard",
 "tags": ["Last-seen indices", "Count ending here"], "tech": "Track last min, max and bad",
 "problem": ["Count subarrays whose minimum is exactly <code>minK</code> and maximum is exactly <code>maxK</code>.",
             "Like choosing a stretch of a mountain trail that dips to exactly the lowest allowed point and climbs to exactly the highest, with no spot outside the allowed range."],
 "bullets": ["2 ≤ n ≤ 10⁵; 1 ≤ nums[i], minK, maxK ≤ 10⁶."],
 "example": "nums = [1, 3, 5, 2, 7, 5]\nminK = 1, maxK = 5 → 2\n  [1, 3, 5], [1, 3, 5, 2]\n\nnums = [1, 1, 1, 1], minK = maxK = 1\n→ 10",
 "example_note": "7 is out of range, so nothing can cross index 4.",
 "approaches": [
  {"title": "Extend from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, extend right while values stay within [minK, maxK]; once both minK and maxK have appeared, every extension counts.",
   "steps": ["Out-of-range value → stop.", "Track whether minK and maxK were seen.", "Both seen → count += 1."],
   "note": "Fine for small n only.",
   "code": """func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var count = 0
    for i in nums.indices {
        var hasMin = false, hasMax = false
        for j in i..<nums.count {
            if nums[j] < minK || nums[j] > maxK { break }
            if nums[j] == minK { hasMin = true }
            if nums[j] == maxK { hasMax = true }
            if hasMin && hasMax { count += 1 }
        }
    }
    return count
}"""},
  {"title": "Split into segments, inclusion–exclusion", "time": "O(n)", "space": "O(n)",
   "intuition": "out-of-range values split nums into segments. Inside one, valid = all − (no minK) − (no maxK) + (neither). Each \"no X\" count is a run-length sum.",
   "steps": ["Cut at out-of-range values (sentinel at the end).", "<code>avoiding</code> counts subarrays with no bad value.", "Combine the four counts."],
   "note": "Works even when minK == maxK.",
   "code": """func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var total = 0, start = 0
    for end in 0...nums.count {
        let x = end < nums.count ? nums[end] : minK - 1
        if x < minK || x > maxK {  // segment ends here
            let seg = Array(nums[start..<end])
            func avoiding(_ bad: (Int) -> Bool) -> Int {
                var res = 0, run = 0
                for v in seg { run = bad(v) ? 0 : run + 1; res += run }
                return res
            }
            let n = seg.count
            total += n * (n + 1) / 2
                - avoiding { $0 == minK } - avoiding { $0 == maxK }
                + avoiding { $0 == minK || $0 == maxK }
            start = end + 1
        }
    }
    return total
}"""},
  {"title": "Last positions of min, max and bad", "time": "O(n)", "space": "O(1)",
   "intuition": "count subarrays <b>ending at i</b>. A start works if it's after the last out-of-range index and at or before both the last minK and the last maxK.",
   "steps": ["Update lastBad, lastMin, lastMax.", "Valid starts: lastBad + 1 … min(lastMin, lastMax).", "Add max(0, min(lastMin, lastMax) − lastBad)."],
   "note": "One pass, three integers.",
   "code": """func countSubarrays(_ nums: [Int],
                    _ minK: Int, _ maxK: Int) -> Int {
    var lastMin = -1, lastMax = -1, lastBad = -1
    var total = 0
    for (i, x) in nums.enumerated() {
        if x < minK || x > maxK { lastBad = i }
        if x == minK { lastMin = i }
        if x == maxK { lastMax = i }
        // starts in (lastBad, min(lastMin, lastMax)] work
        total += max(0, min(lastMin, lastMax) - lastBad)
    }
    return total
}""",
   "why": "<b>Why count by end index?</b> Every subarray has exactly one end, so summing \"valid starts for this end\" counts each once. The latest minK and maxK give the most starts; anything before lastBad is cut off."},
 ],
 "dry": {"intro": "nums = <code>[1, 3, 5, 2, 7, 5]</code>, minK = 1, maxK = 5 · approach 3",
  "headers": ["i", "x", "lastMin", "lastMax", "lastBad", "Added", "Total"],
  "rows": [["0","1","0","−1","−1","0","0"],["1","3","0","−1","−1","0","0"],["2","5","0","2","−1","0 − (−1) = 1","1"],["3","2","0","2","−1","1","2"],["4","7","0","2","4","0 (bad)","2"],["5","5","0","5","4","0","2 ✓"]],
  "hit": 5, "note": "At i = 5 the latest minK (index 0) is before the bad 7, so nothing counts."},
 "side": [["Extend from every start", "O(n²)", "O(1)", "Opening answer"],
          ["Segments + incl.–excl.", "O(n)", "O(n)", "Counting practice"],
          ["Last positions", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Count subarrays that must <b>contain</b> certain values and <b>avoid</b> others → for each end, track the last index of each requirement and blocker.",
 "edges": "minK == maxK · minK &gt; maxK is impossible (0) · no out-of-range values · minK or maxK never appears → 0.",
 "related": "#795 Number of Subarrays with Bounded Maximum · #2962 Count Subarrays Where Max Element Appears at Least K Times · #992 Subarrays with K Different Integers",
 "recall": "Track lastMin, lastMax, lastBad; at each i add max(0, min(lastMin, lastMax) − lastBad). O(n), O(1).",
},
]
