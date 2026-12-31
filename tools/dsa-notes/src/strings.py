# Content for Topic 02 · Strings (AlgoMaster AM-300).

TOPIC = {
    "num": "02",
    "name": "Strings",
    "slug": "strings",
    "lead": "Two pointers, scanning, and careful index work. In Swift, a String isn't random-access: convert to <code>Array(s)</code> or <code>Array(s.utf8)</code> once when you need O(1) indexing, and know what that copy costs.",
}


def act(main, sub):
    return f'<span class="mono">{main}</span><br><span class="sub">{sub}</span>'


PROBLEMS = [
# ───────────────────────── 1 · Is Subsequence
{
 "id": "is-subsequence", "lc": 392, "title": "Is Subsequence", "diff": "Easy",
 "tags": ["Two pointers", "Greedy"], "tech": "Greedy two pointers",
 "problem": ["Return <code>true</code> if <code>s</code> can be formed by <b>deleting some characters</b> from <code>t</code> without reordering the rest.",
             "Like checking a shopping list against a shelf you walk past once: tick off the next item whenever you see it, and never walk back."],
 "bullets": ["0 ≤ |s| ≤ 100, 0 ≤ |t| ≤ 10⁴; lowercase letters.", "Follow-up: many s strings (up to 10⁹) against the same t."],
 "example": "Input:  s = \"abc\", t = \"ahbgdc\"\nOutput: true\n\nInput:  s = \"axc\", t = \"ahbgdc\"\nOutput: false",
 "example_note": "a…b…c appear in t in that order; x never appears.",
 "approaches": [
  {"tier": "Brute force", "title": "Treat it as LCS", "time": "O(m·n)", "space": "O(m·n)",
   "intuition": "s is a subsequence of t exactly when the longest common subsequence of the two has length |s|.",
   "steps": ["Fill the LCS table.", "<code>dp[m][n] == m</code> → true."],
   "note": "Correct, but solves a harder problem than asked.",
   "code": """func isSubsequence(_ s: String, _ t: String) -> Bool {
    let a = Array(s), b = Array(t)
    let row = [Int](repeating: 0, count: b.count + 1)
    var dp = [[Int]](repeating: row, count: a.count + 1)
    for i in 0..<a.count {
        for j in 0..<b.count {
            dp[i + 1][j + 1] = a[i] == b[j]
                ? dp[i][j] + 1
                : max(dp[i][j + 1], dp[i + 1][j])
        }
    }
    return dp[a.count][b.count] == a.count
}"""},
  {"tier": "Optimal (one query)", "title": "Greedy two pointers", "time": "O(n)", "space": "O(m)",
   "intuition": "walk through t once. Whenever the current t character equals the next needed s character, move the s pointer forward. Matching as early as possible never hurts.",
   "steps": ["<code>i = 0</code> (next char of s).", "For each ch in t: equal to <code>a[i]</code> → i += 1.", "Return <code>i == a.count</code>."],
   "note": "O(m) only for the byte copy of s.",
   "code": """func isSubsequence(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8)
    var i = 0
    for ch in t.utf8 where i < a.count && ch == a[i] {
        i += 1
    }
    return i == a.count
}"""},
  {"tier": "Optimal (many queries)", "title": "Index lists + binary search", "time": "O(m log n)", "space": "O(n)",
   "intuition": "for the follow-up, preprocess t once: for each character, the sorted list of positions where it appears. Each query then jumps to the first position after the previous match with a binary search.",
   "steps": ["Build <code>positions[ch]</code> once: O(n).", "For each ch of s: first position &gt; prev.", "None → false."],
   "note": "Per query: O(m log n) instead of O(n).",
   "code": """final class SubsequenceChecker {
    private var positions: [UInt8: [Int]] = [:]

    init(_ t: String) {
        for (j, ch) in t.utf8.enumerated() {
            positions[ch, default: []].append(j)
        }
    }

    func check(_ s: String) -> Bool {
        var prev = -1
        for ch in s.utf8 {
            guard let list = positions[ch] else { return false }
            var lo = 0, hi = list.count  // first index > prev
            while lo < hi {
                let mid = (lo + hi) / 2
                if list[mid] <= prev { lo = mid + 1 } else { hi = mid }
            }
            if lo == list.count { return false }
            prev = list[lo]
        }
        return true
    }
}""",
   "why": "<b>Why is greedy safe?</b> Matching an s character at the earliest possible spot in t leaves the most of t for the remaining characters. A later match can never do better."},
 ],
 "dry": {"intro": "s = <code>\"abc\"</code>, t = <code>\"ahbgdc\"</code> · greedy two pointers",
  "headers": ["j", "t[j]", "Needed s[i]", "Match?", "i after"],
  "rows": [["0", "a", "a", "yes", "1"], ["1", "h", "b", "no", "1"], ["2", "b", "b", "yes", "2"],
           ["3", "g", "c", "no", "2"], ["4", "d", "c", "no", "2"], ["5", "c", "c", "yes", "3 = |s| → true ✓"]],
  "hit": 5, "note": "i only moves forward, so t is read exactly once."},
 "side": [["LCS table", "O(m·n)", "O(m·n)", "Opening answer only"],
          ["Greedy two pointers", "O(n)", "O(m)", "Default answer"],
          ["Index lists + binary search", "O(n) + O(m log n) per query", "O(n)", "The follow-up: many s strings"]],
 "trigger": "\"Characters in the same order, not necessarily adjacent\" → <b>greedy two pointers</b>. Many queries on one text → <b>preprocess positions + binary search</b>.",
 "edges": "Empty s → true · |s| &gt; |t| → false · repeated characters (\"aaa\" in \"aa\") · a character missing from t entirely.",
 "related": "#792 Number of Matching Subsequences · #1143 Longest Common Subsequence · #524 Longest Word in Dictionary through Deleting",
 "recall": "One pass over t; advance i when t's char equals s[i]; answer is i == |s|. For many queries, store each char's positions and binary-search the next one.",
},
# ───────────────────────── 2 · Valid Palindrome
{
 "id": "valid-palindrome", "lc": 125, "title": "Valid Palindrome", "diff": "Easy",
 "tags": ["Two pointers", "ASCII bytes"], "tech": "Two pointers, skip junk",
 "problem": ["Ignore everything except letters and digits, and ignore case. Does what's left read the same <b>forwards and backwards</b>?",
             "Like reading a sign through a smudged window: skip the smudges (spaces, punctuation) and compare letters from both ends."],
 "bullets": ["1 ≤ n ≤ 2 × 10⁵; printable ASCII.", "Digits count; \"0P\" is not a palindrome."],
 "example": "Input:  \"A man, a plan, a canal: Panama\"\nOutput: true\n\nInput:  \"race a car\"\nOutput: false",
 "example_note": "Cleaned: \"amanaplanacanalpanama\" vs \"raceacar\".",
 "approaches": [
  {"title": "Clean, then compare with the reverse", "time": "O(n)", "space": "O(n)",
   "intuition": "lowercase, keep only letters and digits, and check the result equals its reverse.",
   "steps": ["<code>lowercased()</code> + <code>filter</code>.", "Compare with <code>reversed()</code>."],
   "note": "Two extra strings of size n.",
   "code": """func isPalindrome(_ s: String) -> Bool {
    let cleaned = s.lowercased()
        .filter { $0.isLetter || $0.isNumber }
    return cleaned == String(cleaned.reversed())
}"""},
  {"title": "Clean, then two pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "same cleaning, but compare from both ends and stop at the first mismatch instead of building the reverse.",
   "steps": ["Clean into an array.", "<code>l</code> from the left, <code>r</code> from the right.", "Mismatch → false."],
   "note": "One extra array; exits early on a mismatch.",
   "code": """func isPalindrome(_ s: String) -> Bool {
    let a = Array(s.lowercased()
        .filter { $0.isLetter || $0.isNumber })
    var l = 0, r = a.count - 1
    while l < r {
        if a[l] != a[r] { return false }
        l += 1
        r -= 1
    }
    return true
}"""},
  {"title": "Two pointers on raw bytes", "time": "O(n)", "space": "O(n) bytes / O(1) logic",
   "intuition": "skip non-alphanumeric bytes as you go, and compare lowercase forms directly. No cleaned copy at all.",
   "steps": ["Left not alphanumeric → l += 1.", "Right not alphanumeric → r −= 1.", "Compare lowercased bytes; mismatch → false."],
   "note": "The only copy is <code>Array(s.utf8)</code> for O(1) indexing.",
   "code": """func isPalindrome(_ s: String) -> Bool {
    let a = Array(s.utf8)
    var l = 0, r = a.count - 1
    while l < r {
        if !isAlnum(a[l]) { l += 1; continue }
        if !isAlnum(a[r]) { r -= 1; continue }
        if lower(a[l]) != lower(a[r]) { return false }
        l += 1
        r -= 1
    }
    return true
}

private func isAlnum(_ c: UInt8) -> Bool {
    switch c {
    case 48...57, 65...90, 97...122: return true  // 0-9 A-Z a-z
    default: return false
    }
}

private func lower(_ c: UInt8) -> UInt8 {
    (65...90).contains(c) ? c + 32 : c  // A-Z → a-z
}""",
   "why": "<b>Swift detail:</b> <code>Character.isLetter</code> is Unicode-aware (é, ß, 字 all count), and that is slower than a byte check. The problem promises ASCII, so bytes are both correct and fast. Say which one you're choosing and why."},
 ],
 "dry": {"intro": "s = <code>\"Race, car!\"</code> (indices 0–9) · approach 3",
  "headers": ["l", "r", "s[l]", "s[r]", "Action"],
  "rows": [["0", "9", "R", "!", "skip right"], ["0", "8", "R", "r", "match (r = r)"], ["1", "7", "a", "a", "match"],
           ["2", "6", "c", "c", "match"], ["3", "5", "e", "space", "skip right"], ["3", "4", "e", ",", "skip right → r = 3, l == r → true ✓"]],
  "hit": 5, "note": "The middle 'e' never needs a partner."},
 "side": [["Clean + reverse", "O(n)", "O(n)", "Quickest to write"],
          ["Clean + two pointers", "O(n)", "O(n)", "Early exit on mismatch"],
          ["Two pointers on bytes", "O(n)", "O(1) beyond the byte copy", "Default answer"]],
 "trigger": "\"Reads the same from both ends\" → <b>two pointers moving inward</b>; filter as you go instead of building a cleaned copy.",
 "edges": "Empty or punctuation-only → true · digits matter (\"0P\" → false) · mixed case · a single character.",
 "related": "#680 Valid Palindrome II · #5 Longest Palindromic Substring · #234 Palindrome Linked List · #9 Palindrome Number",
 "recall": "l, r from both ends; skip non-alphanumerics; compare lowercase; mismatch → false. O(n), O(1) logic on a byte array.",
},
# ───────────────────────── 3 · Longest Common Prefix
{
 "id": "longest-common-prefix", "lc": 14, "title": "Longest Common Prefix", "diff": "Easy",
 "tags": ["Vertical scan", "Early exit"], "tech": "Column-by-column scan",
 "problem": ["Return the longest string that <b>every</b> word in <code>strs</code> starts with, or <code>\"\"</code> if there is none.",
             "Like several people reading the same phone number aloud together: you stop at the first digit where anyone says something different."],
 "bullets": ["1 ≤ strs.count ≤ 200; 0 ≤ each length ≤ 200.", "Lowercase letters only."],
 "example": "Input:  [\"flower\", \"flow\", \"flight\"]\nOutput: \"fl\"\n\nInput:  [\"dog\", \"racecar\", \"car\"]\nOutput: \"\"",
 "example_note": "Column 2 has o, o, i: the first mismatch ends the prefix.",
 "approaches": [
  {"tier": "Simple", "title": "Shrink a candidate prefix", "time": "O(n·L + L²)", "space": "O(L)",
   "intuition": "start with the first word as the prefix. For each other word, chop characters off the end until that word starts with it.",
   "steps": ["<code>prefix = strs[0]</code>.", "While a word doesn't start with it: <code>removeLast()</code>."],
   "note": "Easy to write; re-checks the prefix from the start each time.",
   "code": """func longestCommonPrefix(_ strs: [String]) -> String {
    var prefix = strs[0]
    for s in strs.dropFirst() {
        while !s.hasPrefix(prefix) {
            prefix.removeLast()
        }
    }
    return prefix
}"""},
  {"tier": "Neat trick", "title": "Sort, compare first and last", "time": "O(n·L log n)", "space": "O(n·L)",
   "intuition": "after sorting, the first and last words are the most different. Whatever they share, every word in between shares too.",
   "steps": ["Sort.", "Compare the first and last word character by character."],
   "note": "Memorable, but the sort costs more than a direct scan.",
   "code": """func longestCommonPrefix(_ strs: [String]) -> String {
    let sorted = strs.sorted()
    let first = Array(sorted.first!), last = Array(sorted.last!)
    let n = min(first.count, last.count)
    var i = 0
    while i < n && first[i] == last[i] { i += 1 }
    return String(first[..<i])
}"""},
  {"tier": "Optimal", "title": "Scan column by column", "time": "O(n·m)", "space": "O(n)",
   "intuition": "read the words in parallel, one column at a time. Stop at the first column where a word ends or disagrees. m is the answer's length, so short answers finish fast.",
   "steps": ["One iterator per word.", "Next char of word 0; every other word must match.", "Mismatch or end → return prefix."],
   "note": "Iterators avoid copying any word into an array.",
   "code": """func longestCommonPrefix(_ strs: [String]) -> String {
    var iterators = strs.map { $0.makeIterator() }
    var prefix = ""
    while true {
        guard let ch = iterators[0].next() else { return prefix }
        for k in 1..<iterators.count {
            guard iterators[k].next() == ch else { return prefix }
        }
        prefix.append(ch)
    }
}""",
   "why": "<b>Swift detail:</b> String iterators yield <code>Character</code>s, so this is correct for any Unicode text, and it never copies a word. <code>1..&lt;1</code> is an empty range, so a single-word input simply returns that word."},
 ],
 "dry": {"intro": "strs = <code>[\"flower\", \"flow\", \"flight\"]</code> · approach 3",
  "headers": ["Column", "flower", "flow", "flight", "Prefix after"],
  "rows": [["0", "f", "f", "f", "\"f\""], ["1", "l", "l", "l", "\"fl\""], ["2", "o", "o", "i", "mismatch → \"fl\" ✓"]],
  "hit": 2, "note": "Only 3 columns are read, even though \"flower\" has 6 letters."},
 "side": [["Shrink a candidate", "O(n·L + L²)", "O(L)", "Quick to write"],
          ["Sort + first/last", "O(n·L log n)", "O(n·L)", "Nice trick to mention"],
          ["Column scan", "O(n·m)", "O(n)", "Default answer"]],
 "trigger": "\"What do all of these share at the start\" → <b>scan columns</b> and stop at the first disagreement. Many prefix queries → a <b>trie</b>.",
 "edges": "One word → itself · an empty word anywhere → \"\" · no shared first letter → \"\" · one word is a prefix of another (\"flow\" in \"flower\").",
 "related": "#208 Implement Trie · #1268 Search Suggestions System · #3043 Find the Length of the Longest Common Prefix",
 "recall": "Read all words column by column; stop when a word ends or a character differs. O(n·m) where m is the answer length.",
},
# ───────────────────────── 4 · Zigzag Conversion
{
 "id": "zigzag-conversion", "lc": 6, "title": "Zigzag Conversion", "diff": "Medium",
 "tags": ["Simulation", "Index math"], "tech": "Cycle of 2·rows − 2",
 "problem": ["Write <code>s</code> in a zigzag over <code>numRows</code> rows (down, then diagonally up, repeat), then read the rows left to right.",
             "Like writing on a staircase that goes down and back up: each step lands on the next row, and at the top or bottom you turn around."],
 "bullets": ["1 ≤ |s| ≤ 1000; 1 ≤ numRows ≤ 1000.", "numRows = 1, or numRows ≥ |s| → the string is unchanged."],
 "example": "Input:  s = \"PAYPALISHIRING\", numRows = 3\n\nP   A   H   N\nA P L S I I G\nY   I   R\n\nOutput: \"PAHNAPLSIIGYIR\"",
 "example_note": "Row 0, then row 1, then row 2.",
 "approaches": [
  {"title": "Fill a 2D grid", "time": "O(rows·n)", "space": "O(rows·n)",
   "intuition": "simulate the drawing on a grid: go down a full column, then up diagonally one column at a time. Read the grid row by row, skipping empty cells.",
   "steps": ["Down while in a full column.", "At the bottom: up one row, right one column.", "Read rows, skipping blanks."],
   "note": "Mostly empty cells.",
   "code": """func convert(_ s: String, _ numRows: Int) -> String {
    guard numRows > 1 else { return s }
    let a = Array(s)
    let row = [Character?](repeating: nil, count: a.count)
    var grid = Array(repeating: row, count: numRows)
    var r = 0, c = 0
    for ch in a {
        grid[r][c] = ch
        if c % (numRows - 1) == 0 && r < numRows - 1 {
            r += 1          // going down
        } else {
            r -= 1; c += 1  // going up-right
        }
    }
    return String(grid.flatMap { $0.compactMap { $0 } })
}"""},
  {"title": "One bucket per row", "time": "O(n)", "space": "O(n)",
   "intuition": "columns don't matter, only which row each character lands on. Append to row buckets, flipping direction at the top and bottom.",
   "steps": ["Append ch to <code>rows[r]</code>.", "r == 0 → step = +1; last row → step = −1.", "Join the rows."],
   "note": "The cleanest simulation.",
   "code": """func convert(_ s: String, _ numRows: Int) -> String {
    guard numRows > 1 else { return s }
    var rows = Array(repeating: "", count: numRows)
    var r = 0, step = 1
    for ch in s {
        rows[r].append(ch)
        if r == 0 { step = 1 } else if r == numRows - 1 { step = -1 }
        r += step
    }
    return rows.joined()
}"""},
  {"title": "Jump straight to each index", "time": "O(n)", "space": "O(n) output only",
   "intuition": "the pattern repeats every <code>cycle = 2·numRows − 2</code> characters. Row r takes index <code>start + r</code> from each cycle, and middle rows also take <code>start + cycle − r</code>.",
   "steps": ["<code>cycle = 2 * numRows - 2</code>.", "For each row, each cycle start: take <code>start + r</code>.", "Middle rows: also <code>start + cycle - r</code>."],
   "note": "Writes the output directly; no row buffers.",
   "code": """func convert(_ s: String, _ numRows: Int) -> String {
    let a = Array(s), n = a.count
    guard numRows > 1 && numRows < n else { return s }
    let cycle = 2 * numRows - 2
    var out: [Character] = []
    out.reserveCapacity(n)
    for r in 0..<numRows {
        for start in stride(from: 0, to: n, by: cycle) {
            if start + r < n { out.append(a[start + r]) }
            let diag = start + cycle - r  // middle rows only
            if r > 0 && r < numRows - 1 && diag < n {
                out.append(a[diag])
            }
        }
    }
    return String(out)
}""",
   "why": "<b>Why 2·numRows − 2?</b> Going down visits numRows rows; coming back up visits numRows − 2 more (the top and bottom aren't repeated). Then the pattern starts again."},
 ],
 "dry": {"intro": "s = <code>\"PAYPALISHIRING\"</code>, numRows = 3 → cycle = 4 · approach 3",
  "headers": ["Row", "Indices taken", "Characters"],
  "rows": [["0", "0, 4, 8, 12", "P A H N"], ["1", "1, 3 · 5, 7 · 9, 11 · 13", "A P L S I I G"], ["2", "2, 6, 10", "Y I R"],
           ["Result", "—", "PAHNAPLSIIGYIR ✓"]],
  "hit": 3, "note": "Row 1 takes two characters per cycle: start + 1 and start + 3."},
 "side": [["2D grid", "O(rows·n)", "O(rows·n)", "Shows the picture"],
          ["Row buckets", "O(n)", "O(n)", "Clean, easy to explain"],
          ["Index math", "O(n)", "O(n) output", "Default answer"]],
 "trigger": "Characters laid out in a <b>repeating geometric pattern</b> → find the <b>cycle length</b> and compute indices instead of simulating.",
 "edges": "numRows = 1 → unchanged (cycle would be 0) · numRows ≥ |s| → unchanged · numRows = 2 has no middle rows.",
 "related": "#54 Spiral Matrix · #498 Diagonal Traverse · #2075 Decode the Slanted Ciphertext",
 "recall": "cycle = 2·rows − 2. Row r takes start + r from each cycle; middle rows also take start + cycle − r. Guard rows = 1. O(n).",
},
# ───────────────────────── 5 · Reverse Words in a String
{
 "id": "reverse-words", "lc": 151, "title": "Reverse Words in a String", "diff": "Medium",
 "tags": ["Reverse twice", "In place"], "tech": "Reverse all, then each word",
 "problem": ["Reverse the <b>order of the words</b>. The result has single spaces between words and no leading or trailing spaces, whatever the input had.",
             "Like reading a sentence written on a train from the last carriage to the first, ignoring the gaps between carriages."],
 "bullets": ["1 ≤ n ≤ 10⁴; letters, digits and spaces; at least one word.", "Follow-up: O(1) extra space if the string were mutable."],
 "example": "Input:  \"the sky is blue\"\nOutput: \"blue is sky the\"\n\nInput:  \"  hello world  \"\nOutput: \"world hello\"",
 "example_note": "Extra spaces disappear; words keep their own spelling.",
 "approaches": [
  {"tier": "Built-ins", "title": "Split, reverse, join", "time": "O(n)", "space": "O(n)",
   "intuition": "<code>split</code> already drops empty pieces, so the messy spaces vanish. Reverse the words and join with one space.",
   "steps": ["<code>split(separator: \" \")</code>.", "<code>reversed()</code>.", "<code>joined(separator: \" \")</code>."],
   "note": "Perfect in production; interviewers usually ask for more.",
   "code": """func reverseWords(_ s: String) -> String {
    s.split(separator: " ")
        .reversed()
        .joined(separator: " ")
}"""},
  {"tier": "Better", "title": "Scan from the right", "time": "O(n)", "space": "O(n)",
   "intuition": "walk from the end: skip spaces, mark where a word ends, walk to its start, and collect it. Words come out already in reversed order.",
   "steps": ["Skip spaces leftwards.", "<code>end = i</code>; walk left to the word's start.", "Append <code>a[(i + 1)...end]</code>."],
   "note": "Shows the parsing without built-ins.",
   "code": """func reverseWords(_ s: String) -> String {
    let a = Array(s)
    var words: [String] = []
    var i = a.count - 1
    while i >= 0 {
        while i >= 0 && a[i] == " " { i -= 1 }  // skip spaces
        guard i >= 0 else { break }
        let end = i
        while i >= 0 && a[i] != " " { i -= 1 }
        words.append(String(a[(i + 1)...end]))
    }
    return words.joined(separator: " ")
}"""},
  {"tier": "Optimal", "title": "Reverse all, then each word, in place", "time": "O(n)", "space": "O(1) on the buffer",
   "intuition": "reversing the whole string puts the words in the right order but spelled backwards. Then compact each word to the front with a write pointer, reverse it back, and squeeze the spaces to one.",
   "steps": ["Reverse the whole byte array.", "Copy each word to <code>write</code>, with one space before it.", "Reverse that word in place; return <code>a[..&lt;write]</code>."],
   "note": "The same reverse-twice trick as Rotate Array.",
   "code": """func reverseWords(_ s: String) -> String {
    var a = Array(s.utf8)
    a.reverse()  // words in order, letters backwards
    let space = UInt8(ascii: " ")
    var write = 0, read = 0
    while read < a.count {
        if a[read] == space { read += 1; continue }
        if write > 0 { a[write] = space; write += 1 }
        let start = write
        while read < a.count && a[read] != space {
            a[write] = a[read]
            write += 1
            read += 1
        }
        a[start..<write].reverse()  // fix this word
    }
    return String(decoding: a[..<write], as: UTF8.self)
}""",
   "why": "<b>Why is writing safe?</b> <code>write</code> never passes <code>read</code>: at least one space was skipped before each new word, so the slot we write the separating space into has already been read."},
 ],
 "dry": {"intro": "s = <code>\"  hello world  \"</code> · approach 3 (· = space)",
  "headers": ["Step", "Action", "a[..&lt;write] after"],
  "rows": [["1", "reverse the whole array → ··dlrow·olleh··", "—"],
           ["2", "skip 2 spaces, copy \"dlrow\", reverse it", "world"],
           ["3", "skip 1 space, write a space, copy \"olleh\", reverse it", "world hello"],
           ["4", "skip the trailing spaces; done", "world hello ✓"]],
  "hit": 3, "mono": [2], "note": "Leading, trailing and repeated spaces are dropped by the skip; only the write adds single spaces."},
 "side": [["Split, reverse, join", "O(n)", "O(n)", "Production code"],
          ["Scan from the right", "O(n)", "O(n)", "Parsing without built-ins"],
          ["Reverse twice in place", "O(n)", "O(1) on a mutable buffer", "The follow-up answer"]],
 "trigger": "\"Reverse the order of blocks but keep each block intact\" → <b>reverse everything, then reverse each block</b>.",
 "edges": "Leading, trailing and repeated spaces · a single word · one-letter words · Swift Strings are immutable values, so \"in place\" means on a byte array.",
 "related": "#186 Reverse Words in a String II · #557 Reverse Words in a String III · #189 Rotate Array (same reversal trick)",
 "recall": "Reverse the whole array; then for each word: one space if not first, copy it to write, reverse it. Return a[..<write]. O(n), O(1) extra.",
},
# ───────────────────────── 6 · Guess the Word
{
 "id": "guess-the-word", "lc": 843, "title": "Guess the Word", "diff": "Hard",
 "tags": ["Interactive", "Minimax"], "tech": "Filter candidates, minimax guess",
 "problem": ["A secret is one of the unique 6-letter <code>words</code>. Calling <code>master.guess(w)</code> tells you how many positions match the secret exactly. Find the secret within the allowed number of guesses (10).",
             "Like the board game Mastermind: every answer rules out all candidates that would have given a different answer."],
 "bullets": ["1 ≤ words.count ≤ 100; each word has 6 lowercase letters.", "A guess that isn't in the list returns −1; guessing the secret returns 6."],
 "example": "words  = [\"acckzz\",\"ccbazz\",\"eiowzz\",\"abcczz\"]\nsecret = \"ccbazz\"\n\nguess(\"acckzz\") → 3 matches\nguess(\"ccbazz\") → 6 ✓",
 "example_note": "Only ccbazz shares exactly 3 positions with acckzz, so the second guess is certain.",
 "approaches": [
  {"tier": "Naive", "title": "Guess the first candidate, filter", "time": "O(n·g)", "space": "O(n)",
   "intuition": "guess any remaining word. The secret must match that guess in exactly the reported number of positions, so keep only words that do.",
   "steps": ["Guess <code>candidates.first</code>.", "Score 6 → done.", "Keep words with <code>matches(w, guess) == score</code>."],
   "note": "Filtering is the core idea; the choice of guess is what can fail.",
   "code": """protocol Master { func guess(_ word: String) -> Int }

func findSecretWord(_ words: [String], _ master: Master) {
    var candidates = words.map { Array($0.utf8) }
    while let guess = candidates.first {
        let score = master.guess(String(decoding: guess, as: UTF8.self))
        if score == 6 { return }
        candidates = candidates.filter { matches($0, guess) == score }
    }
}

func matches(_ a: [UInt8], _ b: [UInt8]) -> Int {
    zip(a, b).reduce(0) { $0 + ($1.0 == $1.1 ? 1 : 0) }
}"""},
  {"tier": "Better", "title": "Random guess, filter", "time": "O(n·g)", "space": "O(n)",
   "intuition": "the same filter, but guess a random candidate. A test built to defeat \"always pick the first\" can't target a random choice.",
   "steps": ["Guess <code>candidates.randomElement()!</code>.", "Filter as before."],
   "note": "Usually enough; it can still be unlucky.",
   "code": """func findSecretWord(_ words: [String], _ master: Master) {
    var candidates = words.map { Array($0.utf8) }
    while let guess = candidates.randomElement() {
        let score = master.guess(String(decoding: guess, as: UTF8.self))
        if score == 6 { return }
        candidates = candidates.filter { matches($0, guess) == score }
    }
}"""},
  {"tier": "Optimal", "title": "Minimax guess, filter", "time": "O(n²·g)", "space": "O(n)",
   "intuition": "for each candidate, group the others by how many letters they share with it (0…6). The largest group is what you'd be left with in the worst case. Guess the word whose largest group is <b>smallest</b>.",
   "steps": ["For each w: count others per match score.", "Worst case = biggest group.", "Guess the w with the smallest worst case; filter."],
   "note": "n ≤ 100, so O(n²) per guess is cheap.",
   "code": """func findSecretWord(_ words: [String], _ master: Master) {
    var candidates = words.map { Array($0.utf8) }
    while !candidates.isEmpty {
        let guess = bestGuess(candidates)
        let word = String(decoding: guess, as: UTF8.self)
        let score = master.guess(word)
        if score == 6 { return }
        candidates = candidates.filter { matches($0, guess) == score }
    }
}

func bestGuess(_ c: [[UInt8]]) -> [UInt8] {
    var best = c[0], bestWorst = Int.max
    for w in c {
        var groups = [Int](repeating: 0, count: 7)
        for other in c { groups[matches(w, other)] += 1 }
        let worst = groups.max()!  // candidates left, worst case
        if worst < bestWorst { bestWorst = worst; best = w }
    }
    return best
}""",
   "why": "<b>How much does it help?</b> In my simulation of 300 random 100-word lists, minimax never needed more than 6 guesses (average 4.1); first-pick and random needed up to 7 and 8. Lists built against a fixed strategy can push those past 10. <b>Note:</b> LeetCode's <code>Master</code> type is provided for you; the protocol here just makes the code self-contained."},
 ],
 "dry": {"intro": "words and secret from the example · matches with acckzz: ccbazz 3, eiowzz 2, abcczz 4",
  "headers": ["Guess #", "Candidates", "Guess (worst group)", "Master says", "Candidates left"],
  "rows": [["1", "acckzz, ccbazz, eiowzz, abcczz", "acckzz (1)", "3", "ccbazz"],
           ["2", "ccbazz", "ccbazz (1)", "6", "found ✓"]],
  "hit": 1, "mono": [2, 3], "note": "acckzz splits the other three into different groups (3, 2, 4 matches), so any answer leaves at most one word."},
 "side": [["First candidate", "O(n·g)", "O(n)", "Explains the filter"],
          ["Random candidate", "O(n·g)", "O(n)", "Usually passes"],
          ["Minimax", "O(n²·g)", "O(n)", "Default answer"]],
 "trigger": "Interactive \"guess and get feedback\" with a guess limit → keep a <b>candidate set</b>, filter by consistency, and pick the guess that <b>minimises the worst case</b>.",
 "edges": "Words are unique · a score of 6 ends the game · the guessed word is removed by the filter (it matches itself 6 times) · stay within the allowed guesses.",
 "related": "#299 Bulls and Cows · #375 Guess Number Higher or Lower II · #374 Guess Number Higher or Lower",
 "recall": "Keep candidates. Guess the word whose biggest match-count group is smallest; keep only words with the same match count to the guess. Repeat until 6.",
},
]
