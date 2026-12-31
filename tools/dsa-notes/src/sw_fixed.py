# Sliding Window · Fixed Size (7 problems). Tested via /home/claude/tests/sw_ports.py.

MAX_AVG = {
 "id": "max-average-subarray", "lc": 643, "title": "Maximum Average Subarray I", "diff": "Easy",
 "tags": ["Fixed window", "Running sum"], "tech": "Add one, drop one",
 "problem": ["Find the contiguous subarray of length exactly <b>k</b> with the largest average, and return that average.",
             "Like a k-day moving average on a stock chart: each new day adds one price and drops the oldest one."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; −10⁴ ≤ nums[i] ≤ 10⁴.", "Max average = max sum / k, so track sums."],
 "example": "nums = [1, 12, -5, -6, 50, 3], k = 4\n→ 12.75   (12 − 5 − 6 + 50 = 51)\n\nnums = [5], k = 1 → 5.0",
 "example_note": "Compare sums, divide once at the end.",
 "approaches": [
  {"title": "Sum every window from scratch", "time": "O(n · k)", "space": "O(1)",
   "intuition": "for each start, add up the next k values.",
   "steps": ["For i in 0…n − k: sum nums[i..&lt;i + k].", "Keep the largest sum."],
   "note": "Re-adds k − 1 shared values every step.",
   "code": """func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var best = Int.min
    for i in 0...(nums.count - k) {
        best = max(best, nums[i..<(i + k)].reduce(0, +))
    }
    return Double(best) / Double(k)
}"""},
  {"title": "Prefix sums", "time": "O(n)", "space": "O(n)",
   "intuition": "with prefix[i] = sum of the first i values, any window sum is one subtraction.",
   "steps": ["prefix[i + 1] = prefix[i] + nums[i].", "Window [i, i + k) = prefix[i + k] − prefix[i]."],
   "note": "Handy when many different window sizes are asked.",
   "code": """func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var prefix = [0]
    for x in nums { prefix.append(prefix.last! + x) }
    var best = Int.min
    for i in 0...(nums.count - k) {
        best = max(best, prefix[i + k] - prefix[i])
    }
    return Double(best) / Double(k)
}"""},
  {"title": "Slide a running sum", "time": "O(n)", "space": "O(1)",
   "intuition": "neighbouring windows share k − 1 values. Moving right adds nums[i] and drops nums[i − k].",
   "steps": ["sum = first k values.", "For i from k: sum += nums[i] − nums[i − k].", "Track the max; divide at the end."],
   "note": "The fixed-window template in its simplest form.",
   "code": """func findMaxAverage(_ nums: [Int], _ k: Int) -> Double {
    var sum = nums[..<k].reduce(0, +)
    var best = sum
    for i in k..<nums.count {
        sum += nums[i] - nums[i - k]  // enters, leaves
        best = max(best, sum)
    }
    return Double(best) / Double(k)
}""",
   "why": "<b>Why compare sums, not averages?</b> Dividing by the same k keeps the order, and integer sums avoid floating-point rounding until the very end."},
 ],
 "dry": {"intro": "nums = <code>[1, 12, -5, -6, 50, 3]</code>, k = 4 · approach 3",
  "headers": ["i", "Enters", "Leaves", "sum", "best"],
  "rows": [["start","1, 12, −5, −6","—","2","2"],["4","50","1","51","51"],["5","3","12","42","51 → 51 / 4 = 12.75 ✓"]],
  "hit": 2, "note": "Two slides after the first window; each costs O(1)."},
 "side": [["Each window from scratch", "O(n · k)", "O(1)", "Opening answer"],
          ["Prefix sums", "O(n)", "O(n)", "Many window sizes"],
          ["Running sum", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Every subarray of length k\" → keep a <b>running value</b>: add the entering element, remove the leaving one.",
 "edges": "k = n (one window) · all negative values (start best at the first window, not 0) · integer division by k.",
 "related": "#1343 Number of Sub-arrays of Size K and Average ≥ Threshold · #2090 K Radius Subarray Averages · #644 Maximum Average Subarray II",
 "recall": "sum = first k; for i from k: sum += a[i] − a[i − k], best = max. Return best / k. O(n), O(1).",
}

MAX_VOWELS = {
 "id": "max-vowels", "lc": 1456, "title": "Maximum Number of Vowels in a Substring of Given Length", "diff": "Medium",
 "tags": ["Fixed window", "Running count"], "tech": "Count in, count out",
 "problem": ["Return the maximum number of vowels (a, e, i, o, u) in any substring of <code>s</code> of length <b>k</b>.",
             "Like a window on a moving train: count the vowels you can see, add the one coming into view, subtract the one leaving."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; lowercase letters."],
 "example": "\"abciiidef\", k = 3 → 3   (\"iii\")\n\"aeiou\",     k = 2 → 2\n\"leetcode\",  k = 3 → 2",
 "example_note": "Once the count reaches k you can stop early: it can't go higher.",
 "approaches": [
  {"title": "Count every window", "time": "O(n · k)", "space": "O(1)",
   "intuition": "for each start, count the vowels in the next k letters.",
   "steps": ["For each window: count vowels.", "Keep the max."],
   "note": "10¹⁰ steps when k ≈ n / 2.",
   "code": """func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var best = 0
    for i in 0...(a.count - k) {
        best = max(best, a[i..<(i + k)].filter(vowels.contains).count)
    }
    return best
}"""},
  {"title": "Prefix vowel counts", "time": "O(n)", "space": "O(n)",
   "intuition": "prefix[i] = vowels among the first i letters; each window is one subtraction.",
   "steps": ["Build prefix counts.", "Max of prefix[i + k] − prefix[i]."],
   "note": "Extra array of n + 1 Ints.",
   "code": """func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var prefix = [0]
    for c in a { prefix.append(prefix.last! + (vowels.contains(c) ? 1 : 0)) }
    var best = 0
    for i in 0...(a.count - k) {
        best = max(best, prefix[i + k] - prefix[i])
    }
    return best
}"""},
  {"title": "Slide a running count", "time": "O(n)", "space": "O(1)",
   "intuition": "add 1 if the entering letter is a vowel, subtract 1 if the leaving one was.",
   "steps": ["count += isVowel(a[i]).", "If i ≥ k: count −= isVowel(a[i − k]).", "From i = k − 1 on, track the max."],
   "note": "One pass, two checks per step.",
   "code": """func maxVowels(_ s: String, _ k: Int) -> Int {
    let a = Array(s.utf8), vowels = Set("aeiou".utf8)
    var count = 0, best = 0
    for i in a.indices {
        if vowels.contains(a[i]) { count += 1 }
        if i >= k && vowels.contains(a[i - k]) { count -= 1 }
        if i >= k - 1 { best = max(best, count) }
        if best == k { return k }  // can't do better
    }
    return best
}""",
   "why": "<b>Swift detail:</b> <code>Set(\"aeiou\".utf8)</code> is a <code>Set&lt;UInt8&gt;</code>, so the check compares bytes. A <code>switch</code> on the byte works just as well."},
 ],
 "dry": {"intro": "s = <code>\"abciiidef\"</code>, k = 3 · approach 3",
  "headers": ["i", "Window", "count", "best"],
  "rows": [["2","abc","1","1"],["3","bci","1","1"],["4","cii","2","2"],["5","iii","3","3 = k → return 3 ✓"]],
  "hit": 3, "mono": [1], "note": "The early exit skips the rest of the string."},
 "side": [["Count each window", "O(n · k)", "O(1)", "Opening answer"],
          ["Prefix counts", "O(n)", "O(n)", "Many queries"],
          ["Running count", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Fixed-length window, count of items with a property → <b>running count</b>, +1 in, −1 out.",
 "edges": "k = n · no vowels → 0 · all vowels → k (early exit) · k = 1.",
 "related": "#643 Maximum Average Subarray I · #1876 Substrings of Size Three with Distinct Characters · #2379 Minimum Recolors to Get K Consecutive Black Blocks",
 "recall": "count += vowel(a[i]); if i ≥ k, count −= vowel(a[i − k]); from i = k − 1 track the max. O(n).",
}

MAX_DISTINCT = {
 "id": "max-sum-distinct-subarrays", "lc": 2461, "title": "Maximum Sum of Distinct Subarrays With Length K", "diff": "Medium",
 "tags": ["Fixed window", "Counts map"], "tech": "Window sum + distinct count",
 "problem": ["Among subarrays of length <b>k</b> whose elements are all <b>distinct</b>, return the largest sum (0 if none qualify).",
             "Like choosing k consecutive cards from a row where no value may repeat: slide along, and only score windows with no duplicates."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ 10⁵.", "Sums up to 10¹⁰: fine for Swift's 64-bit Int."],
 "example": "nums = [1, 5, 4, 2, 9, 9, 9], k = 3\n→ 15   ([4, 2, 9])\n\nnums = [4, 4, 4], k = 3 → 0",
 "example_note": "[2, 9, 9] has the bigger sum (20) but repeats 9.",
 "approaches": [
  {"tier": "Brute force", "title": "Check each window with a Set", "time": "O(n · k)", "space": "O(k)",
   "intuition": "for every window, build a Set; if it has k elements, the values are distinct.",
   "steps": ["Window i..&lt;i + k → Set.", "count == k → candidate sum."],
   "note": "Rebuilds the Set and the sum each time.",
   "code": """func maximumSubarraySum(_ nums: [Int], _ k: Int) -> Int {
    var best = 0
    for i in 0...(nums.count - k) {
        let window = nums[i..<(i + k)]
        if Set(window).count == k {
            best = max(best, window.reduce(0, +))
        }
    }
    return best
}"""},
  {"tier": "Optimal", "title": "Slide a sum and a counts map", "time": "O(n)", "space": "O(k)",
   "intuition": "keep the window's sum and a dictionary of counts. The window is all-distinct exactly when the dictionary has k keys.",
   "steps": ["Add the entering value to sum and counts.", "Remove the leaving value; delete its key at count 0.", "From i = k − 1: if counts.count == k, update best."],
   "note": "Deleting zero-count keys is what makes counts.count mean \"distinct values\".",
   "code": """func maximumSubarraySum(_ nums: [Int], _ k: Int) -> Int {
    var counts: [Int: Int] = [:]
    var sum = 0, best = 0
    for (i, x) in nums.enumerated() {
        counts[x, default: 0] += 1
        sum += x
        if i >= k {
            let y = nums[i - k]
            sum -= y
            counts[y]! -= 1
            if counts[y] == 0 { counts[y] = nil }  // drop key
        }
        if i >= k - 1 && counts.count == k { best = max(best, sum) }
    }
    return best
}""",
   "why": "<b>Alternative:</b> keep only a Set and shrink from the left on a duplicate (variable window capped at k). Same O(n), slightly trickier bookkeeping."},
 ],
 "dry": {"intro": "nums = <code>[1, 5, 4, 2, 9, 9, 9]</code>, k = 3 · approach 2",
  "headers": ["i", "Window", "sum", "Distinct", "best"],
  "rows": [["2","[1, 5, 4]","10","3","10"],["3","[5, 4, 2]","11","3","11"],["4","[4, 2, 9]","15","3","15"],["5","[2, 9, 9]","20","2","15 (repeat)"],["6","[9, 9, 9]","27","1","15 ✓"]],
  "hit": 4, "mono": [1], "note": "The two largest sums are rejected because 9 repeats."},
 "side": [["Set per window", "O(n · k)", "O(k)", "Opening answer"],
          ["Sum + counts map", "O(n)", "O(k)", "Default answer"]],
 "trigger": "Fixed window with a <b>distinctness</b> rule → counts map; distinct ⇔ number of keys == k.",
 "edges": "No valid window → 0 · k = 1 → max element · remove zero-count keys · large sums.",
 "related": "#3 Longest Substring Without Repeating Characters · #1695 Maximum Erasure Value · #2841 Maximum Sum of Almost Unique Subarray",
 "recall": "Slide sum and counts; delete keys at 0; when i ≥ k − 1 and counts.count == k, best = max(best, sum). O(n).",
}

FIND_ANAGRAMS = {
 "id": "find-all-anagrams", "lc": 438, "title": "Find All Anagrams in a String", "diff": "Medium",
 "tags": ["Fixed window", "Count matching"], "tech": "Window counts vs pattern counts",
 "problem": ["Return the start indices of every substring of <code>s</code> that is an <b>anagram</b> of <code>p</code>.",
             "Like sliding a stencil the size of p along s and checking whether the letters under it are p's letters in any order."],
 "bullets": ["1 ≤ |s|, |p| ≤ 3 × 10⁴; lowercase letters."],
 "example": "s = \"cbaebabacd\", p = \"abc\"\n→ [0, 6]   (\"cba\", \"bac\")\n\ns = \"abab\", p = \"ab\" → [0, 1, 2]",
 "example_note": "Windows can overlap.",
 "approaches": [
  {"title": "Sort each window", "time": "O(n · m log m)", "space": "O(m)",
   "intuition": "two strings are anagrams if their sorted letters are equal.",
   "steps": ["Sort p once.", "For every window of length m: sort and compare."],
   "note": "Sorts n windows.",
   "code": """func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), target = p.utf8.sorted(), m = target.count
    guard a.count >= m else { return [] }
    return (0...(a.count - m)).filter { a[$0..<($0 + m)].sorted() == target }
}"""},
  {"title": "Slide 26 counts, compare arrays", "time": "O(26 · n)", "space": "O(1)",
   "intuition": "keep letter counts for the window; slide by one letter in, one out, and compare with p's counts.",
   "steps": ["need = counts of p.", "window += entering, −= leaving.", "window == need → record the start."],
   "note": "Each comparison is 26 steps.",
   "code": """func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), m = p.utf8.count
    var need = [Int](repeating: 0, count: 26), window = need
    for c in p.utf8 { need[Int(c) - 97] += 1 }
    var result: [Int] = []
    for i in a.indices {
        window[Int(a[i]) - 97] += 1
        if i >= m { window[Int(a[i - m]) - 97] -= 1 }
        if i >= m - 1 && window == need { result.append(i - m + 1) }
    }
    return result
}"""},
  {"title": "Track how many letters are off", "time": "O(n)", "space": "O(1)",
   "intuition": "keep diff = need − window per letter, plus <code>bad</code> = how many letters have diff ≠ 0. Each slide changes two letters, so bad updates in O(1).",
   "steps": ["diff starts as p's counts; bad = distinct letters of p.", "Entering letter: diff −1; leaving: diff +1; fix bad.", "bad == 0 → anagram."],
   "note": "No 26-step comparison.",
   "code": """func findAnagrams(_ s: String, _ p: String) -> [Int] {
    let a = Array(s.utf8), m = p.utf8.count
    var diff = [Int](repeating: 0, count: 26)
    for c in p.utf8 { diff[Int(c) - 97] += 1 }
    var bad = diff.filter { $0 != 0 }.count
    func bump(_ c: UInt8, _ delta: Int) {
        let k = Int(c) - 97
        if diff[k] == 0 { bad += 1 }   // was balanced
        diff[k] += delta
        if diff[k] == 0 { bad -= 1 }   // now balanced
    }
    var result: [Int] = []
    for i in a.indices {
        bump(a[i], -1)                     // enters
        if i >= m { bump(a[i - m], +1) }   // leaves
        if i >= m - 1 && bad == 0 { result.append(i - m + 1) }
    }
    return result
}""",
   "why": "<b>Why <code>bad</code> is enough:</b> the window is an anagram exactly when every letter's diff is 0, i.e. when the count of non-zero letters is 0. Each step touches two letters, so keep that count up to date instead of re-scanning."},
 ],
 "dry": {"intro": "s = <code>\"cbaebabacd\"</code>, p = <code>\"abc\"</code> · approach 3",
  "headers": ["i", "Window", "bad", "Result"],
  "rows": [["2","cba","0","record 0"],["3 … 7","bae, aeb, eba, bab, aba","2","—"],["8","bac","0","record 6"],["9","acd","2","→ [0, 6] ✓"]],
  "hit": 3, "mono": [1], "note": "\"bab\" has bad = 2: one b too many and the c missing."},
 "side": [["Sort each window", "O(n · m log m)", "O(m)", "Opening answer"],
          ["Compare 26 counts", "O(26 · n)", "O(1)", "Simple and fast"],
          ["Count letters off", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Anagram / permutation of p inside s\" → fixed window of |p| with <b>letter counts</b>; track how many letters are off.",
 "edges": "|p| &gt; |s| → [] · overlapping matches · repeated letters in p · one-letter p.",
 "related": "#567 Permutation in String · #242 Valid Anagram · #76 Minimum Window Substring",
 "recall": "diff = counts of p, bad = letters with diff ≠ 0. Slide: entering −1, leaving +1, fix bad. bad == 0 → record i − m + 1. O(n).",
}

PERMUTATION = {
 "id": "permutation-in-string", "lc": 567, "title": "Permutation in String", "diff": "Medium",
 "tags": ["Window", "Never over budget"], "tech": "Spend counts, shrink on overspend",
 "problem": ["Does <code>s2</code> contain a permutation of <code>s1</code> as a substring?",
             "Like a shopping list of letters: walk along s2 buying letters; if you ever buy more of a letter than the list allows, give back letters from the left until you're within budget."],
 "bullets": ["1 ≤ |s1|, |s2| ≤ 10⁴; lowercase letters.", "Same question as Find All Anagrams, but stop at the first hit."],
 "example": "s1 = \"ab\", s2 = \"eidbaooo\" → true\n  (\"ba\")\ns1 = \"ab\", s2 = \"eidboaoo\" → false",
 "example_note": "In the second case b and a are separated by o.",
 "approaches": [
  {"title": "Sort each window", "time": "O(n · m log m)", "space": "O(m)",
   "intuition": "a window is a permutation of s1 if the sorted letters match.",
   "steps": ["Sort s1.", "For each window of length m: sort and compare."],
   "note": "Same brute force as Find All Anagrams.",
   "code": """func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), target = s1.utf8.sorted(), m = target.count
    guard a.count >= m else { return false }
    return (0...(a.count - m)).contains {
        a[$0..<($0 + m)].sorted() == target
    }
}"""},
  {"title": "Fixed window, compare counts", "time": "O(26 · n)", "space": "O(1)",
   "intuition": "slide a window of length m with 26 counts and compare to s1's counts.",
   "steps": ["Entering letter +1, leaving letter −1.", "Counts equal → true."],
   "note": "The direct fixed-window answer.",
   "code": """func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), m = s1.utf8.count
    var need = [Int](repeating: 0, count: 26), window = need
    for c in s1.utf8 { need[Int(c) - 97] += 1 }
    for i in a.indices {
        window[Int(a[i]) - 97] += 1
        if i >= m { window[Int(a[i - m]) - 97] -= 1 }
        if window == need { return true }
    }
    return false
}"""},
  {"title": "Spend a budget, shrink on overspend", "time": "O(n)", "space": "O(1)",
   "intuition": "need[c] is how many more c's the window may take. Take a[r]; while need for that letter is negative, give letters back from the left. A window that never overspends and reaches length m is a permutation.",
   "steps": ["need[a[r]] −= 1.", "While it's &lt; 0: need[a[l]] += 1; l += 1.", "r − l + 1 == m → true."],
   "note": "No comparisons at all.",
   "code": """func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), m = s1.utf8.count
    var need = [Int](repeating: 0, count: 26)
    for c in s1.utf8 { need[Int(c) - 97] += 1 }
    var l = 0
    for r in a.indices {
        let c = Int(a[r]) - 97
        need[c] -= 1
        while need[c] < 0 {  // overspent on c: give back
            need[Int(a[l]) - 97] += 1
            l += 1
        }
        if r - l + 1 == m { return true }
    }
    return false
}""",
   "why": "<b>Why length m means success:</b> the window never holds more of any letter than s1 has. If it holds m letters in total, it must hold exactly s1's letters."},
 ],
 "dry": {"intro": "s1 = <code>\"ab\"</code>, s2 = <code>\"eidbaooo\"</code> · approach 3",
  "headers": ["r", "Letter", "Overspent?", "l after", "Length"],
  "rows": [["0","e","yes (not in s1)","1","0"],["1","i","yes","2","0"],["2","d","yes","3","0"],["3","b","no","3","1"],["4","a","no","3","2 = m → true ✓"]],
  "hit": 4, "note": "Letters not in s1 empty the window immediately."},
 "side": [["Sort each window", "O(n · m log m)", "O(m)", "Opening answer"],
          ["Compare counts", "O(26 · n)", "O(1)", "Direct fixed window"],
          ["Budget + shrink", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Contains a permutation of p\" → spend p's letter budget; <b>shrink on overspend</b>; length |p| means found.",
 "edges": "|s1| &gt; |s2| → false · letters not in s1 reset the window · repeated letters in s1.",
 "related": "#438 Find All Anagrams in a String · #76 Minimum Window Substring · #3 Longest Substring Without Repeating Characters",
 "recall": "need = counts of s1. For each r: need[a[r]]−−; while it's < 0, need[a[l]]++, l++. If r − l + 1 == m → true.",
}

CARD_POINTS = {
 "id": "max-points-cards", "lc": 1423, "title": "Maximum Points You Can Obtain from Cards", "diff": "Medium",
 "tags": ["Fixed window", "Complement"], "tech": "k from the ends = skip a middle block",
 "problem": ["Take exactly <b>k</b> cards, each from the <b>left or right end</b> of the row. Return the maximum total score.",
             "Taking k cards from the two ends leaves one unbroken block of n − k cards in the middle. Either maximise what you take, or minimise what you leave."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; 1 ≤ points ≤ 10⁴."],
 "example": "cards = [1, 2, 3, 4, 5, 6, 1], k = 3\n→ 12   (take 1 from the left? no:\n        6 + 5 + 1 from the right)\n\ncards = [9, 7, 7, 9, 7, 7, 9], k = 7\n→ 55",
 "example_note": "Any mix of left and right takes is a split i + (k − i).",
 "approaches": [
  {"title": "Try every split, sum each", "time": "O(k²)", "space": "O(1)",
   "intuition": "take i cards from the left and k − i from the right, for every i in 0…k.",
   "steps": ["For each i: sum the first i and the last k − i.", "Keep the max."],
   "note": "Re-sums up to k values per split.",
   "code": """func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count
    var best = 0
    for i in 0...k {
        let left = cards[..<i].reduce(0, +)
        let right = cards[(n - (k - i))...].reduce(0, +)
        best = max(best, left + right)
    }
    return best
}"""},
  {"title": "Minimise the block left behind", "time": "O(n)", "space": "O(1)",
   "intuition": "the cards not taken form one contiguous block of length n − k. Total − (smallest block sum) is the best score.",
   "steps": ["w = n − k; w == 0 → take everything.", "Slide a window of length w; track its min sum.", "Return total − min."],
   "note": "Turns a two-ended choice into a plain fixed window.",
   "code": """func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count, w = n - k
    let total = cards.reduce(0, +)
    guard w > 0 else { return total }
    var sum = cards[..<w].reduce(0, +), lowest = sum
    for i in w..<n {
        sum += cards[i] - cards[i - w]
        lowest = min(lowest, sum)
    }
    return total - lowest
}"""},
  {"title": "Roll the taken cards from left to right", "time": "O(k)", "space": "O(1)",
   "intuition": "start by taking all k from the left. Then, k times, give back the innermost left card and take the next card from the right end.",
   "steps": ["sum = first k cards.", "For i in 1…k: sum += cards[n − i] − cards[k − i].", "Track the max."],
   "note": "Touches only 2k cards, even when n is huge.",
   "code": """func maxScore(_ cards: [Int], _ k: Int) -> Int {
    let n = cards.count
    var sum = cards[..<k].reduce(0, +), best = sum
    for i in 1...k {
        sum += cards[n - i] - cards[k - i]  // swap one card
        best = max(best, sum)
    }
    return best
}""",
   "why": "<b>Two views of one window:</b> approach 2 slides the block you leave; approach 3 slides the cards you take around the end of the array. Approach 3 wins when k is much smaller than n."},
 ],
 "dry": {"intro": "cards = <code>[1, 2, 3, 4, 5, 6, 1]</code>, k = 3 · approach 3",
  "headers": ["i", "Give back (left)", "Take (right)", "Taken", "sum"],
  "rows": [["start","—","—","1, 2, 3","6"],["1","3","1","1, 2 | 1","4"],["2","2","6","1 | 6, 1","8"],["3","1","5","5, 6, 1","12 ✓"]],
  "hit": 3, "note": "Every split of 3 between the two ends is tried once."},
 "side": [["Every split", "O(k²)", "O(1)", "Opening answer"],
          ["Min middle block", "O(n)", "O(1)", "Complement trick"],
          ["Roll k cards", "O(k)", "O(1)", "Default answer"]],
 "trigger": "Take k from <b>both ends</b> → the rest is one middle window; or roll the taken cards around the end.",
 "edges": "k = n → take everything · k = 1 → better end · all equal values.",
 "related": "#1658 Minimum Operations to Reduce X to Zero · #2024 Maximize the Confusion of an Exam · #918 Maximum Sum Circular Subarray",
 "recall": "sum = first k; for i in 1…k: sum += cards[n − i] − cards[k − i]; best = max. O(k).",
}

CONCAT_WORDS = {
 "id": "substring-concatenation", "lc": 30, "title": "Substring with Concatenation of All Words", "diff": "Hard",
 "tags": ["Word-sized steps", "Counts map"], "tech": "w windows, sliding a word at a time",
 "problem": ["All words have the same length w. Return every start index in <code>s</code> where a concatenation of <b>all the words</b>, in any order and each used exactly once, begins.",
             "Like reading a ticker tape in fixed-width chunks: once you read in steps of w, every word is just one \"letter\", and it becomes Find All Anagrams over words."],
 "bullets": ["1 ≤ |s| ≤ 10⁴; 1 ≤ words.count ≤ 5000; 1 ≤ w ≤ 30.", "words can contain duplicates."],
 "example": "s = \"barfoothefoobarman\"\nwords = [\"foo\", \"bar\"] → [0, 9]\n\ns = \"wordgoodgoodgoodbestword\"\nwords = [\"word\",\"good\",\"best\",\"word\"]\n→ []",
 "example_note": "\"barfoo\" at 0 and \"foobar\" at 9.",
 "approaches": [
  {"tier": "Brute force", "title": "Check every start, word by word", "time": "O(n · m · w)", "space": "O(m · w)",
   "intuition": "from each start i, cut the next m chunks of length w and count them against the word counts; stop early on an unknown or over-used word.",
   "steps": ["need = counts of words.", "For each i: read m chunks, counting.", "All m read without overuse → record i."],
   "note": "Each start re-reads up to m words.",
   "code": """func findSubstring(_ s: String, _ words: [String]) -> [Int] {
    let a = Array(s), w = words[0].count, m = words.count
    guard a.count >= w * m else { return [] }
    var need: [String: Int] = [:]
    for word in words { need[word, default: 0] += 1 }
    var result: [Int] = []
    for i in 0...(a.count - w * m) {
        var seen: [String: Int] = [:]
        var j = 0
        while j < m {
            let start = i + j * w
            let word = String(a[start..<(start + w)])
            guard let limit = need[word] else { break }
            seen[word, default: 0] += 1
            if seen[word]! > limit { break }
            j += 1
        }
        if j == m { result.append(i) }
    }
    return result
}"""},
  {"tier": "Optimal", "title": "Slide in word-sized steps, w times", "time": "O(n · w)", "space": "O(m · w)",
   "intuition": "split the starts by i % w. For each offset, walk s one word at a time with a variable window: add the word on the right, drop words from the left when one is over-used, reset on an unknown word.",
   "steps": ["Unknown word → clear and restart after it.", "Over-used word → drop words from the left.", "m words in the window → record left, then drop one."],
   "note": "Each word is added and removed once per offset.",
   "code": """func findSubstring(_ s: String, _ words: [String]) -> [Int] {
    let a = Array(s), w = words[0].count, m = words.count
    var need: [String: Int] = [:]
    for word in words { need[word, default: 0] += 1 }
    var result: [Int] = []
    func word(at i: Int) -> String { String(a[i..<(i + w)]) }
    for offset in 0..<min(w, a.count) {
        var seen: [String: Int] = [:]
        var left = offset, used = 0, right = offset
        while right + w <= a.count {
            let next = word(at: right)
            right += w
            guard let limit = need[next] else {
                seen.removeAll(); used = 0; left = right
                continue  // unknown word: restart after it
            }
            seen[next, default: 0] += 1
            used += 1
            while seen[next]! > limit {  // too many: drop left
                seen[word(at: left)]! -= 1
                used -= 1; left += w
            }
            if used == m {
                result.append(left)
                seen[word(at: left)]! -= 1
                used -= 1; left += w
            }
        }
    }
    return result
}""",
   "why": "<b>Why w offsets?</b> A valid start i only ever lines up with words at i, i + w, i + 2w…, so starts with the same i % w can share one sliding window. Results come out grouped by offset; LeetCode accepts any order."},
 ],
 "dry": {"intro": "s = <code>\"barfoothefoobarman\"</code>, words = [foo, bar], w = 3 · approach 2, offset 0",
  "headers": ["Word read", "Window", "Action"],
  "rows": [["bar (0)","bar","—"],["foo (3)","bar foo","m words → record 0, drop bar"],["the (6)","—","unknown → restart at 9"],["foo (9), bar (12)","foo bar","record 9, drop foo"],["man (15)","—","unknown → done; offsets 1, 2 find nothing ✓"]],
  "hit": 4, "mono": [1], "note": "Result [0, 9]."},
 "side": [["Every start", "O(n · m · w)", "O(m · w)", "Opening answer"],
          ["w sliding windows", "O(n · w)", "O(m · w)", "Default answer"]],
 "trigger": "Fixed-size tokens in a string → step by the token size, w offsets, and treat each token like a letter in an anagram window.",
 "edges": "Duplicate words · words.count · w longer than s → [] · overlapping answers · unknown words reset the window.",
 "related": "#438 Find All Anagrams in a String · #76 Minimum Window Substring · #3 Longest Substring Without Repeating Characters",
 "recall": "For each offset in 0..<w: slide word by word; unknown → reset; over-used → drop from left; m words → record left and drop one.",
}

PROBLEMS = [MAX_AVG, MAX_VOWELS, MAX_DISTINCT, FIND_ANAGRAMS, PERMUTATION, CARD_POINTS, CONCAT_WORDS]
