# Topic 30 · String DP (AlgoMaster AM-600, sub-topic layout). 10 problems.
# Tested in /home/claude/tests/sdp_ports.py.

LCS = {
 "id": "longest-common-subsequence", "lc": 1143, "title": "Longest Common Subsequence", "diff": "Medium",
 "tags": ["Two-string DP", "2-D table"], "tech": "Match → diagonal + 1; mismatch → max(up, left)",
 "problem": ["Return the length of the longest subsequence common to text1 and text2 (0 if none).",
             "Compare the last characters of the two prefixes. If they match, they can both end the common subsequence: 1 + LCS of the shorter prefixes. If not, one of them is unused: drop it from one string or the other and take the better. That's dp[i][j] over prefix lengths."],
 "bullets": ["1 ≤ lengths ≤ 1000; lowercase letters."],
 "example": "\"abcde\", \"ace\" → 3\n\"abc\", \"abc\" → 3\n\"abc\", \"def\" → 0",
 "example_note": "First: \"ace\".",
 "approaches": [
  {"title": "Memoised recursion on (i, j)", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "f(i, j) = LCS of a[i…] and b[j…]. Equal heads → 1 + f(i + 1, j + 1); else max of skipping either head.",
   "steps": ["Either string empty → 0.", "Match → diagonal; else max(skip a, skip b).", "Memo in an n × m grid."],
   "note": "Recursion depth up to n + m.",
   "code": """func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let a = Array(text1), b = Array(text2)
    let row = [Int](repeating: -1, count: b.count)
    var memo = [[Int]](repeating: row, count: a.count)
    func f(_ i: Int, _ j: Int) -> Int {
        if i == a.count || j == b.count { return 0 }
        if memo[i][j] >= 0 { return memo[i][j] }
        memo[i][j] = a[i] == b[j] ? 1 + f(i + 1, j + 1)
                                  : max(f(i + 1, j), f(i, j + 1))
        return memo[i][j]
    }
    return f(0, 0)
}"""},
  {"title": "Bottom-up table over prefixes", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[i][j] = LCS of the first i chars of a and first j of b. Row 0 and column 0 are 0.",
   "steps": ["a[i − 1] == b[j − 1] → dp[i − 1][j − 1] + 1.", "Else max(dp[i − 1][j], dp[i][j − 1]).", "Return dp[n][m]."],
   "note": "Keep this table to rebuild the subsequence itself.",
   "code": """func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let a = Array(text1), b = Array(text2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 1...n {
        for j in 1...m {
            dp[i][j] = a[i - 1] == b[j - 1]
                ? dp[i - 1][j - 1] + 1
                : max(dp[i - 1][j], dp[i][j - 1])
        }
    }
    return dp[n][m]
}"""},
  {"title": "One row + diagonal variable", "time": "O(n · m)", "space": "O(m)",
   "intuition": "each cell needs up, left and up-left. Keep one row; before overwriting dp[j], save it as the next cell's diagonal.",
   "steps": ["diag = 0 at the start of each row.", "up = dp[j]; dp[j] = match ? diag + 1 : max(up, dp[j − 1]); diag = up."],
   "note": "Use the shorter string as b to save memory.",
   "code": """func longestCommonSubsequence(_ text1: String,
                              _ text2: String) -> Int {
    let b = Array(text2), m = b.count
    var dp = [Int](repeating: 0, count: m + 1)
    for ch in text1 {
        var diag = 0  // dp[i - 1][j - 1]
        for j in 1...m {
            let up = dp[j]
            dp[j] = ch == b[j - 1] ? diag + 1 : max(up, dp[j - 1])
            diag = up
        }
    }
    return dp[m]
}"""},
 ],
 "dry": {"intro": "\"abcde\" (rows) vs \"ace\" (columns) · approach 2",
  "headers": ["", "a", "c", "e"],
  "rows": [["a","1","1","1"],["b","1","1","1"],["c","1","2","2"],["d","1","2","2"],["e","1","2","3 ✓"]],
  "hit": 4},
 "side": [["Memo", "O(nm)", "O(nm)", "From the recursion"],
          ["Table", "O(nm)", "O(nm)", "Rebuild the string"],
          ["One row", "O(nm)", "O(m)", "Default answer"]],
 "trigger": "Two sequences, find what they <b>share in order</b> → dp[i][j] over prefixes: match diagonal, else max of up/left.",
 "edges": "No common letters → 0 · identical strings → length · one string empty.",
 "related": "#72 Edit Distance · #1092 Shortest Common Supersequence · #583 Delete Operation for Two Strings",
 "recall": "match: dp[i−1][j−1] + 1; else max(dp[i−1][j], dp[i][j−1]).",
}

