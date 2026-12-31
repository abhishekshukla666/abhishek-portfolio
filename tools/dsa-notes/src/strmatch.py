# Topic 35 · String Matching (AlgoMaster AM-600; no sub-topics → cheat card). 6 problems.
# Tested in /home/claude/tests/sm_ports.py.

REPEATED_PATTERN = {
 "id": "repeated-substring-pattern", "lc": 459, "title": "Repeated Substring Pattern", "diff": "Easy",
 "tags": ["KMP", "Prefix function", "String trick"], "tech": "s is a repeat iff s occurs inside (s + s) minus its ends",
 "problem": ["Return true if s can be built by repeating one of its proper substrings several times.",
             "If s = t·t·…·t, then s + s contains s starting somewhere other than 0 or n, so s appears in (s + s) with the first and last characters removed. KMP gives another view: lps[n − 1] is the longest proper prefix that is also a suffix, and s is periodic exactly when the leftover n − lps divides n."],
 "bullets": ["1 ≤ s.length ≤ 10⁴; lowercase letters."],
 "example": "\"abab\" → true\n\"aba\" → false\n\"abcabcabcabc\" → true",
 "example_note": "Third: \"abc\" × 4 (also \"abcabc\" × 2).",
 "approaches": [
  {"title": "Try every block length", "time": "O(n · d(n))", "space": "O(n)",
   "intuition": "a block length L must divide n; check whether the first L characters tile the string.",
   "steps": ["For L in 1 … n / 2 with n % L == 0.", "s[i] == s[i % L] for all i → true."],
   "note": "d(n) = number of divisors, small in practice.",
   "code": """func repeatedSubstringPattern(_ s: String) -> Bool {
    let c = Array(s), n = c.count
    for L in stride(from: 1, through: n / 2, by: 1) where n % L == 0 {
        if c.indices.allSatisfy({ c[$0] == c[$0 % L] }) { return true }
    }
    return false
}"""},
  {"title": "Look for s inside (s + s)[1 ..< 2n − 1]", "time": "O(n) with KMP", "space": "O(n)",
   "intuition": "removing the first and last characters destroys the two trivial copies; any copy left means s is a rotation of itself, which happens only for repeats.",
   "steps": ["t = (s + s) without its first and last character.", "Return t contains s."],
   "note": "contains may be quadratic in the worst case; KMP makes it linear.",
   "code": """func repeatedSubstringPattern(_ s: String) -> Bool {
    let t = (s + s).dropFirst().dropLast()  // no trivial copies
    return t.contains(s)
}"""},
  {"title": "Prefix function (KMP)", "time": "O(n)", "space": "O(n)",
   "intuition": "lps[i] = length of the longest proper prefix of s[0…i] that is also its suffix. With L = lps[n − 1] &gt; 0, the smallest period is n − L; s repeats iff it divides n.",
   "steps": ["Build lps: on mismatch fall back k = lps[k − 1]; on match k += 1.", "L = lps[n − 1].", "L &gt; 0 && n % (n − L) == 0."],
   "note": "prefixFunction is reused by the rest of this topic.",
   "code": """func prefixFunction(_ p: [Character]) -> [Int] {
    var lps = [Int](repeating: 0, count: p.count), k = 0
    for i in stride(from: 1, to: p.count, by: 1) {
        while k > 0 && p[i] != p[k] { k = lps[k - 1] }  // fall back
        if p[i] == p[k] { k += 1 }
        lps[i] = k
    }
    return lps
}

func repeatedSubstringPattern(_ s: String) -> Bool {
    let n = s.count, L = prefixFunction(Array(s)).last!
    return L > 0 && n % (n - L) == 0  // period n − L divides n
}"""},
 ],
 "dry": {"intro": "\"abcabcabcabc\" · approach 3",
  "headers": ["i", "0–2", "3", "4", "5", "…", "11"],
  "rows": [["s[i]","a b c","a","b","c","…","c"],["lps[i]","0 0 0","1","2","3","…","9"]],
  "hit": 1,
  "note": "L = 9, period 12 − 9 = 3, and 12 % 3 == 0 → true ✓."},
 "side": [["Block lengths", "O(n·d(n))", "O(n)", "Direct check"],
          ["(s + s) trick", "O(n)", "O(n)", "Shortest code"],
          ["Prefix function", "O(n)", "O(n)", "Interview default"]],
 "trigger": "Is a string <b>periodic</b> → s in (s + s)[1…−1], or period n − lps[n − 1] divides n.",
 "edges": "Single character → false · all same letters → true · \"aba\" (border but not a repeat).",
 "related": "#686 Repeated String Match · #1392 Longest Happy Prefix · #28 Find the Index of the First Occurrence",
 "recall": "L = lps.last; L &gt; 0 && n % (n − L) == 0.",
}

