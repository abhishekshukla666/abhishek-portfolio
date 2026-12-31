# AM-600 additions to Topic 02 · Strings.

NEW = [
# ───────────────────────── Reverse String
{
 "id": "reverse-string", "lc": 344, "title": "Reverse String", "diff": "Easy",
 "tags": ["Two pointers", "In place"], "tech": "Swap from both ends",
 "problem": ["Reverse an array of characters <b>in place</b> with O(1) extra memory.",
             "Like two people swapping cards from opposite ends of a row and walking towards each other until they meet."],
 "bullets": ["1 ≤ n ≤ 10⁵; printable ASCII.", "Input is <code>inout [Character]</code>."],
 "example": "Input:  [\"h\",\"e\",\"l\",\"l\",\"o\"]\nOutput: [\"o\",\"l\",\"l\",\"e\",\"h\"]",
 "example_note": "The middle 'l' stays put.",
 "approaches": [
  {"tier": "Copy", "title": "Build a reversed copy", "time": "O(n)", "space": "O(n)",
   "intuition": "make a reversed array and assign it back.",
   "steps": ["<code>s = Array(s.reversed())</code>."],
   "note": "Breaks the O(1) memory rule.",
   "code": """func reverseString(_ s: inout [Character]) {
    s = Array(s.reversed())  // builds a second array
}"""},
  {"tier": "Recursion", "title": "Swap the ends, recurse inward", "time": "O(n)", "space": "O(n) stack",
   "intuition": "swap the outermost pair, then reverse the inside the same way.",
   "steps": ["<code>l &gt;= r</code> → stop.", "Swap, recurse on <code>l + 1, r - 1</code>."],
   "note": "n/2 stack frames: 50,000 for the largest input.",
   "code": """func reverseString(_ s: inout [Character]) {
    func helper(_ l: Int, _ r: Int) {
        guard l < r else { return }
        s.swapAt(l, r)
        helper(l + 1, r - 1)
    }
    helper(0, s.count - 1)
}"""},
  {"tier": "Optimal", "title": "Two pointers", "time": "O(n)", "space": "O(1)",
   "intuition": "the same swaps in a loop: l from the left, r from the right, until they meet.",
   "steps": ["<code>swapAt(l, r)</code>.", "l += 1, r −= 1 while <code>l &lt; r</code>."],
   "note": "Exactly what <code>s.reverse()</code> does.",
   "code": """func reverseString(_ s: inout [Character]) {
    var l = 0, r = s.count - 1
    while l < r {
        s.swapAt(l, r)
        l += 1
        r -= 1
    }
}""",
   "why": "<b>Swift detail:</b> a nested function may capture an <code>inout</code> parameter as long as it doesn't escape, which is why version 2 compiles. In real code, <code>s.reverse()</code> is the answer; write the loop to show you know what it does."},
 ],
 "dry": {"intro": "s = <code>[h, e, l, l, o]</code> · approach 3",
  "headers": ["l", "r", "Swap", "Array after"],
  "rows": [["0","4","h ↔ o","[o, e, l, l, h]"],["1","3","e ↔ l","[o, l, l, e, h]"],["2","2","l == r → stop","[o, l, l, e, h] ✓"]],
  "hit": 2, "note": "n / 2 swaps, rounded down."},
 "side": [["Reversed copy", "O(n)", "O(n)", "Not allowed here"],
          ["Recursion", "O(n)", "O(n) stack", "Shows the idea"],
          ["Two pointers", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Reverse or mirror in place → <b>two pointers from both ends</b>.",
 "edges": "One character · even vs odd length (the loop condition <code>l &lt; r</code> handles both) · empty input.",
 "related": "#541 Reverse String II · #345 Reverse Vowels of a String · #151 Reverse Words in a String",
 "recall": "l = 0, r = n − 1; swap and move inward while l < r. O(n), O(1).",
},
# ───────────────────────── Length of Last Word
{
 "id": "length-of-last-word", "lc": 58, "title": "Length of Last Word", "diff": "Easy",
 "tags": ["Scan from the right", "No copy"], "tech": "Scan from the right",
 "problem": ["<code>s</code> holds words and spaces. Return the length of the <b>last word</b>.",
             "Like reading the last word on a line that may end in trailing spaces: start at the end, skip the blanks, count letters until the next blank."],
 "bullets": ["1 ≤ n ≤ 10⁴; letters and spaces; at least one word.", "Trailing spaces are allowed."],
 "example": "Input:  \"Hello World\"\nOutput: 5\n\nInput:  \"   fly me   to   the moon  \"\nOutput: 4",
 "example_note": "\"moon\": the two trailing spaces are skipped.",
 "approaches": [
  {"tier": "Built-ins", "title": "Split and take the last", "time": "O(n)", "space": "O(n)",
   "intuition": "<code>split</code> drops empty pieces, so the last piece is the last word.",
   "steps": ["<code>s.split(separator: \" \").last!.count</code>."],
   "note": "Builds every word just to read one.",
   "code": """func lengthOfLastWord(_ s: String) -> Int {
    s.split(separator: " ").last!.count
}"""},
  {"tier": "Better", "title": "Scan left to right", "time": "O(n)", "space": "O(1)",
   "intuition": "count the current word; a space resets it, but remember the last non-zero length.",
   "steps": ["Space → <code>length = 0</code>.", "Letter → <code>length += 1</code>, <code>last = length</code>."],
   "note": "Reads the whole string.",
   "code": """func lengthOfLastWord(_ s: String) -> Int {
    var length = 0, last = 0
    for ch in s {
        if ch == " " {
            length = 0
        } else {
            length += 1
            last = length
        }
    }
    return last
}"""},
  {"tier": "Optimal", "title": "Scan from the right", "time": "O(k + t)", "space": "O(1)",
   "intuition": "walk backwards: skip trailing spaces, count letters, stop at the first space after the word. Reads only the last word and the spaces after it.",
   "steps": ["Letter → length += 1.", "Space after letters → stop."],
   "note": "k = last word length, t = trailing spaces.",
   "code": """func lengthOfLastWord(_ s: String) -> Int {
    var length = 0
    for ch in s.reversed() {
        if ch != " " {
            length += 1
        } else if length > 0 {
            break  // the word has ended
        }
    }
    return length
}""",
   "why": "<b>Swift detail:</b> <code>s.reversed()</code> on a String is a lazy <code>ReversedCollection</code>: it walks the original backwards without copying. <code>Array(s).reversed()</code> would copy all n characters first."},
 ],
 "dry": {"intro": "s = <code>\"fly me to the moon  \"</code> · approach 3, reading from the right",
  "headers": ["Character", "Action", "length"],
  "rows": [["space","skip (no letters yet)","0"],["space","skip","0"],["n","count","1"],["o","count","2"],["o","count","3"],["m","count","4"],["space","word ended → stop","4 ✓"]],
  "hit": 6, "note": "Only 7 of 20 characters are read."},
 "side": [["Split", "O(n)", "O(n)", "Quickest to write"],
          ["Scan left to right", "O(n)", "O(1)", "Simple"],
          ["Scan from the right", "O(k + t)", "O(1)", "Default answer"]],
 "trigger": "Something about the <b>end</b> of a string → scan <b>backwards</b> and stop early.",
 "edges": "Trailing spaces · a single word with no spaces · a one-letter last word · leading spaces don't matter.",
 "related": "#151 Reverse Words in a String · #434 Number of Segments in a String · #2114 Maximum Number of Words Found in Sentences",
 "recall": "Walk s.reversed(): skip spaces, count letters, stop at the next space. O(last word + trailing spaces).",
},
# ───────────────────────── Valid Palindrome II
{
 "id": "valid-palindrome-ii", "lc": 680, "title": "Valid Palindrome II", "diff": "Easy",
 "tags": ["Two pointers", "One skip"], "tech": "Two pointers, try both skips",
 "problem": ["Can <code>s</code> become a palindrome by deleting <b>at most one</b> character?",
             "Like proofreading a mirrored word with one typo allowed: compare from both ends, and at the first mismatch try removing either letter."],
 "bullets": ["1 ≤ n ≤ 10⁵; lowercase letters."],
 "example": "Input:  \"aba\"   → true\nInput:  \"abca\"  → true (delete 'b' or 'c')\nInput:  \"abc\"   → false",
 "example_note": "Only one deletion is allowed.",
 "approaches": [
  {"title": "Try deleting each character", "time": "O(n²)", "space": "O(n)",
   "intuition": "if s is already a palindrome, done. Otherwise remove each character in turn and test.",
   "steps": ["Palindrome already → true.", "For each i: remove it, test."],
   "note": "n copies of n characters.",
   "code": """func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    if a.elementsEqual(a.reversed()) { return true }
    for i in a.indices {
        var b = a
        b.remove(at: i)
        if b.elementsEqual(b.reversed()) { return true }
    }
    return false
}"""},
  {"title": "Two pointers, slice the rest", "time": "O(n)", "space": "O(n)",
   "intuition": "everything before the first mismatch already matches. At the mismatch, test the two possible leftovers: skip the left character, or skip the right one.",
   "steps": ["Move l and r inward while they match.", "Mismatch → copy both leftovers.", "Either is a palindrome → true."],
   "note": "Copies the leftovers into new arrays.",
   "code": """func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] {
            let skipL = Array(a[(l + 1)...r])
            let skipR = Array(a[l...(r - 1)])
            return skipL.elementsEqual(skipL.reversed())
                || skipR.elementsEqual(skipR.reversed())
        }
        l += 1
        r -= 1
    }
    return true
}"""},
  {"title": "Two pointers + index helper", "time": "O(n)", "space": "O(1) extra",
   "intuition": "the same idea, but check the two leftovers by index range instead of copying them.",
   "steps": ["First mismatch at (l, r).", "<code>isPal(l + 1, r) || isPal(l, r - 1)</code>."],
   "note": "Each character is compared at most about three times.",
   "code": """func validPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] {
            return isPal(a, l + 1, r) || isPal(a, l, r - 1)
        }
        l += 1
        r -= 1
    }
    return true
}

private func isPal(_ a: [UInt8], _ lo: Int, _ hi: Int) -> Bool {
    var l = lo, r = hi
    while l < r {
        if a[l] != a[r] { return false }
        l += 1
        r -= 1
    }
    return true
}""",
   "why": "<b>Why try both sides?</b> At a mismatch you can't know which character is the extra one. In \"cbbcc\", skipping the left 'b' fails but skipping the right 'c' works."},
 ],
 "dry": {"intro": "s = <code>\"cbbcc\"</code> · approach 3",
  "headers": ["l", "r", "a[l]", "a[r]", "Action"],
  "rows": [["0","4","c","c","match"],["1","3","b","c","mismatch → isPal(2, 3) \"bc\" false; isPal(1, 2) \"bb\" true → true ✓"]],
  "hit": 1, "mono": [4], "note": "Only the second check succeeds, so both are needed."},
 "side": [["Delete each character", "O(n²)", "O(n)", "Opening answer only"],
          ["Two pointers + slices", "O(n)", "O(n)", "Clear"],
          ["Two pointers + index helper", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Palindrome with <b>one allowed fix</b> → two pointers; at the first mismatch, branch once and check both leftovers.",
 "edges": "Already a palindrome → true · mismatch at the very ends · both branches must be tried · length 1 or 2 → always true.",
 "related": "#125 Valid Palindrome · #1216 Valid Palindrome III (k deletions, DP) · #2330 Valid Palindrome IV",
 "recall": "Two pointers inward; at the first mismatch return isPal(l + 1, r) || isPal(l, r − 1). O(n), O(1).",
},
# ───────────────────────── Valid Anagram
{
 "id": "valid-anagram", "lc": 242, "title": "Valid Anagram", "diff": "Easy",
 "tags": ["Counting", "Fixed alphabet"], "tech": "Letter counts",
 "problem": ["Is <code>t</code> a rearrangement of the letters of <code>s</code>, using every letter exactly once?",
             "Like checking two Scrabble racks: same tiles, possibly in a different order."],
 "bullets": ["1 ≤ |s|, |t| ≤ 5 × 10⁴; lowercase letters.", "Follow-up: what if the input contains Unicode?"],
 "example": "Input:  s = \"anagram\", t = \"nagaram\"\nOutput: true\n\nInput:  s = \"rat\", t = \"car\"\nOutput: false",
 "example_note": "Same letters with the same counts → anagram.",
 "approaches": [
  {"title": "Sort both", "time": "O(n log n)", "space": "O(n)",
   "intuition": "anagrams become identical once sorted.",
   "steps": ["<code>s.sorted() == t.sorted()</code>."],
   "note": "One line; the sort dominates.",
   "code": """func isAnagram(_ s: String, _ t: String) -> Bool {
    s.sorted() == t.sorted()
}"""},
  {"title": "Dictionary of counts", "time": "O(n)", "space": "O(k)",
   "intuition": "count the letters of s, subtract the letters of t; a count going negative means t has a letter s doesn't.",
   "steps": ["Lengths differ → false.", "Count s up, t down.", "Negative → false."],
   "note": "Works for any Unicode text: the follow-up answer.",
   "code": """func isAnagram(_ s: String, _ t: String) -> Bool {
    guard s.count == t.count else { return false }
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    for ch in t {
        freq[ch, default: 0] -= 1
        if freq[ch]! < 0 { return false }
    }
    return true
}"""},
  {"title": "26 counters", "time": "O(n)", "space": "O(1)",
   "intuition": "with only lowercase letters, a fixed array of 26 counts replaces the dictionary.",
   "steps": ["<code>counts[ch - 'a'] += 1</code> for s.", "<code>-= 1</code> for t.", "All zero → true."],
   "note": "No hashing; the fastest for this input.",
   "code": """func isAnagram(_ s: String, _ t: String) -> Bool {
    guard s.utf8.count == t.utf8.count else { return false }
    var counts = [Int](repeating: 0, count: 26)
    let a = UInt8(ascii: "a")
    for ch in s.utf8 { counts[Int(ch - a)] += 1 }
    for ch in t.utf8 { counts[Int(ch - a)] -= 1 }
    return counts.allSatisfy { $0 == 0 }
}""",
   "why": "<b>Swift detail:</b> <code>s.count</code> counts grapheme clusters and is O(n); <code>s.utf8.count</code> is O(1) for native strings. For the Unicode follow-up, use version 2 with <code>Character</code> keys, so \"é\" written as one or two scalars still compares equal."},
 ],
 "dry": {"intro": "s = <code>\"anagram\"</code>, t = <code>\"nagaram\"</code> · approach 3, letters that appear",
  "headers": ["Letter", "Count in s", "Count in t", "Net"],
  "rows": [["a","3","3","0"],["g","1","1","0"],["m","1","1","0"],["n","1","1","0"],["r","1","1","0 → all zero → true ✓"]],
  "hit": 4, "note": "The other 21 counters stay 0."},
 "side": [["Sort both", "O(n log n)", "O(n)", "Quickest to write"],
          ["Dictionary", "O(n)", "O(k)", "Unicode follow-up"],
          ["26 counters", "O(n)", "O(1)", "Default for lowercase"]],
 "trigger": "\"Same characters, any order\" → compare <b>character counts</b>, not positions.",
 "edges": "Different lengths → false immediately · Unicode (use Character keys) · uppercase isn't in this alphabet.",
 "related": "#49 Group Anagrams · #438 Find All Anagrams in a String · #383 Ransom Note · #1657 Determine if Two Strings Are Close",
 "recall": "Lengths equal; count s up and t down in 26 slots; all zero → anagram. O(n), O(1). Unicode → [Character: Int].",
},
# ───────────────────────── Rotate String
{
 "id": "rotate-string", "lc": 796, "title": "Rotate String", "diff": "Easy",
 "tags": ["s + s", "KMP"], "tech": "goal inside s + s",
 "problem": ["Can <code>s</code> become <code>goal</code> after some number of <b>left shifts</b> (moving the first character to the end)?",
             "Like a word written around a bracelet: start reading at any bead. Writing the word twice in a row contains every possible starting point."],
 "bullets": ["1 ≤ |s|, |goal| ≤ 100; lowercase letters."],
 "example": "Input:  s = \"abcde\", goal = \"cdeab\"\nOutput: true\n\nInput:  s = \"abcde\", goal = \"abced\"\nOutput: false",
 "example_note": "\"abcdeabcde\" contains \"cdeab\" starting at index 2.",
 "approaches": [
  {"title": "Try every rotation", "time": "O(n²)", "space": "O(n)",
   "intuition": "shift s left one character at a time and compare with goal after each shift.",
   "steps": ["Lengths differ → false.", "n times: equal → true; shift left."],
   "note": "Each shift and each comparison is O(n).",
   "code": """func rotateString(_ s: String, _ goal: String) -> Bool {
    var a = Array(s)
    let g = Array(goal)
    guard a.count == g.count else { return false }
    for _ in 0..<a.count {
        if a == g { return true }
        a.append(a.removeFirst())  // shift left by one
    }
    return false
}"""},
  {"title": "Search in s + s", "time": "O(n²) worst", "space": "O(n)",
   "intuition": "every rotation of s appears inside <code>s + s</code>. So goal is a rotation exactly when lengths match and <code>s + s</code> contains goal.",
   "steps": ["Same length.", "<code>(s + s).contains(goal)</code>."],
   "note": "One line; the library search isn't guaranteed linear.",
   "code": """func rotateString(_ s: String, _ goal: String) -> Bool {
    s.count == goal.count && (s + s).contains(goal)
}"""},
  {"title": "KMP search in s + s", "time": "O(n)", "space": "O(n)",
   "intuition": "the same idea with a guaranteed linear search. The prefix table (lps) lets the pattern slide forward without re-reading the text.",
   "steps": ["Build <code>lps</code> for goal.", "Scan s + s, falling back with lps on a mismatch.", "Full match → true."],
   "note": "Same KMP as in First Occurrence, the next problem.",
   "code": """func rotateString(_ s: String, _ goal: String) -> Bool {
    let text = Array((s + s).utf8), pat = Array(goal.utf8)
    guard s.utf8.count == pat.count else { return false }
    var lps = [Int](repeating: 0, count: pat.count)
    var k = 0
    for i in pat.indices.dropFirst() {
        while k > 0 && pat[i] != pat[k] { k = lps[k - 1] }
        if pat[i] == pat[k] { k += 1 }
        lps[i] = k
    }
    var j = 0  // characters of pat matched so far
    for ch in text {
        while j > 0 && ch != pat[j] { j = lps[j - 1] }
        if ch == pat[j] { j += 1 }
        if j == pat.count { return true }
    }
    return false
}""",
   "why": "<b>Why check lengths?</b> s + s also contains every shorter piece of s: \"ab\" is inside \"abcabc\" but isn't a rotation of \"abc\". <b>Swift detail:</b> substring <code>contains</code> on String comes with Foundation, or the string-processing module from Swift 5.7."},
 ],
 "dry": {"intro": "s = <code>\"abcde\"</code>, goal = <code>\"cdeab\"</code> · approach 1",
  "headers": ["Shifts", "s after shifting", "Equals goal?"],
  "rows": [["0","abcde","no"],["1","bcdea","no"],["2","cdeab","yes → true ✓"]],
  "hit": 2, "note": "Approach 2 finds the same thing at once: \"abcdeabcde\" contains \"cdeab\" at index 2."},
 "side": [["Every rotation", "O(n²)", "O(n)", "Opening answer"],
          ["s + s contains", "O(n²) worst", "O(n)", "Neat one-liner"],
          ["KMP in s + s", "O(n)", "O(n)", "Guaranteed linear"]],
 "trigger": "\"Is one a <b>rotation</b> (cyclic shift) of the other\" → search for it in <b>s + s</b>.",
 "edges": "Different lengths → false (s + s contains shorter strings) · s == goal → true (zero shifts) · repeated patterns like \"aaaa\".",
 "related": "#28 Find the Index of the First Occurrence · #459 Repeated Substring Pattern · #189 Rotate Array",
 "recall": "Same length and (s + s) contains goal. For guaranteed O(n), search with KMP.",
},
# ───────────────────────── Longest Palindrome
{
 "id": "longest-palindrome", "lc": 409, "title": "Longest Palindrome", "diff": "Easy",
 "tags": ["Counting", "Pairs + centre"], "tech": "Pairs plus one centre",
 "problem": ["Using the letters of <code>s</code> (case-sensitive), how long is the <b>longest palindrome</b> you can build?",
             "Like seating guests in mirrored pairs on both sides of a table: every pair fits, and one leftover guest can take the head seat in the middle."],
 "bullets": ["1 ≤ n ≤ 2000; upper- and lowercase letters.", "\"Aa\" is not a pair: case matters."],
 "example": "Input:  \"abccccdd\"\nOutput: 7\n\nInput:  \"a\"\nOutput: 1",
 "example_note": "\"dccaccd\": two pairs of c, one pair of d, and 'a' in the centre.",
 "approaches": [
  {"title": "Count, then add pairs", "time": "O(n)", "space": "O(k)",
   "intuition": "every pair of a letter can go on both sides. If any letter has an odd count, one extra letter can sit in the centre.",
   "steps": ["Count letters.", "Add <code>count / 2 * 2</code> for each.", "+1 if any count was odd."],
   "note": "k = distinct letters (at most 52).",
   "code": """func longestPalindrome(_ s: String) -> Int {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    var length = 0, hasOdd = false
    for count in freq.values {
        length += count / 2 * 2
        if count % 2 == 1 { hasOdd = true }
    }
    return length + (hasOdd ? 1 : 0)
}"""},
  {"title": "Pair up with a Set", "time": "O(n)", "space": "O(k)",
   "intuition": "keep the letters still waiting for a partner. A letter already waiting forms a pair; otherwise it starts waiting.",
   "steps": ["In the Set → remove it, pairs += 1.", "Else → insert it.", "2 · pairs, +1 if anything is left waiting."],
   "note": "One pass, no counting step.",
   "code": """func longestPalindrome(_ s: String) -> Int {
    var unpaired = Set<Character>()
    var pairs = 0
    for ch in s {
        if unpaired.remove(ch) != nil {
            pairs += 1
        } else {
            unpaired.insert(ch)
        }
    }
    return 2 * pairs + (unpaired.isEmpty ? 0 : 1)
}"""},
  {"title": "128 counters and a formula", "time": "O(n)", "space": "O(1)",
   "intuition": "each letter with an odd count loses one copy, except that one of them can keep its copy as the centre. So the answer is n minus (odd counts − 1).",
   "steps": ["Count ASCII bytes.", "<code>odd</code> = letters with odd counts.", "<code>n - max(0, odd - 1)</code>."],
   "note": "No hashing at all.",
   "code": """func longestPalindrome(_ s: String) -> Int {
    var counts = [Int](repeating: 0, count: 128)
    for ch in s.utf8 { counts[Int(ch)] += 1 }
    var odd = 0
    for c in counts where c % 2 == 1 { odd += 1 }
    return s.utf8.count - max(0, odd - 1)
}""",
   "why": "<b>Why <code>max(0, odd - 1)</code>?</b> With no odd counts nothing is dropped; with k odd counts, k − 1 of them drop one letter and the last one becomes the centre."},
 ],
 "dry": {"intro": "s = <code>\"abccccdd\"</code> · approach 3",
  "headers": ["Letter", "Count", "Odd?", "Used"],
  "rows": [["a","1","yes","0 (or centre)"],["b","1","yes","0 (or centre)"],["c","4","no","4"],["d","2","no","2"],["total","n = 8","odd = 2","8 − (2 − 1) = 7 ✓"]],
  "hit": 4, "note": "One of a and b becomes the centre; the other is dropped."},
 "side": [["Count + pairs", "O(n)", "O(k)", "Clear"],
          ["Set pairing", "O(n)", "O(k)", "One pass"],
          ["128 counters + formula", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Build a palindrome from these letters\" → only <b>parities of counts</b> matter: pairs go on both sides, one odd letter in the centre.",
 "edges": "All letters the same → n · case-sensitive (\"Aa\" → 1) · a single letter → 1 · no odd counts → n.",
 "related": "#5 Longest Palindromic Substring · #266 Palindrome Permutation · #2131 Longest Palindrome by Concatenating Two Letter Words",
 "recall": "Answer = n − max(0, odd − 1), where odd is the number of letters with an odd count. O(n), O(1).",
},
# ───────────────────────── Find the Index of the First Occurrence
{
 "id": "first-occurrence", "lc": 28, "title": "Find the Index of the First Occurrence in a String", "diff": "Easy",
 "tags": ["KMP", "Rabin–Karp"], "tech": "KMP prefix table",
 "problem": ["Return the index where <code>needle</code> first appears in <code>haystack</code>, or −1 if it doesn't.",
             "Like finding a phrase in a book: you could restart at every position, or be clever and use what you've already read to skip ahead."],
 "bullets": ["1 ≤ |haystack|, |needle| ≤ 10⁴; lowercase letters."],
 "example": "Input:  haystack = \"sadbutsad\", needle = \"sad\"\nOutput: 0\n\nInput:  haystack = \"leetcode\", needle = \"leeto\"\nOutput: -1",
 "example_note": "\"sad\" appears at 0 and 6; the first is returned.",
 "approaches": [
  {"title": "Try every start", "time": "O(n·m)", "space": "O(n + m)",
   "intuition": "at each start i, compare needle character by character; stop at the first mismatch.",
   "steps": ["For i in 0…n − m.", "Match all m characters → return i."],
   "note": "Fine for these limits; bad for \"aaaa…ab\" patterns.",
   "code": """func strStr(_ haystack: String, _ needle: String) -> Int {
    let h = Array(haystack.utf8), n = Array(needle.utf8)
    guard n.count <= h.count else { return -1 }
    for i in 0...(h.count - n.count) {
        var j = 0
        while j < n.count && h[i + j] == n[j] { j += 1 }
        if j == n.count { return i }
    }
    return -1
}"""},
  {"title": "Rabin–Karp rolling hash", "time": "O(n + m) avg", "space": "O(n + m)",
   "intuition": "hash the needle and each window of the same length. Sliding the window updates the hash in O(1). Only compare characters when the hashes match.",
   "steps": ["Hash needle and the first window.", "Equal hashes → confirm character by character.", "Roll: drop the left byte, add the next."],
   "note": "Worst case O(n·m) with many hash collisions.",
   "code": """func strStr(_ haystack: String, _ needle: String) -> Int {
    let h = Array(haystack.utf8), p = Array(needle.utf8)
    let m = p.count
    guard m <= h.count else { return -1 }
    let base = 256, mod = 1_000_000_007
    var high = 1  // base^(m - 1) % mod
    for _ in 1..<m { high = high * base % mod }
    var hp = 0, hw = 0
    for i in 0..<m {
        hp = (hp * base + Int(p[i])) % mod
        hw = (hw * base + Int(h[i])) % mod
    }
    for i in 0...(h.count - m) {
        if hp == hw && h[i..<(i + m)].elementsEqual(p) {
            return i
        }
        if i + m < h.count {  // roll the window right
            hw = (hw - Int(h[i]) * high % mod + mod) % mod
            hw = (hw * base + Int(h[i + m])) % mod
        }
    }
    return -1
}"""},
  {"title": "KMP", "time": "O(n + m)", "space": "O(m)",
   "intuition": "<code>lps[i]</code> = length of the longest proper prefix of the needle that is also a suffix of <code>needle[0...i]</code>. On a mismatch, jump back to <code>lps[j - 1]</code> instead of restarting: the text is never re-read.",
   "steps": ["Build <code>lps</code> in O(m).", "Scan the haystack; mismatch → <code>j = lps[j - 1]</code>.", "<code>j == m</code> → return <code>i - m + 1</code>."],
   "note": "Guaranteed linear.",
   "code": """func strStr(_ haystack: String, _ needle: String) -> Int {
    let text = Array(haystack.utf8), pat = Array(needle.utf8)
    var lps = [Int](repeating: 0, count: pat.count)
    var k = 0
    for i in pat.indices.dropFirst() {
        while k > 0 && pat[i] != pat[k] { k = lps[k - 1] }
        if pat[i] == pat[k] { k += 1 }
        lps[i] = k
    }
    var j = 0
    for (i, ch) in text.enumerated() {
        while j > 0 && ch != pat[j] { j = lps[j - 1] }
        if ch == pat[j] { j += 1 }
        if j == pat.count { return i - j + 1 }
    }
    return -1
}""",
   "why": "<b>In production:</b> <code>haystack.range(of: needle)</code> (Foundation) or <code>firstRange(of:)</code> (Swift 5.7+). Convert the String.Index to an offset with <code>haystack.distance(from:to:)</code>."},
 ],
 "dry": {"title": "6 · Dry run (building lps)", "intro": "needle = <code>\"aabaaac\"</code> · searching \"aabaaabaaac\" then finds it at index 4",
  "headers": ["i", "pat[i]", "k before", "lps[i]"],
  "rows": [["1","a","0","1"],["2","b","1","0 (fall back to 0)"],["3","a","0","1"],["4","a","1","2"],["5","a","2","2 (fall back, then extend)"],["6","c","2","0 → lps = [0,1,0,1,2,2,0] ✓"]],
  "hit": 5, "note": "During the search, a mismatch on 'c' after \"aabaaa\" jumps j back to lps[5] = 2 instead of restarting."},
 "side": [["Every start", "O(n·m)", "O(n + m)", "Fine for small inputs"],
          ["Rabin–Karp", "O(n + m) average", "O(n + m)", "Many patterns, or 2D search"],
          ["KMP", "O(n + m)", "O(m)", "Guaranteed linear"]],
 "trigger": "Find a pattern in a text with a <b>guaranteed bound</b> → KMP. Many patterns of one length, or substrings to compare by hash → rolling hash.",
 "edges": "Needle longer than haystack → −1 · needle at the very end · repeated prefixes (\"aaaa\") are KMP's best showcase · the hash subtraction needs <code>+ mod</code> to stay non-negative.",
 "related": "#796 Rotate String · #459 Repeated Substring Pattern · #214 Shortest Palindrome · #1392 Longest Happy Prefix",
 "recall": "KMP: lps[i] = longest prefix that is also a suffix of pat[0…i]. On mismatch j = lps[j − 1]; at j == m return i − m + 1. O(n + m).",
},
# ───────────────────────── One Edit Distance
{
 "id": "one-edit-distance", "lc": 161, "title": "One Edit Distance", "diff": "Medium",
 "tags": ["Two pointers", "Exactly one"], "tech": "First mismatch, then compare",
 "problem": ["Return <code>true</code> if <code>s</code> and <code>t</code> are <b>exactly one</b> edit apart: insert one character, delete one, or replace one.",
             "Like comparing two drafts of a sentence: line them up, find the first difference, and check that everything after it lines up again."],
 "bullets": ["0 ≤ |s|, |t| ≤ 10⁴; letters, digits and symbols.", "LeetCode Premium. Equal strings are zero edits apart → false."],
 "example": "Input:  s = \"ab\", t = \"acb\"  → true (insert c)\nInput:  s = \"cab\", t = \"ad\"  → false\nInput:  s = \"1203\", t = \"1213\" → true (replace)",
 "example_note": "Lengths may differ by at most one.",
 "approaches": [
  {"title": "Full edit distance", "time": "O(m·n)", "space": "O(n)",
   "intuition": "compute the edit distance with the classic DP (two rows), and check it equals 1.",
   "steps": ["<code>cur[j + 1]</code> = diagonal if equal, else 1 + min of the three neighbours.", "Answer: distance == 1."],
   "note": "Solves a much bigger problem than asked.",
   "code": """func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    let a = Array(s), b = Array(t)
    var prev = Array(0...b.count)
    for i in 0..<a.count {
        var cur = [i + 1] + [Int](repeating: 0, count: b.count)
        for j in 0..<b.count {
            cur[j + 1] = a[i] == b[j]
                ? prev[j]
                : 1 + min(prev[j], prev[j + 1], cur[j])
        }
        prev = cur
    }
    return prev[b.count] == 1
}"""},
  {"title": "Two pointers with an edit counter", "time": "O(n)", "space": "O(n) bytes",
   "intuition": "walk both strings together. On a mismatch, count an edit and step past it the way the lengths dictate: skip in the longer string, or in both if they're the same length.",
   "steps": ["Match → advance both.", "Mismatch → edits += 1; more than 1 → false.", "Add leftover characters as edits; answer edits == 1."],
   "note": "Handles the end-of-string case through the leftovers.",
   "code": """func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    guard abs(a.count - b.count) <= 1 else { return false }
    var i = 0, j = 0, edits = 0
    while i < a.count && j < b.count {
        if a[i] == b[j] { i += 1; j += 1; continue }
        edits += 1
        if edits > 1 { return false }
        if a.count > b.count { i += 1 }       // delete from s
        else if a.count < b.count { j += 1 }  // insert into s
        else { i += 1; j += 1 }               // replace
    }
    edits += (a.count - i) + (b.count - j)    // leftover tail
    return edits == 1
}"""},
  {"title": "First mismatch, compare the rest", "time": "O(n)", "space": "O(n) bytes",
   "intuition": "make <code>a</code> the shorter string. At the first mismatch, the rest must line up: same lengths → compare after i in both; otherwise compare <code>a[i...]</code> with <code>b[(i + 1)...]</code>. No mismatch → b must have exactly one extra character at the end.",
   "steps": ["Swap so a is shorter; length gap ≤ 1.", "First i with <code>a[i] != b[i]</code> → compare the tails.", "No mismatch → <code>a.count + 1 == b.count</code>."],
   "note": "Slices are views, so the tail comparison copies nothing.",
   "code": """func isOneEditDistance(_ s: String, _ t: String) -> Bool {
    var a = Array(s.utf8), b = Array(t.utf8)
    if a.count > b.count { swap(&a, &b) }  // a is shorter
    guard b.count - a.count <= 1 else { return false }
    for i in a.indices where a[i] != b[i] {
        if a.count == b.count {  // replace
            return a[(i + 1)...].elementsEqual(b[(i + 1)...])
        }
        return a[i...].elementsEqual(b[(i + 1)...])  // insert
    }
    return a.count + 1 == b.count  // extra char at the end
}""",
   "why": "<b>Why is equal → false?</b> \"Exactly one\" edit: identical strings are zero edits apart, and the final line returns false for them because the lengths are equal."},
 ],
 "dry": {"intro": "s = <code>\"ab\"</code>, t = <code>\"acb\"</code> · approach 3",
  "headers": ["i", "a[i]", "b[i]", "Action"],
  "rows": [["0","a","a","match"],["1","b","c","mismatch, lengths differ → compare a[1...] \"b\" with b[2...] \"b\" → equal → true ✓"]],
  "hit": 1, "mono": [3], "note": "The extra 'c' in t is the one insertion."},
 "side": [["Edit distance DP", "O(m·n)", "O(n)", "General tool, too much here"],
          ["Two pointers + counter", "O(n)", "O(n) bytes", "Easy to extend to k edits"],
          ["First mismatch + tails", "O(n)", "O(n) bytes", "Default answer"]],
 "trigger": "\"Exactly / at most one edit\" → line the strings up, find the <b>first mismatch</b>, and require the rest to match.",
 "edges": "Equal strings → false · length gap ≥ 2 → false · the difference is the last character (\"ab\" vs \"abc\") · empty vs one character → true.",
 "related": "#72 Edit Distance · #583 Delete Operation for Two Strings · #1790 Check if One String Swap Can Make Strings Equal",
 "recall": "a = shorter. First mismatch i: same length → tails after i equal; else a[i…] == b[i + 1…]. No mismatch → b is one longer. O(n).",
},
# ───────────────────────── Count and Say
{
 "id": "count-and-say", "lc": 38, "title": "Count and Say", "diff": "Medium",
 "tags": ["Run-length", "Simulation"], "tech": "Run-length encode n − 1 times",
 "problem": ["Start with \"1\". Each next term <b>reads the previous one aloud</b> as runs: \"1211\" is \"one 1, one 2, two 1s\" → \"111221\". Return the nth term.",
             "Like describing a row of beads to someone on the phone: \"three red, one blue, two red\"."],
 "bullets": ["1 ≤ n ≤ 30.", "Terms grow by about 30% each step: the 30th has 4,462 characters."],
 "example": "n = 1 → \"1\"\nn = 2 → \"11\"\nn = 3 → \"21\"\nn = 4 → \"1211\"\nn = 5 → \"111221\"",
 "example_note": "Each term describes the one before it.",
 "approaches": [
  {"tier": "Recursion", "title": "Describe countAndSay(n − 1)", "time": "O(L)", "space": "O(L + n)",
   "intuition": "get the previous term recursively, then walk it in runs and write \"count + digit\" for each run.",
   "steps": ["n == 1 → \"1\".", "For each run <code>i..&lt;j</code>: append count and digit."],
   "note": "L = total length of all terms; each term is built once.",
   "code": """func countAndSay(_ n: Int) -> String {
    if n == 1 { return "1" }
    let prev = Array(countAndSay(n - 1))
    var result = ""
    var i = 0
    while i < prev.count {
        var j = i
        while j < prev.count && prev[j] == prev[i] { j += 1 }
        result += "\\(j - i)\\(prev[i])"
        i = j
    }
    return result
}"""},
  {"tier": "Iterative", "title": "Loop n − 1 times", "time": "O(L)", "space": "O(L)",
   "intuition": "the same run-length encoding in a loop, so there is no recursion stack.",
   "steps": ["<code>term = \"1\"</code>.", "n − 1 times: encode term into <code>next</code>."],
   "note": "Same work, no stack frames.",
   "code": """func countAndSay(_ n: Int) -> String {
    var term: [Character] = ["1"]
    for _ in 1..<n {
        var next: [Character] = []
        var i = 0
        while i < term.count {
            var j = i
            while j < term.count && term[j] == term[i] { j += 1 }
            next += Array(String(j - i))
            next.append(term[i])
            i = j
        }
        term = next
    }
    return String(term)
}"""},
  {"tier": "Optimal", "title": "Bytes and single-digit counts", "time": "O(L)", "space": "O(L)",
   "intuition": "a run in this sequence is never longer than 3, so each count is one digit. Work on ASCII bytes and append <code>48 + count</code> directly.",
   "steps": ["Reserve twice the current length.", "Append the count byte, then the digit byte."],
   "note": "Same O(L), with far fewer allocations.",
   "code": """func countAndSay(_ n: Int) -> String {
    var term: [UInt8] = [UInt8(ascii: "1")]
    for _ in 1..<n {
        var next: [UInt8] = []
        next.reserveCapacity(term.count * 2)
        var i = 0
        while i < term.count {
            var j = i
            while j < term.count && term[j] == term[i] { j += 1 }
            next.append(UInt8(48 + (j - i)))  // count is 1...3
            next.append(term[i])
            i = j
        }
        term = next
    }
    return String(decoding: term, as: UTF8.self)
}""",
   "why": "<b>Why at most 3?</b> A run of four equal digits would have to come from describing \"x x\" twice in a row, which itself would have been a longer run. Conway proved it; I also checked it for every term up to n = 30."},
 ],
 "dry": {"intro": "Building up to n = 5",
  "headers": ["n", "Previous term read aloud", "Term"],
  "rows": [["1","—","1"],["2","one 1","11"],["3","two 1s","21"],["4","one 2, one 1","1211"],["5","one 1, one 2, two 1s","111221 ✓"]],
  "hit": 4, "mono": [2], "note": "Each term only depends on the one before it."},
 "side": [["Recursion", "O(L)", "O(L + n)", "Mirrors the definition"],
          ["Iterative", "O(L)", "O(L)", "No stack"],
          ["Bytes + single digits", "O(L)", "O(L)", "Default answer"]],
 "trigger": "\"Describe the runs\" → <b>run-length encoding</b>: find each run <code>i..&lt;j</code> with an inner while loop.",
 "edges": "n = 1 → \"1\" (the loop runs zero times) · counts stay single digits · don't use string concatenation in a hot loop.",
 "related": "#443 String Compression · #271 Encode and Decode Strings · #1531 String Compression II",
 "recall": "term = \"1\"; repeat n − 1 times: for each run i..<j append (j − i) then the digit. O(total length).",
},
# ───────────────────────── Determine if Two Strings Are Close
{
 "id": "close-strings", "lc": 1657, "title": "Determine if Two Strings Are Close", "diff": "Medium",
 "tags": ["Counting", "Invariants"], "tech": "Same letters, same count multiset",
 "problem": ["Two operations are allowed, any number of times: <b>swap</b> any two characters, or <b>swap two letters everywhere</b> (every a becomes b and every b becomes a). Can <code>word1</code> become <code>word2</code>?",
             "Like relabelling paint tins: you can reorder the tins freely and swap two colour names on every tin, but you can't invent a new colour or change how many tins of each there are."],
 "bullets": ["1 ≤ lengths ≤ 10⁵; lowercase letters."],
 "example": "Input:  \"abc\", \"bca\"        → true\nInput:  \"a\", \"aa\"           → false\nInput:  \"cabbba\", \"abbccc\" → true",
 "example_note": "cabbba has counts {a: 2, b: 3, c: 1}; abbccc has {a: 1, b: 2, c: 3}. Same letters, same counts {1, 2, 3}.",
 "approaches": [
  {"title": "Dictionaries, keys and sorted counts", "time": "O(n + k log k)", "space": "O(k)",
   "intuition": "operation 1 means positions don't matter. Operation 2 can shuffle the counts among letters that are present. So both words need the same set of letters and the same multiset of counts.",
   "steps": ["Count both words.", "Same key sets?", "Same sorted counts?"],
   "note": "k = distinct letters.",
   "code": """func closeStrings(_ word1: String, _ word2: String) -> Bool {
    guard word1.count == word2.count else { return false }
    var f1: [Character: Int] = [:], f2: [Character: Int] = [:]
    for ch in word1 { f1[ch, default: 0] += 1 }
    for ch in word2 { f2[ch, default: 0] += 1 }
    return Set(f1.keys) == Set(f2.keys)
        && f1.values.sorted() == f2.values.sorted()
}"""},
  {"title": "26 counters, presence check, sort", "time": "O(n)", "space": "O(1)",
   "intuition": "the same two checks with fixed arrays: a letter must be used in both words or in neither, and the sorted 26 counts must match.",
   "steps": ["Count into two arrays of 26.", "Used in one word only → false.", "Compare the sorted arrays."],
   "note": "Sorting 26 numbers is constant time.",
   "code": """func closeStrings(_ word1: String, _ word2: String) -> Bool {
    let a = counts(word1), b = counts(word2)
    for i in 0..<26 where (a[i] == 0) != (b[i] == 0) {
        return false  // a letter used in only one word
    }
    return a.sorted() == b.sorted()
}

private func counts(_ w: String) -> [Int] {
    var c = [Int](repeating: 0, count: 26)
    for ch in w.utf8 { c[Int(ch) - 97] += 1 }
    return c
}"""},
  {"title": "Count of counts, no sort", "time": "O(n)", "space": "O(1)",
   "intuition": "instead of sorting, count how many letters have each count in word1 and cancel them with word2. Everything cancelling to 0 means the count multisets match.",
   "steps": ["Presence check as before.", "+1 per count in word1, −1 per count in word2.", "All zero → true."],
   "note": "Shows the multiset comparison directly.",
   "code": """func closeStrings(_ word1: String, _ word2: String) -> Bool {
    let a = counts(word1), b = counts(word2)
    var countOfCounts: [Int: Int] = [:]
    for i in 0..<26 {
        if (a[i] == 0) != (b[i] == 0) { return false }
        countOfCounts[a[i], default: 0] += 1
        countOfCounts[b[i], default: 0] -= 1
    }
    return countOfCounts.values.allSatisfy { $0 == 0 }
}""",
   "why": "<b>Why these two checks are enough:</b> operation 1 sorts the letters any way you like; operation 2 swaps the counts of two present letters, and repeated swaps give any permutation of counts. Neither can add a letter or change the multiset of counts."},
 ],
 "dry": {"intro": "word1 = <code>\"cabbba\"</code>, word2 = <code>\"abbccc\"</code>",
  "headers": ["Letter", "Count in word1", "Count in word2"],
  "rows": [["a","2","1"],["b","3","2"],["c","1","3"],["check","letters {a, b, c} in both; counts {1, 2, 3} in both","→ true ✓"]],
  "hit": 3, "mono": [9], "note": "Swap the names a ↔ c, then b ↔ a, then reorder: word1 becomes word2."},
 "side": [["Dictionaries", "O(n)", "O(k)", "Works for any alphabet"],
          ["26 counters + sort", "O(n)", "O(1)", "Default answer"],
          ["Count of counts", "O(n)", "O(1)", "No sort"]],
 "trigger": "\"Can A be transformed into B with these operations\" → find what the operations <b>can't change</b> (invariants) and compare those.",
 "edges": "Different lengths → false · same counts but different letters (\"aab\" vs \"bbc\" passes counts but fails the letter check... and \"a\" vs \"b\" fails it) · one letter only.",
 "related": "#242 Valid Anagram · #451 Sort Characters by Frequency · #1347 Minimum Number of Steps to Make Two Strings Anagram",
 "recall": "Same set of letters AND same multiset of letter counts. 26 counters, presence check, compare sorted counts. O(n).",
},
# ───────────────────────── Add Bold Tag in String
{
 "id": "add-bold-tag", "lc": 616, "title": "Add Bold Tag in String", "diff": "Medium",
 "tags": ["Mark + merge", "Trie"], "tech": "Furthest bold end",
 "problem": ["Wrap every substring of <code>s</code> that matches a word in <code>words</code> with <code>&lt;b&gt;</code> and <code>&lt;/b&gt;</code>. Overlapping or touching bold parts merge into one tag pair.",
             "Like highlighting search hits in a document: overlapping highlights become one continuous highlight."],
 "bullets": ["1 ≤ |s| ≤ 1000; 0 ≤ words.count ≤ 100; 1 ≤ word length ≤ 1000.", "LeetCode Premium. Same problem as #758 Bold Words in String."],
 "example": "Input:  s = \"aaabbcc\", words = [\"aaa\",\"aab\",\"bc\"]\nOutput: \"<b>aaabbc</b>c\"\n\nInput:  s = \"abcxyz123\", words = [\"abc\",\"123\"]\nOutput: \"<b>abc</b>xyz<b>123</b>\"",
 "example_note": "aaa (0–2), aab (1–3) and bc (4–5) overlap or touch, so they merge.",
 "approaches": [
  {"title": "Mark every matched character", "time": "O(n·W·L)", "space": "O(n)",
   "intuition": "for each start and each word that matches there, mark all its characters bold. Then open a tag where bold starts and close it where bold ends.",
   "steps": ["Each i, each word: <code>a[i...].starts(with: w)</code> → mark <code>i..&lt;i + |w|</code>.", "Build the output from the marks."],
   "note": "Overlapping matches mark the same characters many times.",
   "code": """func addBoldTag(_ s: String, _ words: [String]) -> String {
    let a = Array(s), ws = words.map { Array($0) }
    var bold = [Bool](repeating: false, count: a.count)
    for i in a.indices {
        for w in ws where a[i...].starts(with: w) {
            for k in i..<(i + w.count) { bold[k] = true }
        }
    }
    return wrap(a, bold)
}

func wrap(_ a: [Character], _ bold: [Bool]) -> String {
    var out = ""
    for i in a.indices {
        if bold[i] && (i == 0 || !bold[i - 1]) { out += "<b>" }
        out.append(a[i])
        let last = i == a.count - 1
        if bold[i] && (last || !bold[i + 1]) { out += "</b>" }
    }
    return out
}"""},
  {"title": "Track the furthest bold end", "time": "O(n·W·L)", "space": "O(n)",
   "intuition": "keep one number: <code>end</code>, the furthest point any match so far reaches. Character i is bold exactly when <code>i &lt; end</code>.",
   "steps": ["Each i: for each matching word, <code>end = max(end, i + |w|)</code>.", "<code>bold[i] = i &lt; end</code>.", "<code>wrap</code> as before."],
   "note": "No re-marking: merging overlaps is built in.",
   "code": """func addBoldTag(_ s: String, _ words: [String]) -> String {
    let a = Array(s), ws = words.map { Array($0) }
    var bold = [Bool](repeating: false, count: a.count)
    var end = 0  // bold reaches up to, not including, end
    for i in a.indices {
        for w in ws where a[i...].starts(with: w) {
            end = max(end, i + w.count)
        }
        bold[i] = i < end
    }
    return wrap(a, bold)
}"""},
  {"title": "Trie walk from each start", "time": "O(Σ|w| + n·L)", "space": "O(Σ|w|)",
   "intuition": "put all words in a trie. From each start, walk down the trie along s; every word ending on the way extends <code>end</code>. One walk checks all words at once.",
   "steps": ["Insert every word into the trie.", "From each i, follow s while the trie has the next character.", "Word end at j → <code>end = max(end, j)</code>."],
   "note": "L = longest word. Wins when there are many words.",
   "code": """final class TrieNode {
    var next: [Character: TrieNode] = [:]
    var isWord = false
}

func addBoldTag(_ s: String, _ words: [String]) -> String {
    let root = TrieNode()
    for w in words {
        var node = root
        for ch in w {
            if node.next[ch] == nil { node.next[ch] = TrieNode() }
            node = node.next[ch]!
        }
        node.isWord = true
    }
    let a = Array(s)
    var bold = [Bool](repeating: false, count: a.count)
    var end = 0
    for i in a.indices {
        var node = root, j = i
        while j < a.count, let child = node.next[a[j]] {
            node = child
            j += 1
            if node.isWord { end = max(end, j) }
        }
        bold[i] = i < end
    }
    return wrap(a, bold)  // wrap from version 1
}""",
   "why": "<b>Why does \"touching\" merge?</b> If one match ends at index 4 and the next starts at index 4, characters 3 and 4 are both bold, so <code>wrap</code> sees no gap and emits a single tag pair."},
 ],
 "dry": {"intro": "s = <code>\"aaabbcc\"</code>, words = [aaa, aab, bc] · approach 2",
  "headers": ["i", "s[i]", "Matches starting here", "end", "Bold?"],
  "rows": [["0","a","aaa","3","yes"],["1","a","aab","4","yes"],["2","a","—","4","yes"],["3","b","—","4","yes"],["4","b","bc","6","yes"],["5","c","—","6","yes"],["6","c","—","6","no → &lt;b&gt;aaabbc&lt;/b&gt;c ✓"]],
  "hit": 6, "mono": [3], "note": "end only grows, so overlapping matches merge automatically."},
 "side": [["Mark every character", "O(n·W·L)", "O(n)", "Most direct"],
          ["Furthest end", "O(n·W·L)", "O(n)", "Default answer"],
          ["Trie walk", "O(Σ|w| + n·L)", "O(Σ|w|)", "Many words"]],
 "trigger": "Highlight or merge <b>overlapping matches</b> → keep the furthest covered end (interval merging in one pass). Many patterns → a trie.",
 "edges": "No words → s unchanged · matches that only touch still merge · a word longer than s · duplicate words.",
 "related": "#758 Bold Words in String · #56 Merge Intervals · #208 Implement Trie · #1032 Stream of Characters",
 "recall": "end = furthest index any match reaches; bold[i] = i < end. Open a tag where bold starts, close where it ends. Trie for many words.",
},
# ───────────────────────── Text Justification
{
 "id": "text-justification", "lc": 68, "title": "Text Justification", "diff": "Hard",
 "tags": ["Greedy packing", "Simulation"], "tech": "Greedy lines, divide the spaces",
 "problem": ["Lay out <code>words</code> in lines of exactly <code>maxWidth</code> characters. Put as many words as fit on each line. Spread the spaces <b>as evenly as possible</b>, giving extra spaces to the <b>left</b> gaps. The last line, and any line with one word, is left-justified and padded on the right.",
             "Like a newspaper column: every line ends flush with the right edge, except the last line of the paragraph."],
 "bullets": ["1 ≤ words.count ≤ 300; 1 ≤ word length ≤ 20 ≤ maxWidth ≤ 100.", "Every word fits on a line by itself."],
 "example": "words = [\"This\",\"is\",\"an\",\"example\",\"of\",\"text\",\"justification.\"]\nmaxWidth = 16\n\n\"This    is    an\"\n\"example  of text\"\n\"justification.  \"",
 "example_note": "Line 2 has 3 spaces for 2 gaps: the left gap gets the extra one.",
 "approaches": [
  {"tier": "Simulation", "title": "Pack greedily, hand out spaces one by one", "time": "O(n·W)", "space": "O(W)",
   "intuition": "fill a line while the next word still fits with single spaces. Then give the leftover spaces to the gaps one at a time, left to right, round and round.",
   "steps": ["Pack: letters + word + gaps ≤ maxWidth.", "Not the last line: deal spare spaces round-robin.", "Pad the end to maxWidth."],
   "note": "Easy to follow; the round-robin loop is the slow part.",
   "code": """func fullJustify(_ words: [String], _ maxWidth: Int) -> [String] {
    var result: [String] = []
    var i = 0
    while i < words.count {
        var j = i, letters = 0
        while j < words.count {
            let gaps = j - i  // one space before each extra word
            if letters + words[j].count + gaps > maxWidth { break }
            letters += words[j].count
            j += 1
        }
        var gaps = [Int](repeating: 1, count: j - i - 1)
        var spare = maxWidth - letters - gaps.count
        if j < words.count && !gaps.isEmpty {
            var k = 0
            while spare > 0 {  // deal spaces left to right
                gaps[k] += 1
                spare -= 1
                k = (k + 1) % gaps.count
            }
        }
        var line = ""
        for k in i..<j {
            line += words[k]
            if k - i < gaps.count {
                line += String(repeating: " ", count: gaps[k - i])
            }
        }
        line += String(repeating: " ", count: maxWidth - line.count)
        result.append(line)
        i = j
    }
    return result
}"""},
  {"tier": "Optimal", "title": "Pack greedily, divide the spaces", "time": "O(n·W)", "space": "O(W)",
   "intuition": "the same packing, but compute the spacing directly: <code>each = spaces / gaps</code>, and the first <code>spaces % gaps</code> gaps get one more.",
   "steps": ["Pack the line.", "Last line or one word → single spaces, pad right.", "Else gap g gets <code>each + (g &lt; extra ? 1 : 0)</code>."],
   "note": "Each line is built in one pass.",
   "code": """func fullJustify(_ words: [String], _ maxWidth: Int) -> [String] {
    var result: [String] = []
    var i = 0
    while i < words.count {
        var j = i + 1, letters = words[i].count
        while j < words.count,
              letters + words[j].count + (j - i) <= maxWidth {
            letters += words[j].count
            j += 1
        }
        let gaps = j - i - 1
        var line = words[i]
        if j == words.count || gaps == 0 {  // left-justify
            for w in words[(i + 1)..<j] { line += " " + w }
            line += String(repeating: " ", count: maxWidth - line.count)
        } else {                            // spread evenly
            let spaces = maxWidth - letters
            let each = spaces / gaps, extra = spaces % gaps
            for g in 0..<gaps {
                let pad = each + (g < extra ? 1 : 0)
                line += String(repeating: " ", count: pad)
                line += words[i + 1 + g]
            }
        }
        result.append(line)
        i = j
    }
    return result
}""",
   "why": "<b>Why the packing test is <code>letters + word + (j − i)</code>:</b> with j − i words already on the line, adding one more needs j − i single spaces between them. Greedy packing is what the problem asks for, so no DP is needed."},
 ],
 "dry": {"intro": "The example above, maxWidth = 16 · approach 2",
  "headers": ["Line", "Words", "Letters", "Gaps", "Spaces: each + extra", "Result"],
  "rows": [["1","This, is, an","8","2","8 → 4 + 0","\"This    is    an\""],["2","example, of, text","13","2","3 → 1 + 1","\"example  of text\""],["3","justification. (last)","14","0","left-justify, pad 2","\"justification.  \" ✓"]],
  "hit": 2, "mono": [5], "note": "Line 2: the first gap gets 2 spaces, the second gets 1."},
 "side": [["Round-robin spaces", "O(n·W)", "O(W)", "Easy to reason about"],
          ["Divide the spaces", "O(n·W)", "O(W)", "Default answer"]],
 "trigger": "\"Fit as many as possible per line\" → <b>greedy packing</b>; spacing rules → integer <b>division and remainder</b>.",
 "edges": "The last line is left-justified · a single word on a non-last line pads right · extra spaces go to the left gaps · every line is exactly maxWidth long.",
 "related": "#1592 Rearrange Spaces Between Words · #2138 Divide a String Into Groups of Size k · #418 Sentence Screen Fitting",
 "recall": "Pack while letters + word + gaps fits. Last line or one word: single spaces, pad right. Else each = spaces / gaps, first spaces % gaps gaps get +1.",
},
]