EDIT = {
 "id": "edit-distance", "lc": 72, "title": "Edit Distance", "diff": "Medium",
 "tags": ["Two-string DP", "Levenshtein"], "tech": "Insert = left, delete = up, replace = diagonal, each + 1",
 "problem": ["Return the minimum number of single-character insertions, deletions and replacements that turn word1 into word2.",
             "Look at the last characters of the two prefixes. Equal: no cost, solve the shorter prefixes. Otherwise do one operation: delete from word1 (up), insert word2's last char (left), or replace (diagonal), and pay 1. Base cases: turning a prefix into empty costs its length."],
 "bullets": ["0 ≤ lengths ≤ 500; lowercase letters."],
 "example": "\"horse\", \"ros\" → 3\n\"intention\", \"execution\" → 5",
 "example_note": "First: horse → rorse → rose → ros.",
 "approaches": [
  {"title": "Memoised recursion on (i, j)", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "f(i, j) = cost to turn a[i…] into b[j…]. One side exhausted → insert or delete the rest.",
   "steps": ["i == n → m − j; j == m → n − i.", "Equal heads → f(i + 1, j + 1).", "Else 1 + min(delete, insert, replace)."],
   "note": "Three moves map to the three neighbours.",
   "code": """func minDistance(_ word1: String, _ word2: String) -> Int {
    let a = Array(word1), b = Array(word2)
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ j: Int) -> Int {
        if i == a.count { return b.count - j }  // insert the rest
        if j == b.count { return a.count - i }  // delete the rest
        if let v = memo[i * 501 + j] { return v }
        let v = a[i] == b[j] ? f(i + 1, j + 1)
            : 1 + min(f(i + 1, j), f(i, j + 1), f(i + 1, j + 1))
        memo[i * 501 + j] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Bottom-up table", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[i][j] = edits to turn a's first i chars into b's first j. dp[i][0] = i, dp[0][j] = j.",
   "steps": ["Equal → dp[i − 1][j − 1].", "Else 1 + min(up, left, diagonal).", "Return dp[n][m]."],
   "note": "Classic Levenshtein table.",
   "code": """func minDistance(_ word1: String, _ word2: String) -> Int {
    let a = Array(word1), b = Array(word2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 0...n { dp[i][0] = i }
    for j in 0...m { dp[0][j] = j }
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1]
                : 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
        }
    }
    return dp[n][m]
}"""},
  {"title": "One row + diagonal", "time": "O(n · m)", "space": "O(m)",
   "intuition": "same rolling trick as LCS; the row starts at i (cost of deleting i chars).",
   "steps": ["dp = 0…m.", "Row i: diag = dp[0]; dp[0] = i.", "dp[j] = equal ? diag : 1 + min(up, dp[j − 1], diag)."],
   "note": "up is the old dp[j], read before it's overwritten.",
   "code": """func minDistance(_ word1: String, _ word2: String) -> Int {
    let b = Array(word2), m = b.count
    var dp = Array(0...m)  // empty word1 → insert j chars
    for (i, ch) in word1.enumerated() {
        var diag = dp[0]
        dp[0] = i + 1
        for j in stride(from: 1, through: m, by: 1) {
            let up = dp[j]
            dp[j] = ch == b[j - 1] ? diag : 1 + min(up, dp[j - 1], diag)
            diag = up
        }
    }
    return dp[m]
}"""},
 ],
 "dry": {"intro": "\"horse\" (rows) → \"ros\" (columns) · approach 2",
  "headers": ["", "\"\"", "r", "o", "s"],
  "rows": [["\"\"","0","1","2","3"],["h","1","1","2","3"],["o","2","2","1","2"],["r","3","2","2","2"],["s","4","3","3","2"],["e","5","4","4","3 ✓"]],
  "hit": 5},
 "side": [["Memo", "O(nm)", "O(nm)", "From the recursion"],
          ["Table", "O(nm)", "O(nm)", "Recover the edits"],
          ["One row", "O(nm)", "O(m)", "Default answer"]],
 "trigger": "Minimum <b>insert / delete / replace</b> between two strings → Levenshtein table.",
 "edges": "Either empty → the other's length · identical → 0 · one char apart.",
 "related": "#1143 Longest Common Subsequence · #583 Delete Operation for Two Strings · #161 One Edit Distance",
 "recall": "equal: diag; else 1 + min(up, left, diag); borders i and j.",
}

INTERLEAVE = {
 "id": "interleaving-string", "lc": 97, "title": "Interleaving String", "diff": "Medium",
 "tags": ["Two-string DP", "Boolean table"], "tech": "dp[i][j] = s3's first i + j chars can be built from s1[..i] and s2[..j]",
 "problem": ["Return true if s3 is formed by interleaving s1 and s2: merging them while keeping each string's own character order.",
             "After using i characters of s1 and j of s2, exactly i + j characters of s3 are matched, so (i, j) is the whole state. The next character of s3 must come from s1 or from s2; dp[i][j] is true if either source matches and the state before it was true."],
 "bullets": ["0 ≤ |s1|, |s2| ≤ 100; |s3| ≤ 200."],
 "example": "\"aabcc\", \"dbbca\", \"aadbbcbcac\" → true\n\"aabcc\", \"dbbca\", \"aadbbbaccc\" → false",
 "example_note": "Lengths must add up, or the answer is false at once.",
 "approaches": [
  {"title": "Memoised recursion on (i, j)", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "f(i, j): can s3[i + j…] be built from s1[i…] and s2[j…]? Try taking the next char from s1, then from s2.",
   "steps": ["Length check.", "Both used up → true.", "Take from s1 if it matches s3[k], or from s2."],
   "note": "Without memo, matching letters in both strings cause exponential branching.",
   "code": """func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    if a.count + b.count != c.count { return false }
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ j: Int) -> Bool {
        if i == a.count && j == b.count { return true }
        if let v = memo[i * 101 + j] { return v }
        let k = i + j
        let v = (i < a.count && a[i] == c[k] && f(i + 1, j))
             || (j < b.count && b[j] == c[k] && f(i, j + 1))
        memo[i * 101 + j] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Boolean table", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[i][j] = s1[..i] and s2[..j] interleave to s3[..i + j]. Coming from above uses s1's char; from the left uses s2's.",
   "steps": ["dp[0][0] = true.", "dp[i][j] = (up && s1[i − 1] == s3[i + j − 1]) || (left && s2[j − 1] == s3[i + j − 1]).", "Return dp[n][m]."],
   "note": "Row 0 and column 0 use one string only.",
   "code": """func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    let n = a.count, m = b.count
    if n + m != c.count { return false }
    let row = [Bool](repeating: false, count: m + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    for i in 0...n {
        for j in 0...m {
            if i == 0 && j == 0 { dp[0][0] = true; continue }
            let up = i > 0 && dp[i - 1][j] && a[i - 1] == c[i + j - 1]
            let left = j > 0 && dp[i][j - 1] && b[j - 1] == c[i + j - 1]
            dp[i][j] = up || left
        }
    }
    return dp[n][m]
}"""},
  {"title": "One row", "time": "O(n · m)", "space": "O(m)",
   "intuition": "dp[j] before the update is \"up\"; dp[j − 1] after its update is \"left\".",
   "steps": ["Same rule, one array.", "Process j left to right inside each row."],
   "note": "The follow-up asks for O(|s2|) memory: this is it.",
   "code": """func isInterleave(_ s1: String, _ s2: String, _ s3: String) -> Bool {
    let a = Array(s1), b = Array(s2), c = Array(s3)
    let n = a.count, m = b.count
    if n + m != c.count { return false }
    var dp = [Bool](repeating: false, count: m + 1)
    for i in 0...n {
        for j in 0...m {
            if i == 0 && j == 0 { dp[0] = true; continue }
            let up = i > 0 && dp[j] && a[i - 1] == c[i + j - 1]
            let left = j > 0 && dp[j - 1] && b[j - 1] == c[i + j - 1]
            dp[j] = up || left
        }
    }
    return dp[m]
}"""},
 ],
 "dry": {"intro": "s1 \"aab\" (rows), s2 \"axy\" (columns), s3 \"aaxaby\" · approach 2 (T = true)",
  "headers": ["", "\"\"", "a", "x", "y"],
  "rows": [["\"\"","T","T","·","·"],["a","T","T","T","·"],["a","T","·","T","·"],["b","·","·","T","T ✓"]],
  "hit": 3},
 "side": [["Memo", "O(nm)", "O(nm)", "From the recursion"],
          ["Table", "O(nm)", "O(nm)", "Easy to trace"],
          ["One row", "O(nm)", "O(m)", "Default answer"]],
 "trigger": "Can a string be <b>merged</b> from two others in order → state (used of s1, used of s2).",
 "edges": "Length mismatch → false · s1 or s2 empty → plain equality · shared letters in both.",
 "related": "#1143 Longest Common Subsequence · #72 Edit Distance · #115 Distinct Subsequences",
 "recall": "dp[i][j] = (up && s1 char) || (left && s2 char) vs s3[i + j − 1].",
}