REPEATED_MATCH = {
 "id": "repeated-string-match", "lc": 686, "title": "Repeated String Match", "diff": "Medium",
 "tags": ["String search", "KMP"], "tech": "Only ⌈|b| / |a|⌉ or one more copy can work",
 "problem": ["Return the minimum number of times a must be repeated so that b is a substring of the result, or −1 if impossible.",
             "A match of b covers at least ⌈|b| / |a|⌉ copies. It may start in the middle of a copy, needing one more copy at the end, but never more: starting later than position |a| would just shift into the next copy. So check q = ⌈|b|/|a|⌉ and q + 1 copies. KMP can scan the infinite repetition directly without building it."],
 "bullets": ["1 ≤ |a|, |b| ≤ 10⁴; lowercase letters."],
 "example": "\"abcd\", \"cdabcdab\" → 3\n\"a\", \"aa\" → 2\n\"abc\", \"wxyz\" → -1",
 "example_note": "First: \"abcdabcdabcd\" contains it.",
 "approaches": [
  {"title": "Build q and q + 1 copies", "time": "O(|a| + |b|) · search", "space": "O(|a| + |b|)",
   "intuition": "repeat a until it's at least as long as b; test it and one more copy.",
   "steps": ["t = a repeated until |t| ≥ |b|; count = q.", "b in t → q; b in t + a → q + 1.", "Else −1."],
   "note": "Search cost depends on the library's contains.",
   "code": """func repeatedStringMatch(_ a: String, _ b: String) -> Int {
    var t = a, q = 1
    while t.count < b.count {
        t += a
        q += 1
    }
    if t.contains(b) { return q }
    if (t + a).contains(b) { return q + 1 }  // match straddles
    return -1
}"""},
  {"title": "KMP over the virtual repetition", "time": "O(|a| + |b|)", "space": "O(|b|)",
   "intuition": "read a[i % |a|] as the text for i = 0 … |a| + |b| − 1 (any match must start inside the first copy). When KMP completes a match ending at index i, the copies used are ⌈(i + 1) / |a|⌉.",
   "steps": ["lps of b (prefixFunction from #459).", "Scan the virtual text with the KMP matcher.", "Full match → ⌈(i + 1) / n⌉; else −1."],
   "note": "No repeated string is ever built.",
   "code": """func repeatedStringMatch(_ a: String, _ b: String) -> Int {
    let t = Array(a), p = Array(b), n = t.count
    let lps = prefixFunction(p)  // from #459
    var j = 0
    for i in 0..<(n + p.count) {  // starts must lie in copy 1
        let ch = t[i % n]
        while j > 0 && ch != p[j] { j = lps[j - 1] }
        if ch == p[j] { j += 1 }
        if j == p.count { return (i + 1 + n - 1) / n }  // ceil
    }
    return -1
}"""},
 ],
 "dry": {"intro": "a = \"abcd\", b = \"cdabcdab\" · approach 2",
  "headers": ["i", "a[i % 4]", "j after"],
  "rows": [["0, 1","a, b","0, 0"],["2, 3","c, d","1, 2"],["4 … 7","a b c d","3 … 6"],["8, 9","a, b","7, 8 = |b|"]],
  "hit": 3,
  "note": "Match ends at i = 9 → ⌈10 / 4⌉ = 3 copies ✓."},
 "side": [["q and q + 1 copies", "O(|a| + |b|)·search", "O(|a| + |b|)", "Quick to write"],
          ["KMP virtual text", "O(|a| + |b|)", "O(|b|)", "Default answer"]],
 "trigger": "Search inside a <b>repeated</b> text → bound the copies, or run KMP over index % |a|.",
 "edges": "b shorter than a · b needs a letter a lacks → −1 · a == b → 1.",
 "related": "#459 Repeated Substring Pattern · #28 Find the Index of the First Occurrence · #796 Rotate String",
 "recall": "check ⌈|b|/|a|⌉ and +1; or KMP over a[i % n] for i &lt; n + |b|.",
}