BALANCED = {
 "id": "min-deletions-balanced", "lc": 1653, "title": "Minimum Deletions to Make String Balanced", "diff": "Medium",
 "tags": ["DP", "Prefix counts", "Split point"], "tech": "Balanced = all a's before all b's: pick the split",
 "problem": ["s has only 'a' and 'b'. It's balanced if no 'b' comes before an 'a'. Return the minimum deletions needed.",
             "A balanced string is a…ab…b, so choose a split point: delete every b before it and every a after it. Or scan once with a DP: when an 'a' arrives after some b's, either delete this a (dp + 1) or delete all b's so far."],
 "bullets": ["1 ≤ n ≤ 10⁵."],
 "example": "\"aababbab\" → 2\n\"bbaaaaabb\" → 2",
 "example_note": "First: delete the b at 2 and the a at 6 → \"aaabbb\".",
 "approaches": [
  {"title": "Prefix b's + suffix a's at every split", "time": "O(n)", "space": "O(n)",
   "intuition": "cost(k) = b's in s[..k] + a's in s[k…]. Precompute b's before each index, then sweep from the right counting a's.",
   "steps": ["bBefore[k] for k = 0 … n.", "Right-to-left: aAfter grows; best = min(bBefore[k] + aAfter).", "Return best."],
   "note": "Checking every split directly would be O(n²).",
   "code": """func minimumDeletions(_ s: String) -> Int {
    let c = Array(s), n = c.count
    var bBefore = [Int](repeating: 0, count: n + 1)
    for i in 0..<n { bBefore[i + 1] = bBefore[i] + (c[i] == "b" ? 1 : 0) }
    var best = n, aAfter = 0
    for k in stride(from: n, through: 0, by: -1) {
        if k < n && c[k] == "a" { aAfter += 1 }
        best = min(best, bBefore[k] + aAfter)  // split before k
    }
    return best
}"""},
  {"title": "One-pass DP", "time": "O(n)", "space": "O(1)",
   "intuition": "dp = deletions to balance the prefix. A 'b' never hurts (it goes at the end). An 'a' after b's: delete it (dp + 1) or delete every b so far (bCount).",
   "steps": ["'b' → bCount += 1.", "'a' → dp = min(dp + 1, bCount).", "Return dp."],
   "note": "The same choice as the split, made online.",
   "code": """func minimumDeletions(_ s: String) -> Int {
    var dp = 0, bCount = 0  // deletions so far, b's so far
    for ch in s {
        if ch == "b" { bCount += 1 }
        else { dp = min(dp + 1, bCount) }  // drop this a, or all b's
    }
    return dp
}"""},
  {"title": "Stack: cancel each \"ba\" pair", "time": "O(n)", "space": "O(n)",
   "intuition": "every \"b before a\" pair needs one deletion. Pushing chars and popping a 'b' whenever an 'a' meets it counts a maximum set of disjoint pairs, which equals the answer.",
   "steps": ["'a' with 'b' on top → pop, count += 1.", "Else push.", "Return count."],
   "note": "Like matching brackets with b = open, a = close.",
   "code": """func minimumDeletions(_ s: String) -> Int {
    var stack: [Character] = [], count = 0
    for ch in s {
        if ch == "a" && stack.last == "b" {
            stack.removeLast()
            count += 1  // one deletion fixes this pair
        } else {
            stack.append(ch)
        }
    }
    return count
}"""},
 ],
 "dry": {"intro": "\"aababbab\" · approach 2",
  "headers": ["ch", "bCount", "dp"],
  "rows": [["a, a","0","0"],["b","1","0"],["a","1","min(1, 1) = 1"],["b, b","3","1"],["a","3","min(2, 3) = 2"],["b","4","2 ✓"]],
  "hit": 5},
 "side": [["Split arrays", "O(n)", "O(n)", "Clearest proof"],
          ["One-pass DP", "O(n)", "O(1)", "Default answer"],
          ["Stack pairs", "O(n)", "O(n)", "Bracket view"]],
 "trigger": "Make a string <b>sorted into two blocks</b> with fewest deletions → split point, or dp = min(delete this, delete all earlier bad).",
 "edges": "Already balanced → 0 · all b's then all a's → min(count a, count b) · single char.",
 "related": "#926 Flip String to Monotone Increasing · #2211 Count Collisions on a Road · #1143 Longest Common Subsequence",
 "recall": "b: bCount++; a: dp = min(dp + 1, bCount).",
}