DISTINCT_SUBSTRINGS = {
 "id": "number-distinct-substrings", "lc": 1698, "title": "Number of Distinct Substrings in a String", "diff": "Medium",
 "tags": ["Trie", "Rolling hash"], "tech": "Insert every suffix into a trie; each new node is a new substring",
 "problem": ["Return the number of distinct non-empty substrings of s.",
             "Every substring is a prefix of some suffix. Insert all suffixes into a trie: each path from the root spells a distinct substring, so the number of trie nodes (excluding the root) is the answer. Hashing every substring of each length gives the same count with less memory per item."],
 "bullets": ["1 ≤ s.length ≤ 500; lowercase letters. Follow-up: O(n) (suffix automaton)."],
 "example": "\"aabbaba\" → 21\n\"abcdefg\" → 28",
 "example_note": "All distinct letters: n(n + 1) / 2 = 28.",
 "approaches": [
  {"title": "Set of all substrings", "time": "O(n³)", "space": "O(n³) chars",
   "intuition": "generate every substring and let a set remove duplicates.",
   "steps": ["For each start i and end j &gt; i.", "Insert String(s[i..&lt;j]).", "Return set.count."],
   "note": "Fine at n = 500, but heavy on memory.",
   "code": """func countDistinct(_ s: String) -> Int {
    let c = Array(s)
    var seen = Set<String>()
    for i in c.indices {
        for j in i + 1...c.count { seen.insert(String(c[i..<j])) }
    }
    return seen.count
}"""},
  {"title": "Double rolling hash per length", "time": "O(n²)", "space": "O(n)",
   "intuition": "prefix hashes give any substring's hash in O(1). For each length, count distinct hashes; two moduli make collisions practically impossible.",
   "steps": ["Prefix hashes h1, h2 and powers for two moduli.", "For each L: set of (hash1, hash2) packed in one Int.", "Sum the set sizes."],
   "note": "h1 · M2 + h2 &lt; 10¹⁸ fits in Int.",
   "code": """func countDistinct(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) }, n = c.count, base = 131
    let mods = [1_000_000_007, 998_244_353]
    var h = [[Int]](repeating: [Int](repeating: 0, count: n + 1), count: 2)
    var pw = h
    for k in 0..<2 {
        pw[k][0] = 1
        for i in 0..<n {
            h[k][i + 1] = (h[k][i] * base + c[i]) % mods[k]
            pw[k][i + 1] = pw[k][i] * base % mods[k]
        }
    }
    func sub(_ k: Int, _ i: Int, _ L: Int) -> Int {  // hash of c[i..<i+L]
        let m = mods[k]
        return ((h[k][i + L] - h[k][i] * pw[k][L]) % m + m) % m
    }
    var total = 0
    for L in stride(from: 1, through: n, by: 1) {
        var seen = Set<Int>()
        for i in 0...(n - L) { seen.insert(sub(0, i, L) * mods[1] + sub(1, i, L)) }
        total += seen.count
    }
    return total
}"""},
  {"title": "Trie of all suffixes", "time": "O(n²)", "space": "O(n² · 26) worst",
   "intuition": "walk each suffix down an array-based trie; whenever a child is missing, create it and count one new substring.",
   "steps": ["Node = 26 child indices (0 = none).", "For each start i, walk s[i…], creating missing nodes.", "Answer = nodes created."],
   "note": "Exact: no hashing involved.",
   "code": """func countDistinct(_ s: String) -> Int {
    let c = s.utf8.map { Int($0) - 97 }
    var next = [[Int]](repeating: [Int](repeating: 0, count: 26), count: 1)
    var count = 0
    for i in c.indices {
        var node = 0  // root
        for ch in c[i...] {
            if next[node][ch] == 0 {
                next.append([Int](repeating: 0, count: 26))
                next[node][ch] = next.count - 1
                count += 1  // a substring not seen before
            }
            node = next[node][ch]
        }
    }
    return count
}"""},
 ],
 "dry": {"intro": "\"aabbaba\" · approach 3 (new nodes per suffix)",
  "headers": ["Suffix", "New nodes", "Running total"],
  "rows": [["aabbaba","7","7"],["abbaba","5","12"],["bbaba","5","17"],["baba","3","20"],["aba","1","21"],["ba, a","0","21 ✓"]],
  "hit": 5},
 "side": [["Substring set", "O(n³)", "O(n³)", "Brute force"],
          ["Rolling hash", "O(n²)", "O(n)", "Low memory"],
          ["Suffix trie", "O(n²)", "O(26n²)", "Default answer"]],
 "trigger": "Count or compare <b>all substrings</b> → suffix trie (prefixes of suffixes) or rolling hashes per length.",
 "edges": "All same letter → n · all distinct → n(n + 1)/2 · n = 1.",
 "related": "#1044 Longest Duplicate Substring · #208 Implement Trie · #2261 K Divisible Elements Subarrays",
 "recall": "insert every suffix into a trie; answer = new nodes.",
}