DISTINCT = {
 "id": "distinct-subsequences", "lc": 115, "title": "Distinct Subsequences", "diff": "Hard",
 "tags": ["Two-string DP", "Counting"], "tech": "dp[j] += dp[j − 1] when s's char matches t[j − 1]",
 "problem": ["Return the number of distinct subsequences of s that equal t (counting by chosen positions).",
             "Walk through s. Each character can be skipped, or, if it equals t[j], used as t's j-th letter. So ways(i, j) = ways(i + 1, j) + (match ? ways(i + 1, j + 1) : 0). An empty t is matched exactly one way."],
 "bullets": ["1 ≤ |s|, |t| ≤ 1000; the answer fits a 32-bit integer."],
 "example": "\"rabbbit\", \"rabbit\" → 3\n\"babgbag\", \"bag\" → 5",
 "example_note": "First: any one of the three b's can be the one left out.",
 "approaches": [
  {"title": "Memoised recursion on (i, j)", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "f(i, j) = ways to match t[j…] inside s[i…]: skip s[i], plus use it if it matches t[j].",
   "steps": ["j == m → 1; i == n → 0.", "r = f(i + 1, j) (+ f(i + 1, j + 1) on a match).", "Memoise."],
   "note": "Early exit when s has fewer chars left than t also helps.",
   "code": """func numDistinct(_ s: String, _ t: String) -> Int {
    let a = Array(s), b = Array(t)
    var memo: [Int: Int] = [:]
    func f(_ i: Int, _ j: Int) -> Int {
        if j == b.count { return 1 }  // all of t matched
        if a.count - i < b.count - j { return 0 }
        if let v = memo[i * 1001 + j] { return v }
        var r = f(i + 1, j)  // skip a[i]
        if a[i] == b[j] { r &+= f(i + 1, j + 1) }  // use it
        memo[i * 1001 + j] = r
        return r
    }
    return f(0, 0)
}"""},
  {"title": "2-D table over prefixes", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[i][j] = ways s[..i] contains t[..j]. Column 0 is all 1s.",
   "steps": ["dp[i][j] = dp[i − 1][j] (+ dp[i − 1][j − 1] on a match).", "Return dp[n][m]."],
   "note": "&amp;+ wraps instead of trapping on huge intermediate counts.",
   "code": """func numDistinct(_ s: String, _ t: String) -> Int {
    let a = Array(s), b = Array(t), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 0...n { dp[i][0] = 1 }  // empty t: one way
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            dp[i][j] = dp[i - 1][j]
            if a[i - 1] == b[j - 1] { dp[i][j] &+= dp[i - 1][j - 1] }
        }
    }
    return dp[n][m]
}"""},
  {"title": "One row, j backwards", "time": "O(n · m)", "space": "O(m)",
   "intuition": "updating j from high to low means dp[j − 1] is still the previous row's value: the 0/1 knapsack trick.",
   "steps": ["dp[0] = 1.", "For each char of s, j from m down to 1: on match dp[j] += dp[j − 1].", "Return dp[m]."],
   "note": "Each s character is used at most once per match.",
   "code": """func numDistinct(_ s: String, _ t: String) -> Int {
    let b = Array(t), m = b.count
    var dp = [Int](repeating: 0, count: m + 1)
    dp[0] = 1
    for ch in s {
        for j in stride(from: m, through: 1, by: -1) where ch == b[j - 1] {
            dp[j] &+= dp[j - 1]  // backwards: ch used once
        }
    }
    return dp[m]
}"""},
 ],
 "dry": {"intro": "\"babgbag\", t = \"bag\" · approach 3 (dp[1…3])",
  "headers": ["ch", "b", "ba", "bag"],
  "rows": [["b","1","0","0"],["a","1","1","0"],["b","2","1","0"],["g","2","1","1"],["b","3","1","1"],["a","3","4","1"],["g","3","4","5 ✓"]],
  "hit": 6},
 "side": [["Memo", "O(nm)", "O(nm)", "From the recursion"],
          ["Table", "O(nm)", "O(nm)", "Easy to trace"],
          ["One row backwards", "O(nm)", "O(m)", "Default answer"]],
 "trigger": "<b>Count</b> the ways one string appears as a subsequence of another → skip + use on match.",
 "edges": "t longer than s → 0 · t empty → 1 · repeated letters.",
 "related": "#1143 Longest Common Subsequence · #940 Distinct Subsequences II · #392 Is Subsequence",
 "recall": "dp[0] = 1; for ch, j ↓: if ch == t[j − 1]: dp[j] += dp[j − 1].",
}

SCS = {
 "id": "shortest-common-supersequence", "lc": 1092, "title": "Shortest Common Supersequence", "diff": "Hard",
 "tags": ["Two-string DP", "LCS reconstruction"], "tech": "Walk back the LCS table; shared letters once, others from each string",
 "problem": ["Return the shortest string that has both str1 and str2 as subsequences (any one if several).",
             "Letters of the LCS can be shared; every other letter must appear separately. So the length is n + m − LCS. To build the string, walk back through the LCS table: a match emits the letter once; otherwise move toward the larger neighbour and emit the letter you step past."],
 "bullets": ["1 ≤ lengths ≤ 1000; lowercase letters."],
 "example": "\"abac\", \"cab\" → \"cabac\"\n\"aaaaaaaa\", \"aaaaaaaa\" → \"aaaaaaaa\"",
 "example_note": "LCS \"ab\" has length 2, so 4 + 3 − 2 = 5.",
 "approaches": [
  {"title": "Memo returning the string", "time": "O(n · m · (n + m))", "space": "O(n · m · (n + m))",
   "intuition": "f(i, j) = shortest supersequence of a[i…] and b[j…]. Equal heads share; otherwise try each head first and keep the shorter.",
   "steps": ["One side empty → the other's rest.", "Equal → head + f(i + 1, j + 1).", "Else shorter of a[i] + f(i + 1, j), b[j] + f(i, j + 1)."],
   "note": "Storing whole strings costs memory; fine for checking.",
   "code": """func shortestCommonSupersequence(_ str1: String,
                                 _ str2: String) -> String {
    let a = Array(str1), b = Array(str2)
    var memo: [Int: String] = [:]
    func f(_ i: Int, _ j: Int) -> String {
        if i == a.count { return String(b[j...]) }
        if j == b.count { return String(a[i...]) }
        if let v = memo[i * 1001 + j] { return v }
        let v: String
        if a[i] == b[j] {
            v = String(a[i]) + f(i + 1, j + 1)
        } else {
            let x = String(a[i]) + f(i + 1, j)
            let y = String(b[j]) + f(i, j + 1)
            v = x.count <= y.count ? x : y
        }
        memo[i * 1001 + j] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "LCS table, then walk back", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "build the LCS table; from (n, m) step diagonally on matches (emit once), else toward the larger of up/left (emit that string's letter). Add leftovers and reverse.",
   "steps": ["LCS table.", "Walk back emitting letters.", "Append any remaining prefix; reverse."],
   "note": "Each step emits exactly one character.",
   "code": """func shortestCommonSupersequence(_ str1: String,
                                 _ str2: String) -> String {
    let a = Array(str1), b = Array(str2), n = a.count, m = b.count
    let row = [Int](repeating: 0, count: m + 1)
    var dp = [[Int]](repeating: row, count: n + 1)
    for i in 1...n {
        for j in 1...m {
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1] + 1
                : max(dp[i - 1][j], dp[i][j - 1])
        }
    }
    var out: [Character] = [], i = n, j = m
    while i > 0 && j > 0 {
        if a[i - 1] == b[j - 1] {
            out.append(a[i - 1]); i -= 1; j -= 1  // shared once
        } else if dp[i - 1][j] >= dp[i][j - 1] {
            out.append(a[i - 1]); i -= 1
        } else {
            out.append(b[j - 1]); j -= 1
        }
    }
    while i > 0 { out.append(a[i - 1]); i -= 1 }
    while j > 0 { out.append(b[j - 1]); j -= 1 }
    return String(out.reversed())
}"""},
 ],
 "dry": {"intro": "\"abac\", \"cab\" · approach 2 (walk back from (4, 3))",
  "headers": ["(i, j)", "Step", "Emit"],
  "rows": [["(4, 3)","c ≠ b; up (2) ≥ left (1)","c"],["(3, 3)","a ≠ b; left wins","b? no: up 1 &lt; left 2 → b"],["(3, 2)","a = a, diagonal","a"],["(2, 1)","b ≠ c; up 0 ≥ left 0","b"],["(1, 1)","a ≠ c; up 0 ≥ left 0","a"],["(0, 1)","leftover b[0]","c → reverse \"cabac\" ✓"]],
  "hit": 5},
 "side": [["Memo of strings", "O(nm(n+m))", "O(nm(n+m))", "Checking only"],
          ["LCS + walk back", "O(nm)", "O(nm)", "Default answer"]],
 "trigger": "Shortest string <b>containing both</b> as subsequences → length n + m − LCS; rebuild by walking the LCS table.",
 "edges": "One contains the other → the longer · no common letters → concatenation · identical strings.",
 "related": "#1143 Longest Common Subsequence · #72 Edit Distance · #583 Delete Operation for Two Strings",
 "recall": "LCS table; walk back: match → once, else step to the larger neighbour; reverse.",
}

WORD_BREAK = {
 "id": "word-break", "lc": 139, "title": "Word Break", "diff": "Medium",
 "tags": ["Segmentation DP", "Hash set"], "tech": "dp[i] = some word ends at i and dp[i − len] is true",
 "problem": ["Return true if s can be split into a sequence of dictionary words (words may be reused).",
             "dp[i] = the first i characters can be segmented. It's true if some word w ends exactly at i and dp[i − |w|] is true. Only word lengths up to the longest word need checking."],
 "bullets": ["1 ≤ |s| ≤ 300; 1 ≤ words ≤ 1000; word length ≤ 20; all words distinct."],
 "example": "\"leetcode\", [\"leet\", \"code\"] → true\n\"applepenapple\", [\"apple\", \"pen\"] → true\n\"catsandog\", [cats, dog, sand, and, cat]\n→ false",
 "example_note": "Words can be reused: apple appears twice.",
 "approaches": [
  {"title": "Try every first word", "time": "O(2ⁿ) worst", "space": "O(n) stack",
   "intuition": "if some prefix is a word and the rest can be split, done.",
   "steps": ["start == n → true.", "For each end: prefix in set and recurse."],
   "note": "\"aaaa…ab\" with words a, aa, aaa blows up.",
   "code": """func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), words = Set(wordDict)
    func can(_ start: Int) -> Bool {
        if start == c.count { return true }
        for end in start + 1...c.count
            where words.contains(String(c[start..<end])) && can(end) {
            return true
        }
        return false
    }
    return can(0)
}"""},
  {"title": "Memo on the start index", "time": "O(n² · L)", "space": "O(n)",
   "intuition": "the result from a start index never changes: remember it.",
   "steps": ["memo[start] = nil (unknown), true or false.", "Same recursion, cached."],
   "note": "n states × n ends × substring cost L.",
   "code": """func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), words = Set(wordDict)
    var memo = [Bool?](repeating: nil, count: c.count + 1)
    func can(_ start: Int) -> Bool {
        if start == c.count { return true }
        if let v = memo[start] { return v }
        var ok = false
        for end in start + 1...c.count where !ok {
            ok = words.contains(String(c[start..<end])) && can(end)
        }
        memo[start] = ok
        return ok
    }
    return can(0)
}"""},
  {"title": "Bottom-up over end positions", "time": "O(n · L²)", "space": "O(n)",
   "intuition": "dp[i] = prefix of length i splits. Only lengths up to the longest word L are worth trying.",
   "steps": ["dp[0] = true.", "dp[i] = any len ≤ L with dp[i − len] and s[i − len ..&lt; i] a word.", "Return dp[n]."],
   "note": "Check dp first: it's cheaper than building the substring.",
   "code": """func wordBreak(_ s: String, _ wordDict: [String]) -> Bool {
    let c = Array(s), n = c.count, words = Set(wordDict)
    let maxLen = wordDict.map(\\.count).max()!
    var dp = [Bool](repeating: false, count: n + 1)
    dp[0] = true  // empty prefix
    for i in 1...n {
        for len in 1...min(maxLen, i) where dp[i - len] {
            if words.contains(String(c[(i - len)..<i])) {
                dp[i] = true
                break
            }
        }
    }
    return dp[n]
}"""},
 ],
 "dry": {"intro": "\"leetcode\", [\"leet\", \"code\"] · approach 3",
  "headers": ["i", "Word ending at i", "dp[i]"],
  "rows": [["0","(empty)","true"],["1 … 3","none","false"],["4","\"leet\" from 0","true"],["5 … 7","none","false"],["8","\"code\" from 4","true ✓"]],
  "hit": 4},
 "side": [["Plain recursion", "exponential", "O(n)", "Brute force"],
          ["Memo", "O(n²·L)", "O(n)", "Top-down"],
          ["Bottom-up", "O(n·L²)", "O(n)", "Default answer"]],
 "trigger": "Can a string be <b>cut into dictionary pieces</b> → dp over prefix ends, look back by each word length.",
 "edges": "Reused words · word longer than s · no split at all.",
 "related": "#140 Word Break II · #472 Concatenated Words · #2707 Extra Characters in a String",
 "recall": "dp[0] = true; dp[i] = dp[i − len] && s[i − len..&lt;i] in dict.",
}

WORD_BREAK2 = {
 "id": "word-break-ii", "lc": 140, "title": "Word Break II", "diff": "Hard",
 "tags": ["Segmentation", "Backtracking", "Memoisation"], "tech": "Sentences from i = word + every sentence from its end",
 "problem": ["Return all sentences formed by inserting spaces into s so that every piece is a dictionary word (words may be reused).",
             "Same split as Word Break, but every split must be listed. Backtrack over first words. Memoising the list of sentences for each start index avoids rebuilding the same tails, which matters when many paths reach the same position."],
 "bullets": ["1 ≤ |s| ≤ 20; 1 ≤ words ≤ 1000; word length ≤ 10; at most 10⁵ sentences."],
 "example": "\"catsanddog\",\n[cat, cats, and, sand, dog]\n→ [\"cats and dog\", \"cat sand dog\"]\n\"catsandog\" (same words) → []",
 "example_note": "Any order of the sentences is accepted.",
 "approaches": [
  {"title": "Backtracking with a path", "time": "O(2ⁿ · n) worst", "space": "O(n) + output",
   "intuition": "choose the first word, recurse on the rest, and join the path when the end is reached.",
   "steps": ["start == n → join path.", "Each word prefix: push, recurse, pop."],
   "note": "Fine for n ≤ 20, the limit here.",
   "code": """func wordBreak(_ s: String, _ wordDict: [String]) -> [String] {
    let c = Array(s), words = Set(wordDict)
    var path: [String] = [], out: [String] = []
    func go(_ start: Int) {
        if start == c.count { out.append(path.joined(separator: " ")); return }
        for end in start + 1...c.count {
            let w = String(c[start..<end])
            guard words.contains(w) else { continue }
            path.append(w)
            go(end)
            path.removeLast()
        }
    }
    go(0)
    return out
}"""},
  {"title": "Memo: sentences per start index", "time": "O(n² + output)", "space": "O(output)",
   "intuition": "sentences(i) = for each word s[i..&lt;j], prefix it to every sentence of sentences(j). Cache each list.",
   "steps": ["sentences(n) = [\"\"].", "Combine word + \" \" + rest (no space before an empty rest).", "Memo by index."],
   "note": "Dead ends return [] once and are never retried.",
   "code": """func wordBreak(_ s: String, _ wordDict: [String]) -> [String] {
    let c = Array(s), words = Set(wordDict)
    var memo: [Int: [String]] = [:]
    func sentences(_ i: Int) -> [String] {
        if i == c.count { return [""] }
        if let v = memo[i] { return v }
        var r: [String] = []
        for j in i + 1...c.count {
            let w = String(c[i..<j])
            guard words.contains(w) else { continue }
            for rest in sentences(j) {
                r.append(rest.isEmpty ? w : w + " " + rest)
            }
        }
        memo[i] = r
        return r
    }
    return sentences(0)
}"""},
 ],
 "dry": {"intro": "\"catsanddog\" · approach 2",
  "headers": ["Start", "Words found", "sentences(start)"],
  "rows": [["7","dog","[dog]"],["3 (sand…)","sand → 7","[sand dog]"],["4 (and…)","and → 7","[and dog]"],["0","cat → 3, cats → 4","[cat sand dog, cats and dog] ✓"]],
  "hit": 3},
 "side": [["Backtracking", "O(2ⁿ·n)", "O(n)", "Small n"],
          ["Memo lists", "O(n² + out)", "O(out)", "Default answer"]],
 "trigger": "<b>List every</b> segmentation → backtracking, memoising the sentence lists per index.",
 "edges": "No segmentation → [] · reused words · output size dominates.",
 "related": "#139 Word Break · #131 Palindrome Partitioning · #472 Concatenated Words",
 "recall": "sentences(i) = word + \" \" + each of sentences(j); memo by i.",
}

WILDCARD = {
 "id": "wildcard-matching", "lc": 44, "title": "Wildcard Matching", "diff": "Hard",
 "tags": ["Pattern DP", "Greedy backtracking"], "tech": "'*' = match empty (left) or one more char (up)",
 "problem": ["Pattern p uses '?' (any single character) and '*' (any sequence, including empty). Return true if p matches all of s.",
             "dp[i][j] = s[..i] matches p[..j]. A letter or '?' must match s's last char: take the diagonal. A '*' either matches nothing (dp[i][j − 1]) or swallows one more character of s (dp[i − 1][j]). A greedy scan remembering the last '*' also works in O(1) space."],
 "bullets": ["0 ≤ |s|, |p| ≤ 2000; s lowercase; p lowercase, '?' or '*'."],
 "example": "\"aa\", \"a\" → false\n\"aa\", \"*\" → true\n\"cb\", \"?a\" → false\n\"adceb\", \"*a*b\" → true",
 "example_note": "The match must cover all of s.",
 "approaches": [
  {"title": "Memoised recursion", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "f(i, j) = s[i…] matches p[j…]. '*': skip it, or consume s[i] and stay on the star.",
   "steps": ["j == m → i == n.", "'*' → f(i, j + 1) || (i &lt; n && f(i + 1, j)).", "Else chars match and f(i + 1, j + 1)."],
   "note": "Two choices per star; memo keeps it polynomial.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    var memo: [Int: Bool] = [:]
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        if let v = memo[i * 2001 + j] { return v }
        let v: Bool
        if b[j] == "*" {
            v = f(i, j + 1) || (i < a.count && f(i + 1, j))
        } else {
            v = i < a.count && (b[j] == "?" || b[j] == a[i])
                && f(i + 1, j + 1)
        }
        memo[i * 2001 + j] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Bottom-up table", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[0][j] is true only while p[..j] is all stars. Fill row by row.",
   "steps": ["'*': dp[i][j] = dp[i][j − 1] || dp[i − 1][j].", "Else dp[i − 1][j − 1] && chars match.", "Return dp[n][m]."],
   "note": "Rolls to one row like LCS.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p), n = a.count, m = b.count
    let row = [Bool](repeating: false, count: m + 1)
    var dp = [[Bool]](repeating: row, count: n + 1)
    dp[0][0] = true
    for j in stride(from: 1, through: m, by: 1) {
        dp[0][j] = dp[0][j - 1] && b[j - 1] == "*"
    }
    for i in stride(from: 1, through: n, by: 1) {
        for j in stride(from: 1, through: m, by: 1) {
            if b[j - 1] == "*" {
                dp[i][j] = dp[i][j - 1] || dp[i - 1][j]  // empty / one more
            } else {
                dp[i][j] = dp[i - 1][j - 1]
                    && (b[j - 1] == "?" || b[j - 1] == a[i - 1])
            }
        }
    }
    return dp[n][m]
}"""},
  {"title": "Greedy with the last star", "time": "O(n · m) worst", "space": "O(1)",
   "intuition": "match greedily. On a '*', remember where it is and where s was. On a mismatch, go back to just after that star and let it swallow one more character.",
   "steps": ["Match or '?' → advance both.", "'*' → star = j, mark = i, j += 1.", "Mismatch with a star → j = star + 1, mark += 1, i = mark.", "Finally skip trailing stars."],
   "note": "Only the last star matters: an earlier one can't do better.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    var i = 0, j = 0, star = -1, mark = 0
    while i < a.count {
        if j < b.count && (b[j] == "?" || b[j] == a[i]) {
            i += 1; j += 1
        } else if j < b.count && b[j] == "*" {
            star = j; mark = i; j += 1  // star matches empty first
        } else if star >= 0 {
            j = star + 1; mark += 1; i = mark  // star takes one more
        } else {
            return false
        }
    }
    while j < b.count && b[j] == "*" { j += 1 }
    return j == b.count
}"""},
 ],
 "dry": {"intro": "\"adceb\", \"*a*b\" · approach 3",
  "headers": ["i", "j", "Event", "star, mark"],
  "rows": [["0","0","'*' saved","0, 0"],["0","1","a = a","0, 0"],["1","2","'*' saved","2, 1"],["1","3","d ≠ b → star takes d","2, 2"],["2, 3","3","c, e ≠ b → star takes them","2, 4"],["4","3","b = b → i 5, j 4 = end","true ✓"]],
  "hit": 5},
 "side": [["Memo", "O(nm)", "O(nm)", "From the recursion"],
          ["Table", "O(nm)", "O(nm)", "Safe default"],
          ["Greedy last star", "O(nm) worst", "O(1)", "Fast in practice"]],
 "trigger": "Match with <b>? and *</b> (any sequence) → dp: star = left (empty) or up (one more char).",
 "edges": "Empty s with p = \"***\" → true · empty p → s empty · consecutive stars.",
 "related": "#10 Regular Expression Matching · #72 Edit Distance · #1023 Camelcase Matching",
 "recall": "'*': dp[i][j − 1] || dp[i − 1][j]; else diag && match.",
}

REGEX = {
 "id": "regular-expression-matching", "lc": 10, "title": "Regular Expression Matching", "diff": "Hard",
 "tags": ["Pattern DP", "Recursion"], "tech": "x* = skip the pair, or match one x and stay on the pair",
 "problem": ["Pattern p uses '.' (any single character) and '*' (zero or more of the element before it). Return true if p matches all of s.",
             "Unlike wildcard, '*' belongs to the character before it. Look at p[j] together with p[j + 1]: if a star follows, either use zero copies (skip both, j + 2) or, if s[i] matches p[j], consume one character and keep the same pair. Otherwise match one character and move both."],
 "bullets": ["1 ≤ |s| ≤ 20; 1 ≤ |p| ≤ 20; every '*' follows a valid character."],
 "example": "\"aa\", \"a\" → false\n\"aa\", \"a*\" → true\n\"ab\", \".*\" → true\n\"aab\", \"c*a*b\" → true",
 "example_note": "Last: c* matches zero c's, a* matches \"aa\".",
 "approaches": [
  {"title": "Plain recursion", "time": "exponential", "space": "O(n + m) stack",
   "intuition": "first = does s[i] match p[j]? With a star next: skip the pair, or (first) consume s[i] and stay.",
   "steps": ["j == m → i == n.", "Star next: f(i, j + 2) || (first && f(i + 1, j)).", "Else first && f(i + 1, j + 1)."],
   "note": "Fine at length 20 but not in general.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        let first = i < a.count && (b[j] == "." || b[j] == a[i])
        if j + 1 < b.count && b[j + 1] == "*" {
            return f(i, j + 2) || (first && f(i + 1, j))  // 0 or 1+
        }
        return first && f(i + 1, j + 1)
    }
    return f(0, 0)
}"""},
  {"title": "Memoised recursion", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "the same function only ever sees (n + 1)(m + 1) distinct arguments: cache them.",
   "steps": ["memo[i][j] as Bool?.", "Same three cases."],
   "note": "Top-down is the clearest correct version.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p)
    let row = [Bool?](repeating: nil, count: b.count + 1)
    var memo = [[Bool?]](repeating: row, count: a.count + 1)
    func f(_ i: Int, _ j: Int) -> Bool {
        if j == b.count { return i == a.count }
        if let v = memo[i][j] { return v }
        let first = i < a.count && (b[j] == "." || b[j] == a[i])
        let v = j + 1 < b.count && b[j + 1] == "*"
            ? f(i, j + 2) || (first && f(i + 1, j))
            : first && f(i + 1, j + 1)
        memo[i][j] = v
        return v
    }
    return f(0, 0)
}"""},
  {"title": "Bottom-up from the ends", "time": "O(n · m)", "space": "O(n · m)",
   "intuition": "dp[i][j] = s[i…] matches p[j…]. Fill i from n down to 0 and j from m − 1 down, so every referenced cell is ready.",
   "steps": ["dp[n][m] = true.", "Same transition as the recursion.", "Return dp[0][0]."],
   "note": "Row i = n matters: patterns like a*b* match the empty suffix.",
   "code": """func isMatch(_ s: String, _ p: String) -> Bool {
    let a = Array(s), b = Array(p), n = a.count, m = b.count
    let row = [Bool](repeating: false, count: m + 2)
    var dp = [[Bool]](repeating: row, count: n + 2)
    dp[n][m] = true  // both empty
    for i in stride(from: n, through: 0, by: -1) {
        for j in stride(from: m - 1, through: 0, by: -1) {
            let first = i < n && (b[j] == "." || b[j] == a[i])
            if j + 1 < m && b[j + 1] == "*" {
                dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j])
            } else {
                dp[i][j] = first && dp[i + 1][j + 1]
            }
        }
    }
    return dp[0][0]
}"""},
 ],
 "dry": {"intro": "\"aab\", \"c*a*b\" · approach 2 (call path that succeeds)",
  "headers": ["Call", "Pattern part", "Choice"],
  "rows": [["f(0, 0)","c*","c ≠ a → zero c's → f(0, 2)"],["f(0, 2)","a*","a matches → f(1, 2)"],["f(1, 2)","a*","a matches → f(2, 2)"],["f(2, 2)","a*","b ≠ a → zero more → f(2, 4)"],["f(2, 4)","b","b = b → f(3, 5)"],["f(3, 5)","end","i == 3 == n → true ✓"]],
  "hit": 5},
 "side": [["Recursion", "exponential", "O(n + m)", "Shows the cases"],
          ["Memo", "O(nm)", "O(nm)", "Default answer"],
          ["Table", "O(nm)", "O(nm)", "No recursion"]],
 "trigger": "Match with <b>. and x*</b> (star repeats the previous element) → look at pairs: skip x*, or eat one char and stay.",
 "edges": "Empty s with \"a*b*\" → true · \".*\" matches anything · star at index 1 only after a char.",
 "related": "#44 Wildcard Matching · #72 Edit Distance · #1143 Longest Common Subsequence",
 "recall": "star next: f(i, j + 2) || (first && f(i + 1, j)); else first && f(i + 1, j + 1).",
}

TWO_STRING = [LCS, EDIT, INTERLEAVE, BALANCED, DISTINCT, SCS]
SEGMENT = [WORD_BREAK, WORD_BREAK2]
PATTERN = [WILDCARD, REGEX]

TOPIC = {
    "num": "30",
    "name": "String DP",
    "slug": "stringdp",
    "lead": "String DP puts <b>prefix lengths</b> in the state. With two strings the table is dp[i][j] for the first i characters of one and the first j of the other, and each cell looks at three neighbours: <b>diagonal</b> (both last characters used), <b>up</b> (drop one from the first) and <b>left</b> (drop one from the second). With one string and a dictionary, dp[i] asks whether the prefix ends on a word boundary. Most tables roll down to a single row plus a saved diagonal.",
    "subtopics": [
        {"name": "Two-String DP",
         "spot": "two strings compared in order: common subsequence, edits, interleaving, counting matches, shortest merge.",
         "move": "dp[i][j] over prefixes; match → diagonal, otherwise combine up and left; borders are the empty-prefix answers.",
         "template": """for i in 1...n {
    for j in 1...m {
        dp[i][j] = a[i - 1] == b[j - 1]
            ? onMatch(dp[i - 1][j - 1])
            : best(dp[i - 1][j],
                   dp[i][j - 1])
    }
}""",
         "ids": [p["id"] for p in TWO_STRING]},
        {"name": "Segmentation",
         "spot": "split one string into dictionary words: can it be done, or list every way.",
         "move": "dp[i] = some word ends at i and dp[i − len] holds; for all splits, memoise the list per start index.",
         "template": """dp[0] = true
for i in 1...n {
    for len in 1...min(maxLen, i)
        where dp[i - len] {
        if words.contains(piece(i - len, i)) {
            dp[i] = true; break
        }
    }
}""",
         "ids": [p["id"] for p in SEGMENT]},
        {"name": "Pattern Matching DP",
         "spot": "a pattern with wildcards ('?', '*', '.', 'x*') must match a whole string.",
         "move": "dp over (string position, pattern position); a star branches into \"match nothing\" or \"eat one more character and stay\".",
         "template": """if starAt(j) {
    v = f(i, next(j))  // zero
        || (i < n && fits(i, j)
            && f(i + 1, j))  // one more
} else {
    v = i < n && fits(i, j)
        && f(i + 1, j + 1)
}""",
         "ids": [p["id"] for p in PATTERN]},
    ],
}

PROBLEMS = TWO_STRING + SEGMENT + PATTERN