SHORTEST_PAL = {
 "id": "shortest-palindrome", "lc": 214, "title": "Shortest Palindrome", "diff": "Hard",
 "tags": ["KMP", "Rolling hash", "Palindromes"], "tech": "Longest palindromic prefix = lps of s + \"#\" + reverse(s)",
 "problem": ["Add characters only in front of s to make it a palindrome. Return the shortest such palindrome.",
             "Keep the longest prefix of s that is already a palindrome; the rest, reversed, goes in front. A prefix of s is a palindrome when it equals a suffix of reverse(s). So the answer comes from the longest border of s + \"#\" + reverse(s), which the prefix function computes in O(n). The # stops a border from crossing the middle."],
 "bullets": ["0 ≤ s.length ≤ 5 · 10⁴; lowercase letters."],
 "example": "\"aacecaaa\" → \"aaacecaaa\"\n\"abcd\" → \"dcbabcd\"",
 "example_note": "First: \"aacecaa\" is already a palindrome; add one \"a\".",
 "approaches": [
  {"title": "Test prefixes from longest", "time": "O(n²)", "space": "O(n)",
   "intuition": "find the longest k with s[0..&lt;k] a palindrome by direct checking.",
   "steps": ["For k = n down to 0: is s[..&lt;k] a palindrome?", "Answer = reverse(s[k…]) + s."],
   "note": "Quadratic on \"aaaa…ab\".",
   "code": """func shortestPalindrome(_ s: String) -> String {
    let c = Array(s)
    func isPal(_ k: Int) -> Bool {  // is c[0..<k] a palindrome?
        var i = 0, j = k - 1
        while i < j {
            if c[i] != c[j] { return false }
            i += 1; j -= 1
        }
        return true
    }
    var k = c.count
    while !isPal(k) { k -= 1 }
    return String(c[k...].reversed()) + s
}"""},
  {"title": "Rolling hash of prefix and its reverse", "time": "O(n)", "space": "O(n)",
   "intuition": "grow the prefix one character at a time, keeping its forward hash and the hash of its reversal. Equal hashes (verified) mark a palindromic prefix.",
   "steps": ["fwd = fwd · B + c; bwd = bwd + c · Bⁱ.", "fwd == bwd → candidate; verify.", "Keep the longest."],
   "note": "Verification keeps it exact; on random text it rarely runs.",
   "code": """func shortestPalindrome(_ s: String) -> String {
    let c = Array(s.utf8), mod = 1_000_000_007, base = 131
    var fwd = 0, bwd = 0, pw = 1, best = 0
    for i in c.indices {
        let x = Int(c[i])
        fwd = (fwd * base + x) % mod  // hash of c[0...i]
        bwd = (bwd + x * pw) % mod  // hash of its reverse
        pw = pw * base % mod
        if fwd == bwd && c[0...i].elementsEqual(c[0...i].reversed()) {
            best = i + 1
        }
    }
    let tail = c[best...].reversed().map { Character(UnicodeScalar($0)) }
    return String(tail) + s
}"""},
  {"title": "Prefix function of s + # + reverse(s)", "time": "O(n)", "space": "O(n)",
   "intuition": "the last lps value of t = s + \"#\" + reverse(s) is the longest prefix of s that equals a suffix of reverse(s), i.e. the longest palindromic prefix.",
   "steps": ["t = s + \"#\" + reverse(s).", "k = prefixFunction(t).last.", "Answer = reverse(s[k…]) + s."],
   "note": "The separator keeps k ≤ n.",
   "code": """func shortestPalindrome(_ s: String) -> String {
    let c = Array(s)
    if c.isEmpty { return s }
    let t = c + ["#"] + c.reversed()
    let k = prefixFunction(t).last!  // from #459
    return String(c[k...].reversed()) + s
}"""},
 ],
 "dry": {"intro": "\"aacecaaa\" · approach 3",
  "headers": ["Step", "Value"],
  "rows": [["t","aacecaaa # aaacecaa"],["lps tail","… 3 4 5 6 7"],["k","7 → \"aacecaa\" is a palindrome"],["add","reverse(\"a\") + s = \"aaacecaaa\" ✓"]],
  "hit": 3},
 "side": [["Test prefixes", "O(n²)", "O(n)", "Brute force"],
          ["Rolling hash", "O(n)", "O(n)", "No KMP needed"],
          ["Prefix function", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Longest <b>palindromic prefix</b> → border of s + \"#\" + reverse(s).",
 "edges": "Empty → \"\" · already a palindrome → s · no repeated letters → reverse(s[1…]) + s.",
 "related": "#5 Longest Palindromic Substring · #1392 Longest Happy Prefix · #336 Palindrome Pairs",
 "recall": "k = lps(s + # + rev s).last; return rev(s[k…]) + s.",
}

HAPPY_PREFIX = {
 "id": "longest-happy-prefix", "lc": 1392, "title": "Longest Happy Prefix", "diff": "Hard",
 "tags": ["KMP", "Rolling hash"], "tech": "Answer = s[..< lps[n − 1]]",
 "problem": ["A happy prefix is a non-empty prefix that is also a suffix, excluding s itself. Return the longest one, or \"\".",
             "That's exactly what the prefix function's last value measures: lps[n − 1] is the length of the longest proper prefix of s that is also a suffix. Rolling hashes can find it too, by comparing the hash of each prefix with the hash of the suffix of the same length."],
 "bullets": ["1 ≤ s.length ≤ 10⁵; lowercase letters."],
 "example": "\"level\" → \"l\"\n\"ababab\" → \"abab\"",
 "example_note": "Prefix and suffix may overlap: \"abab\" is both.",
 "approaches": [
  {"title": "Compare each prefix with the suffix", "time": "O(n²)", "space": "O(1)",
   "intuition": "try lengths from n − 1 down; the first match is the longest.",
   "steps": ["For L = n − 1 … 1.", "s[..&lt;L] == s[n − L…] → return it.", "Else \"\"."],
   "note": "Worst case on \"aaaa…ab\".",
   "code": """func longestPrefix(_ s: String) -> String {
    let c = Array(s), n = c.count
    for L in stride(from: n - 1, through: 1, by: -1)
        where c[0..<L].elementsEqual(c[(n - L)...]) {
        return String(c[0..<L])
    }
    return ""
}"""},
  {"title": "Rolling hash from both ends", "time": "O(n)", "space": "O(1)",
   "intuition": "extend the prefix hash forward and the suffix hash backward together; equal hashes for length L are a candidate (verify to be exact).",
   "steps": ["pre = pre · B + s[i]; suf = suf + s[n − 1 − i] · Bⁱ.", "Equal and verified → best = i + 1.", "Return s[..&lt;best]."],
   "note": "Verification only runs on hash matches.",
   "code": """func longestPrefix(_ s: String) -> String {
    let c = Array(s.utf8), n = c.count, mod = 1_000_000_007, base = 131
    var pre = 0, suf = 0, pw = 1, best = 0
    for i in 0..<(n - 1) {
        pre = (pre * base + Int(c[i])) % mod
        suf = (suf + Int(c[n - 1 - i]) * pw) % mod
        pw = pw * base % mod
        let L = i + 1
        if pre == suf && c[0..<L].elementsEqual(c[(n - L)...]) {
            best = L
        }
    }
    return String(decoding: c[0..<best], as: UTF8.self)
}"""},
  {"title": "Prefix function", "time": "O(n)", "space": "O(n)",
   "intuition": "build lps for the whole string; its last value is the length of the longest border.",
   "steps": ["lps = prefixFunction(s).", "Return the first lps[n − 1] characters."],
   "note": "Shortest correct solution.",
   "code": """func longestPrefix(_ s: String) -> String {
    let c = Array(s)
    let k = prefixFunction(c).last!  // from #459
    return String(c[0..<k])
}"""},
 ],
 "dry": {"intro": "\"ababab\" · approach 3",
  "headers": ["i", "0", "1", "2", "3", "4", "5"],
  "rows": [["s[i]","a","b","a","b","a","b"],["lps[i]","0","0","1","2","3","4"]],
  "hit": 1,
  "note": "lps[5] = 4 → \"abab\" ✓."},
 "side": [["Compare lengths", "O(n²)", "O(1)", "Brute force"],
          ["Rolling hash", "O(n)", "O(1)", "Alternative"],
          ["Prefix function", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Longest string that is <b>both prefix and suffix</b> → the last value of the prefix function.",
 "edges": "No border → \"\" · all same letter → n − 1 letters · single character → \"\".",
 "related": "#459 Repeated Substring Pattern · #214 Shortest Palindrome · #28 Find the Index of the First Occurrence",
 "recall": "s[..&lt; prefixFunction(s).last].",
}

LONGEST_DUP = {
 "id": "longest-duplicate-substring", "lc": 1044, "title": "Longest Duplicate Substring", "diff": "Hard",
 "tags": ["Binary search", "Rabin–Karp", "Rolling hash"], "tech": "Binary search the length; Rabin–Karp finds a repeat of that length",
 "problem": ["Return any longest substring of s that occurs at least twice (occurrences may overlap), or \"\".",
             "If a duplicate of length L exists, one of length L − 1 does too (drop its last character), so the answer's length can be binary searched. For a fixed L, slide a rolling hash over all windows and look for two equal windows, comparing the actual characters when hashes match."],
 "bullets": ["2 ≤ s.length ≤ 3 · 10⁴; lowercase letters."],
 "example": "\"banana\" → \"ana\"\n\"abcd\" → \"\"",
 "example_note": "\"ana\" appears at 1 and 3 (overlapping).",
 "approaches": [
  {"title": "Longest length first, set of windows", "time": "O(n³)", "space": "O(n²)",
   "intuition": "for L from n − 1 down, put every window of length L in a set; the first repeat wins.",
   "steps": ["For L = n − 1 … 1.", "Window already in the set → return it.", "Else \"\"."],
   "note": "Hopeless at n = 3 · 10⁴; good for checking.",
   "code": """func longestDupSubstring(_ s: String) -> String {
    let c = Array(s), n = c.count
    for L in stride(from: n - 1, through: 1, by: -1) {
        var seen = Set<String>()
        for i in 0...(n - L) {
            let w = String(c[i..<i + L])
            if !seen.insert(w).inserted { return w }  // second copy
        }
    }
    return ""
}"""},
  {"title": "Binary search + Rabin–Karp", "time": "O(n log n) expected", "space": "O(n)",
   "intuition": "find(L) slides a hash over windows of length L, bucketing start indices by hash and comparing characters on a hash hit. Binary search keeps the largest L for which find succeeds.",
   "steps": ["Rolling hash: h = h · B + c − c_old · B^L (mod p).", "Bucket starts by hash; verify on a hit.", "lo/hi binary search over L."],
   "note": "Verifying matches makes a single modulus safe.",
   "code": """func longestDupSubstring(_ s: String) -> String {
    let c = s.utf8.map { Int($0) }, n = c.count
    let mod = 1_000_000_007, base = 131
    func find(_ L: Int) -> Int? {  // start of a repeated window
        var h = 0, top = 1, buckets: [Int: [Int]] = [:]
        for _ in 0..<L { top = top * base % mod }  // base^L
        for i in 0..<n {
            h = (h * base + c[i]) % mod
            if i >= L { h = ((h - c[i - L] * top) % mod + mod) % mod }
            guard i >= L - 1 else { continue }
            let start = i - L + 1
            for o in buckets[h, default: []]
                where c[o..<o + L] == c[start..<start + L] {
                return start  // verified, not just a hash match
            }
            buckets[h, default: []].append(start)
        }
        return nil
    }
    var lo = 1, hi = n - 1, best = (0, 0)  // (start, length)
    while lo <= hi {
        let mid = (lo + hi) / 2
        if let st = find(mid) { best = (st, mid); lo = mid + 1 }
        else { hi = mid - 1 }
    }
    return String(decoding: s.utf8.dropFirst(best.0).prefix(best.1),
                  as: UTF8.self)
}"""},
 ],
 "dry": {"intro": "\"banana\" · approach 2",
  "headers": ["lo, hi", "mid", "find(mid)", "Next"],
  "rows": [["1, 5","3","\"ana\" at 1 and 3","best = ana, lo = 4"],["4, 5","4","none","hi = 3"],["4, 3","","stop","\"ana\" ✓"]],
  "hit": 2},
 "side": [["Set by length", "O(n³)", "O(n²)", "Checking only"],
          ["Binary search + RK", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Longest substring with a property that's <b>monotone in length</b> → binary search L + rolling-hash window check.",
 "edges": "No duplicate → \"\" · all same letter → n − 1 letters · overlapping occurrences count.",
 "related": "#1062 Longest Repeating Substring · #718 Maximum Length of Repeated Subarray · #1698 Number of Distinct Substrings",
 "recall": "binary search L; Rabin–Karp windows; verify on hash hit.",
}

PROBLEMS = [REPEATED_PATTERN, REPEATED_MATCH, DISTINCT_SUBSTRINGS, SHORTEST_PAL, HAPPY_PREFIX, LONGEST_DUP]

TOPIC = {
    "num": "35",
    "name": "String Matching",
    "slug": "strmatch",
    "lead": "String matching finds patterns inside text faster than comparing every position. Two tools cover this list. The <b>prefix function</b> (KMP's lps array) records, for every prefix, the longest proper prefix that is also its suffix; it powers linear-time search, periods and palindromic prefixes. <b>Rolling hashes</b> (Rabin–Karp) give any substring's fingerprint in O(1), so windows of one length can be compared or counted at once; verify real characters when a hash matches. <code>prefixFunction</code> is defined once, in #459, and reused below.",
    "cheat_title": "String matching at a glance",
    "cheat": {
        "headers": ["Question", "Tool", "Key fact"],
        "rows": [
            ["Is s a repeat of a block?", "prefix function", "period n − lps[n − 1] divides n"],
            ["Find b in a repeated a", "KMP over a[i % n]", "start lies in the first copy"],
            ["Count distinct substrings", "suffix trie / hashes", "new trie node = new substring"],
            ["Longest palindromic prefix", "lps of s + # + rev(s)", "border = palindrome prefix"],
            ["Longest prefix = suffix", "prefix function", "answer length lps[n − 1]"],
            ["Longest repeated substring", "binary search + Rabin–Karp", "repeats are monotone in length"],
        ],
        "note": "Prefix function: on a mismatch fall back with <code>k = lps[k − 1]</code>, never back to 0 directly; each step is amortised O(1). Rolling hash: <code>h = h · B + c</code>, remove the outgoing char with <code>c · B^L</code>, and keep everything mod p.",
    },
}
