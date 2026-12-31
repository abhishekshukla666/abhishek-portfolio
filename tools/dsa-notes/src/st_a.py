# Stacks · Matching and Nesting (6), Cancellation and Simulation (8), Expression Evaluation (3), Stack Design (3).
# Tested in /home/claude/tests/st_ports.py.

VALID_PARENS = {
 "id": "valid-parentheses", "lc": 20, "title": "Valid Parentheses", "diff": "Easy",
 "tags": ["Stack", "Matching"], "tech": "Push openers, match closers",
 "problem": ["Given a string of <code>()[]{}</code>, return whether every bracket is closed by the right type in the right order.",
             "The most recent unclosed bracket must close first: last in, first out, which is exactly a stack."],
 "bullets": ["1 ≤ n ≤ 10⁴."],
 "example": "\"()[]{}\"  → true\n\"(]\"      → false\n\"([)]\"    → false\n\"{[]}\"    → true",
 "example_note": "\"([)]\" has the right counts but the wrong order.",
 "approaches": [
  {"title": "Delete matched pairs until nothing changes", "time": "O(n²)", "space": "O(n)",
   "intuition": "a valid string always has an adjacent pair like \"()\" somewhere. Delete those repeatedly; valid strings vanish.",
   "steps": ["Remove every \"()\", \"[]\", \"{}\".", "No change → valid iff empty."],
   "note": "Each round is O(n), and there can be n / 2 rounds.",
   "code": """func isValid(_ s: String) -> Bool {
    var s = s
    while true {  // needs Foundation (LeetCode imports it)
        let t = s.replacingOccurrences(of: "()", with: "")
                 .replacingOccurrences(of: "[]", with: "")
                 .replacingOccurrences(of: "{}", with: "")
        if t == s { return s.isEmpty }
        s = t
    }
}"""},
  {"title": "Stack of open brackets", "time": "O(n)", "space": "O(n)",
   "intuition": "push every opener. A closer must match the opener on top; pop it. At the end nothing may be left open.",
   "steps": ["Closer → pop; it must be the matching opener.", "Opener → push.", "Return stack.isEmpty."],
   "note": "<code>popLast()</code> returns nil on an empty stack, so a stray closer fails naturally.",
   "code": """func isValid(_ s: String) -> Bool {
    let pair: [Character: Character] = [")": "(", "]": "[",
                                        "}": "{"]
    var stack: [Character] = []
    for ch in s {
        if let open = pair[ch] {  // a closer
            guard stack.popLast() == open else { return false }
        } else {
            stack.append(ch)
        }
    }
    return stack.isEmpty
}"""},
 ],
 "dry": {"intro": "<code>\"{[]}\"</code> · approach 2",
  "headers": ["Char", "Action", "Stack"],
  "rows": [["{","push","{"],["[","push","{ ["],["]","pop [ ✓","{"],["}","pop { ✓","empty → true ✓"]],
  "hit": 3},
 "side": [["Delete pairs", "O(n²)", "O(n)", "Quick idea"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Nested opening / closing tokens → <b>stack</b>: push opens, pop on close.",
 "edges": "Starts with a closer · ends with an opener · odd length.",
 "related": "#22 Generate Parentheses · #32 Longest Valid Parentheses · #1249 Minimum Remove to Make Valid Parentheses",
 "recall": "Push openers; a closer must pop its match; valid iff the stack ends empty.",
}

MAX_DEPTH = {
 "id": "max-nesting-depth-parentheses", "lc": 1614, "title": "Maximum Nesting Depth of the Parentheses", "diff": "Easy",
 "tags": ["Counter", "Stack"], "tech": "Depth = open brackets right now",
 "problem": ["Given a valid expression with digits, operators and parentheses, return the deepest nesting level.",
             "Only one kind of bracket, so the stack only ever holds \"(\": its size is all you need, and a counter stores that."],
 "bullets": ["1 ≤ n ≤ 100; the string is valid."],
 "example": "\"(1+(2*3)+((8)/4))+1\" → 3\n\"(1)+((2))+(((3)))\"   → 3\n\"()(())((()()))\"      → 3",
 "example_note": "The 8 sits inside three brackets.",
 "approaches": [
  {"title": "Stack, record its height", "time": "O(n)", "space": "O(n)",
   "intuition": "push on \"(\", pop on \")\"; the tallest the stack ever gets is the depth.",
   "steps": ["Push / pop.", "best = max(best, stack.count)."],
   "note": "Stores characters it never looks at.",
   "code": """func maxDepth(_ s: String) -> Int {
    var stack: [Character] = [], best = 0
    for ch in s {
        if ch == "(" {
            stack.append(ch)
            best = max(best, stack.count)
        } else if ch == ")" {
            stack.removeLast()
        }
    }
    return best
}"""},
  {"title": "Depth counter", "time": "O(n)", "space": "O(1)",
   "intuition": "replace the stack with its size: +1 on \"(\", −1 on \")\".",
   "steps": ["\"(\" → depth += 1; best = max(best, depth).", "\")\" → depth −= 1."],
   "note": "Works whenever only one bracket type matters.",
   "code": """func maxDepth(_ s: String) -> Int {
    var depth = 0, best = 0
    for ch in s {
        if ch == "(" { depth += 1; best = max(best, depth) }
        else if ch == ")" { depth -= 1 }
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>\"(1+(2*3)+((8)/4))\"</code> · approach 2",
  "headers": ["At", "depth", "best"],
  "rows": [["first (","1","1"],["( before 2","2","2"],[") after 3","1","2"],["( (","2, 3","3"],["the rest","down to 0","3 ✓"]],
  "hit": 4},
 "side": [["Stack", "O(n)", "O(n)", "Same idea"],
          ["Counter", "O(n)", "O(1)", "Default answer"]],
 "trigger": "One bracket type → a <b>counter</b> is a stack you only need the size of.",
 "edges": "No parentheses (0) · only digits · deepest at the end.",
 "related": "#20 Valid Parentheses · #1111 Maximum Nesting Depth of Two Valid Parentheses Strings",
 "recall": "depth += 1 on \"(\" (update best), −= 1 on \")\".",
}

MIN_ADD = {
 "id": "min-add-parentheses-valid", "lc": 921, "title": "Minimum Add to Make Parentheses Valid", "diff": "Medium",
 "tags": ["Counter", "Greedy"], "tech": "Unmatched \")\" + leftover \"(\"",
 "problem": ["A string of \"(\" and \")\". Return the fewest brackets to insert (anywhere) to make it valid.",
             "Each \")\" with no open bracket before it needs an inserted \"(\"; each \"(\" never closed needs an inserted \")\"."],
 "bullets": ["1 ≤ n ≤ 1000."],
 "example": "\"())\"  → 1\n\"(((\"  → 3\n\")(\"   → 2",
 "example_note": "\")(\" needs a \"(\" before and a \")\" after.",
 "approaches": [
  {"title": "Stack of unmatched brackets", "time": "O(n)", "space": "O(n)",
   "intuition": "push everything; a \")\" on top of a \"(\" cancels it. Whatever is left can't be matched.",
   "steps": ["\")\" with \"(\" on top → pop.", "Else push.", "Answer = stack.count."],
   "note": "The leftovers look like \")))(((\": each needs one partner.",
   "code": """func minAddToMakeValid(_ s: String) -> Int {
    var stack: [Character] = []
    for ch in s {
        if ch == ")" && stack.last == "(" {
            stack.removeLast()
        } else {
            stack.append(ch)
        }
    }
    return stack.count
}"""},
  {"title": "Two counters", "time": "O(n)", "space": "O(1)",
   "intuition": "open = \"(\" waiting for a match. A \")\" uses one if available, otherwise it needs an insertion. At the end, every waiting \"(\" needs one too.",
   "steps": ["\"(\" → open += 1.", "\")\": open &gt; 0 → open −= 1; else adds += 1.", "Return adds + open."],
   "note": "Greedy is safe: matching a \")\" with any earlier \"(\" never hurts.",
   "code": """func minAddToMakeValid(_ s: String) -> Int {
    var open = 0, adds = 0  // open: unmatched "(" so far
    for ch in s {
        if ch == "(" { open += 1 }
        else if open > 0 { open -= 1 }
        else { adds += 1 }  // ")" with nothing to match
    }
    return adds + open
}"""},
 ],
 "dry": {"intro": "<code>\"())(\"</code> · approach 2",
  "headers": ["Char", "open", "adds"],
  "rows": [["(","1","0"],[")","0","0"],[")","0","1"],["(","1","1 → 1 + 1 = 2 ✓"]],
  "hit": 3},
 "side": [["Stack", "O(n)", "O(n)", "Shows the leftovers"],
          ["Counters", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Fix a bracket string with the fewest changes → count <b>unmatched closers</b> as you go and <b>unmatched openers</b> at the end.",
 "edges": "Already valid (0) · all \"(\" · all \")\".",
 "related": "#1249 Minimum Remove to Make Valid Parentheses · #1541 Minimum Insertions to Balance a Parentheses String",
 "recall": "\")\" with open = 0 → adds += 1; answer adds + open.",
}

MIN_REMOVE = {
 "id": "min-remove-valid-parentheses", "lc": 1249, "title": "Minimum Remove to Make Valid Parentheses", "diff": "Medium",
 "tags": ["Stack", "Indices", "Two passes"], "tech": "Stack of \"(\" indices",
 "problem": ["A string of lowercase letters and brackets. Remove the fewest brackets so it's valid, and return any such result.",
             "Two kinds of bad bracket: a \")\" that closes nothing, and a \"(\" that is never closed. Find both and drop them."],
 "bullets": ["1 ≤ n ≤ 10⁵.", "Any valid answer with the fewest removals is accepted."],
 "example": "\"lee(t(c)o)de)\" → \"lee(t(c)o)de\"\n\"a)b(c)d\"       → \"ab(c)d\"\n\"))((\"          → \"\"",
 "example_note": "Letters are never removed.",
 "approaches": [
  {"title": "Stack of open indices, mark the bad ones", "time": "O(n)", "space": "O(n)",
   "intuition": "push the index of each \"(\". A \")\" pops one; with nothing to pop it's bad. Indices left on the stack at the end are unclosed \"(\".",
   "steps": ["\"(\" → push i.", "\")\" → pop, or mark i bad.", "Mark the leftover indices.", "Keep the rest."],
   "note": "One pass plus a rebuild.",
   "code": """func minRemoveToMakeValid(_ s: String) -> String {
    let chars = Array(s)
    var keep = [Bool](repeating: true, count: chars.count)
    var open: [Int] = []  // indices of unmatched "("
    for i in chars.indices {
        if chars[i] == "(" { open.append(i) }
        else if chars[i] == ")" && open.popLast() == nil {
            keep[i] = false  // closes nothing
        }
    }
    for i in open { keep[i] = false }  // never closed
    return String(chars.indices.filter { keep[$0] }
                               .map { chars[$0] })
}"""},
  {"title": "Two passes with a counter", "time": "O(n)", "space": "O(n) output",
   "intuition": "left to right, drop any \")\" with no open \"(\" before it. Then exactly <code>open</code> extra \"(\" remain; drop the last ones, scanning from the right.",
   "steps": ["Pass 1: skip \")\" when open == 0.", "Pass 2 (reverse): skip \"(\" while open &gt; 0.", "Reverse back."],
   "note": "No index bookkeeping: just counts.",
   "code": """func minRemoveToMakeValid(_ s: String) -> String {
    var firstPass: [Character] = [], open = 0
    for ch in s {  // drop ")" that closes nothing
        if ch == "(" { open += 1 }
        else if ch == ")" {
            if open == 0 { continue }
            open -= 1
        }
        firstPass.append(ch)
    }
    var result: [Character] = []
    for ch in firstPass.reversed() {  // drop the last open "("
        if ch == "(" && open > 0 { open -= 1; continue }
        result.append(ch)
    }
    return String(result.reversed())
}"""},
 ],
 "dry": {"intro": "<code>\"a)b(c)d(\"</code> · approach 1",
  "headers": ["i", "Char", "open stack", "Bad"],
  "rows": [["1",")","empty","1"],["3","(","3",""],["5",")","empty (popped 3)",""],["7","(","7",""],["End","","7 left","1, 7 → \"ab(c)d\" ✓"]],
  "hit": 4},
 "side": [["Index stack", "O(n)", "O(n)", "Default answer"],
          ["Two passes", "O(n)", "O(n) output", "No indices"]],
 "trigger": "Remove the fewest brackets → <b>unmatched \")\"</b> found on the way, <b>unmatched \"(\"</b> left on the stack.",
 "edges": "No brackets · everything removed · nested valid parts.",
 "related": "#921 Minimum Add to Make Parentheses Valid · #301 Remove Invalid Parentheses · #20 Valid Parentheses",
 "recall": "Stack of \"(\" indices; unmatched \")\" and leftover indices are removed.",
}

VALID_STAR = {
 "id": "valid-parenthesis-string", "lc": 678, "title": "Valid Parenthesis String", "diff": "Medium",
 "tags": ["Greedy", "Range", "Two stacks"], "tech": "Track the range of possible open counts",
 "problem": ["A string of \"(\", \")\" and \"*\", where each \"*\" can be \"(\", \")\" or nothing. Return whether some choice makes it valid.",
             "Instead of trying every choice, track how many brackets could be open: a low and a high estimate."],
 "bullets": ["1 ≤ n ≤ 100."],
 "example": "\"()\"     → true\n\"(*)\"    → true\n\"(*))\"   → true\n\")*(\"    → false",
 "example_note": "In \"(*))\", the star becomes \"(\".",
 "approaches": [
  {"title": "Memoised choices", "time": "O(n²)", "space": "O(n²)",
   "intuition": "ok(i, open): can the rest be completed with open brackets currently open? A star tries all three options.",
   "steps": ["open &lt; 0 → false; end → open == 0.", "\"*\" → any of open + 1, open − 1, open.", "Memoise on (i, open)."],
   "note": "Correct, but the greedy range does the same work in O(n).",
   "code": """func checkValidString(_ s: String) -> Bool {
    let c = Array(s), n = c.count
    var memo = [[Bool?]](repeating: [Bool?](repeating: nil,
                         count: n + 1), count: n + 1)
    func ok(_ i: Int, _ open: Int) -> Bool {
        if open < 0 { return false }
        if i == n { return open == 0 }
        if let m = memo[i][open] { return m }
        let r: Bool
        switch c[i] {
        case "(": r = ok(i + 1, open + 1)
        case ")": r = ok(i + 1, open - 1)
        default:
            r = ok(i + 1, open + 1) || ok(i + 1, open - 1)
                || ok(i + 1, open)
        }
        memo[i][open] = r
        return r
    }
    return ok(0, 0)
}"""},
  {"title": "Two stacks of indices", "time": "O(n)", "space": "O(n)",
   "intuition": "match each \")\" with an open \"(\" if possible, else with a star. Afterwards each leftover \"(\" needs a star after it to act as \")\".",
   "steps": ["Push indices of \"(\" and \"*\" separately.", "\")\": pop \"(\", else pop \"*\", else false.", "Pair leftover \"(\" with later stars, from the top."],
   "note": "Positions matter: a star before a \"(\" can't close it.",
   "code": """func checkValidString(_ s: String) -> Bool {
    var open: [Int] = [], star: [Int] = []
    for (i, ch) in s.enumerated() {
        if ch == "(" { open.append(i) }
        else if ch == "*" { star.append(i) }
        else if !open.isEmpty { open.removeLast() }
        else if !star.isEmpty { star.removeLast() }
        else { return false }
    }
    while let o = open.popLast() {  // needs a later "*"
        guard let st = star.popLast(), st > o else { return false }
    }
    return true
}"""},
  {"title": "Range of open counts", "time": "O(n)", "space": "O(1)",
   "intuition": "lo = fewest brackets that could be open, hi = most. \"(\" raises both; \")\" lowers both; \"*\" lowers lo and raises hi. hi &lt; 0 means too many \")\" whatever you choose. lo can't go below 0.",
   "steps": ["Update lo, hi per character.", "hi &lt; 0 → false.", "lo = max(lo, 0).", "Valid iff lo == 0 at the end."],
   "note": "Every count between lo and hi is reachable, so tracking the two ends is enough.",
   "code": """func checkValidString(_ s: String) -> Bool {
    var lo = 0, hi = 0  // range of possible open counts
    for ch in s {
        switch ch {
        case "(": lo += 1; hi += 1
        case ")": lo -= 1; hi -= 1
        default: lo -= 1; hi += 1  // "*"
        }
        if hi < 0 { return false }  // too many ")"
        lo = max(lo, 0)
    }
    return lo == 0
}"""},
 ],
 "dry": {"intro": "<code>\"(*))\"</code> · approach 3",
  "headers": ["Char", "lo", "hi"],
  "rows": [["(","1","1"],["*","0","2"],[")","0 (from −1)","1"],[")","0","0 → lo == 0, true ✓"]],
  "hit": 3},
 "side": [["Memo", "O(n²)", "O(n²)", "Explores choices"],
          ["Two stacks", "O(n)", "O(n)", "Positional matching"],
          ["lo / hi range", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Wildcards in a bracket string → track the <b>[lo, hi] range</b> of open counts.",
 "edges": "Only stars · star before \"(\" · leading \")\".",
 "related": "#20 Valid Parentheses · #921 Minimum Add to Make Parentheses Valid · #2116 Check if a Parentheses String Can Be Valid",
 "recall": "lo, hi; star: lo −= 1, hi += 1; hi &lt; 0 → false; lo = max(lo, 0); answer lo == 0.",
}

LONGEST_VALID = {
 "id": "longest-valid-parentheses", "lc": 32, "title": "Longest Valid Parentheses", "diff": "Hard",
 "tags": ["Stack", "Base index", "Two scans"], "tech": "Stack bottom = index before the run",
 "problem": ["Return the length of the longest well-formed substring of \"(\" and \")\".",
             "Valid runs are separated by brackets that can never match. Keeping the index of the last such barrier on the stack lets you measure each run as it closes."],
 "bullets": ["0 ≤ n ≤ 3 · 10⁴."],
 "example": "\"(()\"     → 2\n\")()())\"  → 4\n\"()(())\"  → 6\n\"\"        → 0",
 "example_note": "\"()(())\" is one run: adjacent valid parts join.",
 "approaches": [
  {"title": "Every start, scan with a balance", "time": "O(n²)", "space": "O(1)",
   "intuition": "from each start, keep a balance; when it returns to 0 the substring is valid; when it goes negative, stop.",
   "steps": ["bal += 1 or −1.", "bal &lt; 0 → break.", "bal == 0 → record j − i + 1."],
   "note": "9 · 10⁸ steps at the limit.",
   "code": """func longestValidParentheses(_ s: String) -> Int {
    let c = Array(s)
    var best = 0
    for i in c.indices {
        var bal = 0
        for j in i..<c.count {
            bal += c[j] == "(" ? 1 : -1
            if bal < 0 { break }
            if bal == 0 { best = max(best, j - i + 1) }
        }
    }
    return best
}"""},
  {"title": "Stack with a base index", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds indices of unmatched \"(\" on top of one base: the index just before the current run (−1 at the start). On \")\", pop; if something remains, the run length is i − top; if not, this \")\" becomes the new base.",
   "steps": ["stack = [−1].", "\"(\" → push i.", "\")\" → pop; empty → push i; else best = max(best, i − top)."],
   "note": "The base trick handles runs that join, like \"()(())\".",
   "code": """func longestValidParentheses(_ s: String) -> Int {
    var stack = [-1], best = 0  // bottom: index before the run
    for (i, ch) in s.enumerated() {
        if ch == "(" {
            stack.append(i)
        } else {
            stack.removeLast()
            if let base = stack.last {
                best = max(best, i - base)
            } else {
                stack.append(i)  // unmatched ")" is the new base
            }
        }
    }
    return best
}"""},
  {"title": "Two counter scans", "time": "O(n)", "space": "O(1)",
   "intuition": "left to right, count opens and closes; equal → a valid run of 2 · close; more closes → reset. That misses runs with extra \"(\" (like \"(()\"), so also scan right to left with the roles swapped.",
   "steps": ["Forward: reset when close &gt; open.", "Backward: reset when open &gt; close.", "Record 2 · count whenever they're equal."],
   "note": "Each direction catches what the other misses.",
   "code": """func longestValidParentheses(_ s: String) -> Int {
    let c = Array(s)
    var best = 0
    func scan(_ order: [Int], _ opener: Character) {
        var o = 0, cl = 0
        for i in order {
            if c[i] == opener { o += 1 } else { cl += 1 }
            if o == cl { best = max(best, 2 * cl) }
            else if cl > o { o = 0; cl = 0 }
        }
    }
    scan(Array(c.indices), "(")
    scan(Array(c.indices.reversed()), ")")
    return best
}""",
   "why": "<b>DP alternative:</b> dp[i] = length of the valid run ending at i, built from dp[i − 1] and dp[i − dp[i − 1] − 2]. Also O(n), O(n)."},
 ],
 "dry": {"intro": "<code>\")()())\"</code> · approach 2",
  "headers": ["i", "Char", "Stack after", "best"],
  "rows": [["0",")","[0] (new base)","0"],["1","(","[0, 1]","0"],["2",")","[0]","2 − 0 = 2"],["3","(","[0, 3]","2"],["4",")","[0]","4 − 0 = 4"],["5",")","[5] (new base)","4 ✓"]],
  "hit": 4},
 "side": [["All starts", "O(n²)", "O(1)", "Brute force"],
          ["Base-index stack", "O(n)", "O(n)", "Default answer"],
          ["Two scans", "O(n)", "O(1)", "Space follow-up"]],
 "trigger": "Longest valid bracket run → stack of indices with a <b>base</b> marking the last barrier.",
 "edges": "Empty · no valid pair · whole string valid · runs joining.",
 "related": "#20 Valid Parentheses · #921 Minimum Add to Make Parentheses Valid · #1249 Minimum Remove to Make Valid Parentheses",
 "recall": "stack = [−1]; \"(\" push i; \")\" pop, then empty → push i, else best = max(best, i − top).",
}

ADJ_DUPES = {
 "id": "remove-adjacent-duplicates", "lc": 1047, "title": "Remove All Adjacent Duplicates In String", "diff": "Easy",
 "tags": ["Stack", "Cancellation"], "tech": "Top equals char → pop",
 "problem": ["Repeatedly remove two adjacent equal letters until none remain. Return the final string.",
             "Like the game where matching blocks vanish and the blocks around them slide together and may match next."],
 "bullets": ["1 ≤ n ≤ 10⁵; lowercase letters.", "The final result is unique."],
 "example": "\"abbaca\" → \"ca\"\n\"azxxzy\" → \"ay\"",
 "example_note": "Removing \"bb\" makes \"aa\" adjacent, which goes too.",
 "approaches": [
  {"title": "Scan and delete until stable", "time": "O(n²)", "space": "O(n)",
   "intuition": "find an adjacent pair, delete it, keep scanning; repeat passes until a pass deletes nothing.",
   "steps": ["Pass over the array; delete pairs.", "Repeat while something changed."],
   "note": "Every deletion shifts the rest of the array.",
   "code": """func removeDuplicates(_ s: String) -> String {
    var c = Array(s), changed = true
    while changed {
        changed = false
        var i = 0
        while i + 1 < c.count {
            if c[i] == c[i + 1] {
                c.removeSubrange(i...(i + 1)); changed = true
            } else {
                i += 1
            }
        }
    }
    return String(c)
}"""},
  {"title": "Stack: the top cancels a matching letter", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds the letters that survived so far. A new letter equal to the top cancels it; otherwise it's pushed.",
   "steps": ["top == ch → pop.", "Else push.", "Join the stack."],
   "note": "Chain reactions happen automatically: after a pop, the next letter meets the new top.",
   "code": """func removeDuplicates(_ s: String) -> String {
    var stack: [Character] = []
    for ch in s {
        if stack.last == ch { stack.removeLast() }
        else { stack.append(ch) }
    }
    return String(stack)
}"""},
 ],
 "dry": {"intro": "<code>\"abbaca\"</code> · approach 2",
  "headers": ["Char", "Action", "Stack"],
  "rows": [["a","push","a"],["b","push","a b"],["b","pop","a"],["a","pop","(empty)"],["c","push","c"],["a","push","c a → \"ca\" ✓"]],
  "hit": 5},
 "side": [["Delete until stable", "O(n²)", "O(n)", "Literal reading"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Things that <b>cancel with their neighbour</b>, possibly in chains → stack, compare with the top.",
 "edges": "Everything cancels (\"\") · no pairs · long chains.",
 "related": "#1209 Remove All Adjacent Duplicates in String II · #2390 Removing Stars From a String · #735 Asteroid Collision",
 "recall": "If top == ch pop, else push. O(n).",
}

BASEBALL = {
 "id": "baseball-game", "lc": 682, "title": "Baseball Game", "diff": "Easy",
 "tags": ["Stack", "Simulation"], "tech": "Scores live on a stack",
 "problem": ["Process operations: an integer records that score; \"+\" records the sum of the last two scores; \"D\" doubles the last; \"C\" removes the last. Return the total of all remaining scores.",
             "Every operation only touches the most recent scores, so a stack fits."],
 "bullets": ["1 ≤ operations ≤ 1000.", "Every operation is valid when it happens."],
 "example": "[\"5\",\"2\",\"C\",\"D\",\"+\"]\n  scores 5 → 5 2 → 5 → 5 10\n       → 5 10 15\n→ 30",
 "example_note": "\"C\" removes 2, so \"D\" doubles 5.",
 "approaches": [
  {"title": "Stack, sum at the end", "time": "O(n)", "space": "O(n)",
   "intuition": "apply each operation to the stack; add it up at the end.",
   "steps": ["Number → push; \"+\" → push top two's sum; \"D\" → push 2 · top; \"C\" → pop.", "Return the sum."],
   "note": "Straight simulation.",
   "code": """func calPoints(_ operations: [String]) -> Int {
    var stack: [Int] = []
    for op in operations {
        switch op {
        case "+": stack.append(stack[stack.count - 1]
                               + stack[stack.count - 2])
        case "D": stack.append(2 * stack.last!)
        case "C": stack.removeLast()
        default: stack.append(Int(op)!)
        }
    }
    return stack.reduce(0, +)
}"""},
  {"title": "Stack + running total", "time": "O(n)", "space": "O(n)",
   "intuition": "keep the total up to date: add each new score, subtract a removed one.",
   "steps": ["\"C\" → total −= popped.", "Otherwise push, then total += top."],
   "note": "The total is available after every operation, not just at the end.",
   "code": """func calPoints(_ operations: [String]) -> Int {
    var stack: [Int] = [], total = 0
    for op in operations {
        switch op {
        case "C": total -= stack.removeLast(); continue
        case "+": stack.append(stack[stack.count - 1]
                               + stack[stack.count - 2])
        case "D": stack.append(2 * stack.last!)
        default: stack.append(Int(op)!)
        }
        total += stack.last!
    }
    return total
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Op", "Stack", "total"],
  "rows": [["5","5","5"],["2","5 2","7"],["C","5","5"],["D","5 10","15"],["+","5 10 15","30 ✓"]],
  "hit": 4},
 "side": [["Sum at end", "O(n)", "O(n)", "Simplest"],
          ["Running total", "O(n)", "O(n)", "Total at any time"]],
 "trigger": "Operations on the most recent items, with undo → <b>stack</b>.",
 "edges": "Negative scores · \"C\" down to empty · \"+\" right after \"C\".",
 "related": "#155 Min Stack · #150 Evaluate Reverse Polish Notation",
 "recall": "Push scores; \"+\" sum of top two; \"D\" double top; \"C\" pop; sum.",
}

STARS = {
 "id": "removing-stars", "lc": 2390, "title": "Removing Stars From a String", "diff": "Medium",
 "tags": ["Stack", "Backspace"], "tech": "\"*\" = backspace",
 "problem": ["Each \"*\" removes itself and the closest non-star character to its left. Return the string after all stars are processed.",
             "It's a backspace key: typing letters pushes, a star deletes the last typed letter."],
 "bullets": ["1 ≤ n ≤ 10⁵.", "Every star has a letter to delete."],
 "example": "\"leet**cod*e\" → \"lecoe\"\n\"erase*****\"  → \"\"",
 "example_note": "The first two stars delete \"t\" then \"e\".",
 "approaches": [
  {"title": "Find a star, delete it and its left neighbour", "time": "O(n²)", "space": "O(n)",
   "intuition": "repeat: locate the first star and remove it with the character before it.",
   "steps": ["i = first star.", "Remove c[i − 1…i]."],
   "note": "Each removal shifts the array.",
   "code": """func removeStars(_ s: String) -> String {
    var c = Array(s)
    while let i = c.firstIndex(of: "*") {
        c.removeSubrange((i - 1)...i)
    }
    return String(c)
}"""},
  {"title": "Stack of typed letters", "time": "O(n)", "space": "O(n)",
   "intuition": "letters are pushed; a star pops the most recent one.",
   "steps": ["Letter → push.", "\"*\" → pop.", "Join."],
   "note": "Exactly how a text field handles backspace.",
   "code": """func removeStars(_ s: String) -> String {
    var stack: [Character] = []
    for ch in s {
        if ch == "*" { stack.removeLast() }
        else { stack.append(ch) }
    }
    return String(stack)
}"""},
 ],
 "dry": {"intro": "<code>\"leet**cod*e\"</code> · approach 2",
  "headers": ["Chars", "Stack"],
  "rows": [["l e e t","l e e t"],["* *","l e"],["c o d","l e c o d"],["*","l e c o"],["e","l e c o e ✓"]],
  "hit": 4},
 "side": [["Delete per star", "O(n²)", "O(n)", "Literal reading"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"Delete the closest thing to the left\" → <b>backspace stack</b>.",
 "edges": "Everything deleted · no stars · stars in a row.",
 "related": "#844 Backspace String Compare · #1047 Remove All Adjacent Duplicates In String",
 "recall": "Letter → push; star → pop; join.",
}

ASTEROIDS = {
 "id": "asteroid-collision", "lc": 735, "title": "Asteroid Collision", "diff": "Medium",
 "tags": ["Stack", "Simulation"], "tech": "A left-mover fights right-movers on top",
 "problem": ["Asteroids move along a line: positive = right, negative = left, size = |value|. When two meet, the smaller explodes; equal sizes both explode. Return the state after all collisions.",
             "Only a left-mover arriving after right-movers can collide. It fights the right-movers on top of the stack one by one."],
 "bullets": ["2 ≤ n ≤ 10⁴; values non-zero, |value| ≤ 1000."],
 "example": "[5, 10, -5]   → [5, 10]\n[8, -8]       → []\n[10, 2, -5]   → [10]\n[-2, -1, 1, 2] → [-2, -1, 1, 2]",
 "example_note": "Two left-movers followed by right-movers never meet.",
 "approaches": [
  {"title": "Resolve adjacent collisions one by one", "time": "O(n²)", "space": "O(n)",
   "intuition": "find a right-mover directly followed by a left-mover, resolve it, then step back one place, since the survivor may hit its left neighbour.",
   "steps": ["a[i] &gt; 0 and a[i + 1] &lt; 0 → remove the loser(s).", "i = max(i − 1, 0).", "Else i += 1."],
   "note": "Removing from an array shifts elements each time.",
   "code": """func asteroidCollision(_ asteroids: [Int]) -> [Int] {
    var a = asteroids, i = 0
    while i + 1 < a.count {
        if a[i] > 0 && a[i + 1] < 0 {
            let l = a[i], r = -a[i + 1]
            if l == r { a.removeSubrange(i...(i + 1)) }
            else if l > r { a.remove(at: i + 1) }
            else { a.remove(at: i) }
            i = max(i - 1, 0)  // survivor may hit its left side
        } else {
            i += 1
        }
    }
    return a
}"""},
  {"title": "Stack of survivors", "time": "O(n)", "space": "O(n)",
   "intuition": "the stack holds asteroids that are safe so far. A left-mover keeps destroying smaller right-movers on top until it dies, ties, or meets nothing that moves right.",
   "steps": ["a &lt; 0 and top &gt; 0: top smaller → pop and continue; equal → pop, a dies; bigger → a dies.", "If a survives, push it."],
   "note": "Each asteroid is pushed and popped at most once.",
   "code": """func asteroidCollision(_ asteroids: [Int]) -> [Int] {
    var stack: [Int] = []
    for a in asteroids {
        var alive = true
        while alive, a < 0, let top = stack.last, top > 0 {
            if top < -a {
                stack.removeLast()  // top explodes; keep going
            } else {
                if top == -a { stack.removeLast() }
                alive = false
            }
        }
        if alive { stack.append(a) }
    }
    return stack
}"""},
 ],
 "dry": {"intro": "<code>[10, 2, -5]</code> · approach 2",
  "headers": ["a", "Fight", "Stack"],
  "rows": [["10","","10"],["2","","10 2"],["−5","2 &lt; 5 → 2 explodes","10"],["−5","10 &gt; 5 → −5 explodes","10 ✓"]],
  "hit": 3},
 "side": [["Adjacent pairs", "O(n²)", "O(n)", "Literal simulation"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Incoming items that <b>fight the most recent ones</b> until they lose → stack with a while loop.",
 "edges": "All same direction · equal sizes · one big left-mover clearing everything.",
 "related": "#2211 Count Collisions on a Road · #1047 Remove All Adjacent Duplicates In String",
 "recall": "While a &lt; 0 and top &gt; 0: smaller top pops; equal pops and a dies; bigger kills a. Push survivors.",
}

SIMPLIFY_PATH = {
 "id": "simplify-path", "lc": 71, "title": "Simplify Path", "diff": "Medium",
 "tags": ["Stack", "Strings", "Parsing"], "tech": "\"..\" pops, \".\" and \"\" skip",
 "problem": ["Turn an absolute Unix path into its canonical form: single slashes, no trailing slash, \".\" means the current folder, \"..\" means the parent (at root it stays at root). Any other name, including \"...\", is a folder.",
             "Walking into folders pushes, \"..\" pops: the stack is the path from the root."],
 "bullets": ["1 ≤ n ≤ 3000; starts with \"/\"."],
 "example": "\"/home/\"               → \"/home\"\n\"/home//foo/\"          → \"/home/foo\"\n\"/a/./b/../../c/\"     → \"/c\"\n\"/../\"                 → \"/\"\n\"/.../a/../b/c/../d/./\" → \"/.../b/d\"",
 "example_note": "\"...\" is an ordinary folder name.",
 "approaches": [
  {"title": "Scan names by hand, stack them", "time": "O(n)", "space": "O(n)",
   "intuition": "skip slashes, read a name up to the next slash, then apply it to the stack.",
   "steps": ["Skip \"/\"s; read a name.", "\"..\" → pop if possible; \"\" or \".\" → skip; else push.", "Join with \"/\"."],
   "note": "Shows the parsing explicitly.",
   "code": """func simplifyPath(_ path: String) -> String {
    let c = Array(path)
    var stack: [String] = [], i = 0
    while i < c.count {
        while i < c.count && c[i] == "/" { i += 1 }
        var name = ""
        while i < c.count && c[i] != "/" {
            name.append(c[i]); i += 1
        }
        if name == ".." { _ = stack.popLast() }
        else if !name.isEmpty && name != "." {
            stack.append(name)
        }
    }
    return "/" + stack.joined(separator: "/")
}"""},
  {"title": "split + stack", "time": "O(n)", "space": "O(n)",
   "intuition": "<code>split(separator: \"/\")</code> drops empty pieces, so only names, \".\" and \"..\" remain.",
   "steps": ["For each part: \"..\" → pop; \".\" → skip; else push.", "\"/\" + joined."],
   "note": "<code>popLast()</code> is a safe no-op at the root.",
   "code": """func simplifyPath(_ path: String) -> String {
    var stack: [Substring] = []
    for part in path.split(separator: "/") {
        if part == ".." { _ = stack.popLast() }
        else if part != "." { stack.append(part) }
    }
    return "/" + stack.joined(separator: "/")
}"""},
 ],
 "dry": {"intro": "<code>\"/a/./b/../../c/\"</code> · approach 2",
  "headers": ["Part", "Action", "Stack"],
  "rows": [["a","push","a"],[".","skip","a"],["b","push","a b"],["..","pop","a"],["..","pop","(root)"],["c","push","c → \"/c\" ✓"]],
  "hit": 5},
 "side": [["Manual scan", "O(n)", "O(n)", "No split"],
          ["split + stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Navigate into and out of nested levels → <b>stack of names</b>; \"up\" pops.",
 "edges": "\"/\" · \"/../\" at root · \"...\" as a name · repeated slashes.",
 "related": "#388 Longest Absolute File Path · #1598 Crawler Log Folder",
 "recall": "split on \"/\"; \"..\" pop, \".\" skip, else push; \"/\" + join.",
}

VALIDATE_SEQ = {
 "id": "validate-stack-sequences", "lc": 946, "title": "Validate Stack Sequences", "diff": "Medium",
 "tags": ["Stack", "Simulation", "Greedy"], "tech": "Pop whenever the top is next",
 "problem": ["pushed and popped are permutations of the same distinct values. Return whether they could be the push and pop order of one stack, starting empty.",
             "Just run it: push in order, and pop greedily whenever the top is the next value that must be popped."],
 "bullets": ["1 ≤ n ≤ 1000; values distinct."],
 "example": "pushed [1,2,3,4,5]\npopped [4,5,3,2,1] → true\npopped [4,3,5,1,2] → false",
 "example_note": "In the second, 1 can't be popped while 2 is above it.",
 "approaches": [
  {"title": "Simulate with a stack", "time": "O(n)", "space": "O(n)",
   "intuition": "after each push, pop as long as the top equals popped[j]. Popping early is always safe: waiting can only bury the value.",
   "steps": ["Push x.", "While top == popped[j]: pop, j += 1.", "Valid iff the stack is empty."],
   "note": "Each value is pushed and popped once.",
   "code": """func validateStackSequences(_ pushed: [Int],
                            _ popped: [Int]) -> Bool {
    var stack: [Int] = [], j = 0
    for x in pushed {
        stack.append(x)
        while let top = stack.last, top == popped[j] {
            stack.removeLast(); j += 1
        }
    }
    return stack.isEmpty
}"""},
  {"title": "Reuse an array as the stack", "time": "O(n)", "space": "O(1) extra*",
   "intuition": "the stack is never bigger than the number of pushes so far, so the front of the pushed array can hold it, with size as the top pointer.",
   "steps": ["a[size] = x; size += 1.", "While a[size − 1] == popped[j]: size −= 1, j += 1."],
   "note": "*In Swift the parameter is immutable, so <code>var a = pushed</code> copies it; the trick only saves memory in languages that let you overwrite the input.",
   "code": """func validateStackSequences(_ pushed: [Int],
                            _ popped: [Int]) -> Bool {
    var a = pushed, size = 0, j = 0  // a[0..<size] = stack
    for x in pushed {
        a[size] = x; size += 1
        while size > 0 && a[size - 1] == popped[j] {
            size -= 1; j += 1
        }
    }
    return size == 0
}"""},
 ],
 "dry": {"intro": "pushed <code>[1,2,3,4,5]</code>, popped <code>[4,3,5,1,2]</code> · approach 1",
  "headers": ["Push", "Pops", "Stack"],
  "rows": [["1, 2, 3, 4","4, 3","1 2"],["5","5","1 2"],["end","top 2 ≠ 1","not empty → false ✓"]],
  "hit": 2},
 "side": [["Stack", "O(n)", "O(n)", "Default answer"],
          ["In-place array", "O(n)", "O(1)*", "Mutable input"]],
 "trigger": "\"Could this order come from a stack?\" → <b>simulate</b>, popping greedily.",
 "edges": "Pop order = reverse of push · pop right after each push · n = 1.",
 "related": "#1441 Build an Array With Stack Operations · #20 Valid Parentheses",
 "recall": "Push each x; while top == popped[j] pop and j += 1; valid iff empty.",
}

EXCLUSIVE_TIME = {
 "id": "exclusive-time-functions", "lc": 636, "title": "Exclusive Time of Functions", "diff": "Medium",
 "tags": ["Stack", "Call stack", "Timestamps"], "tech": "Bill the running function since prev",
 "problem": ["A single-threaded CPU runs n functions. Logs \"id:start:t\" (start at the beginning of time t) and \"id:end:t\" (end at the end of t). Return each function's exclusive time: time spent running itself, not its callees.",
             "The stack is the real call stack: the function on top is the one running."],
 "bullets": ["1 ≤ n ≤ 100; 2 ≤ logs ≤ 500.", "Logs are valid and sorted by time; recursion is allowed."],
 "example": "n = 2\n[\"0:start:0\", \"1:start:2\",\n \"1:end:5\",   \"0:end:6\"]\n→ [3, 4]",
 "example_note": "0 runs at times 0, 1 and 6; 1 runs at 2…5.",
 "approaches": [
  {"title": "Paint every time unit", "time": "O(total time)", "space": "O(n)",
   "intuition": "between log events, give each time unit to whichever function is on top of the stack.",
   "steps": ["until = t for start, t + 1 for end.", "Bill units [t, until) to the top (or skip if idle).", "Push or pop."],
   "note": "Fine for small timestamps; they can reach 10⁹.",
   "code": """func exclusiveTime(_ n: Int, _ logs: [String]) -> [Int] {
    var result = [Int](repeating: 0, count: n)
    var stack: [Int] = [], t = 0  // t: next unit to bill
    for log in logs {
        let p = log.split(separator: ":")
        let id = Int(p[0])!, time = Int(p[2])!
        let until = p[1] == "start" ? time : time + 1
        if let top = stack.last {
            while t < until { result[top] += 1; t += 1 }
        } else {
            t = until  // CPU idle
        }
        if p[1] == "start" { stack.append(id) }
        else { stack.removeLast() }
    }
    return result
}"""},
  {"title": "Stack + previous timestamp", "time": "O(logs)", "space": "O(logs)",
   "intuition": "prev = the first time unit not yet billed. A start bills time − prev to the function that was running; an end bills time − prev + 1 to the function ending, and prev moves to time + 1.",
   "steps": ["start: top += time − prev; push; prev = time.", "end: pop += time − prev + 1; prev = time + 1."],
   "note": "The + 1 is because an end covers its whole time unit.",
   "code": """func exclusiveTime(_ n: Int, _ logs: [String]) -> [Int] {
    var result = [Int](repeating: 0, count: n)
    var stack: [Int] = [], prev = 0  // first unbilled unit
    for log in logs {
        let parts = log.split(separator: ":")
        let id = Int(parts[0])!, time = Int(parts[2])!
        if parts[1] == "start" {
            if let top = stack.last { result[top] += time - prev }
            stack.append(id)
            prev = time
        } else {
            result[stack.removeLast()] += time - prev + 1
            prev = time + 1
        }
    }
    return result
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Log", "Billed", "Stack", "prev"],
  "rows": [["0:start:0","","0","0"],["1:start:2","0 += 2 − 0","0 1","2"],["1:end:5","1 += 5 − 2 + 1 = 4","0","6"],["0:end:6","0 += 6 − 6 + 1","","7 → [3, 4] ✓"]],
  "hit": 3},
 "side": [["Paint units", "O(time)", "O(n)", "Small timestamps"],
          ["prev timestamp", "O(logs)", "O(logs)", "Default answer"]],
 "trigger": "Nested start / end events → a <b>call stack</b>; bill the gap since the last event to the top.",
 "edges": "Recursion (same id twice) · start and end at the same t · idle gaps.",
 "related": "#1472 Design Browser History · #394 Decode String",
 "recall": "start: top += t − prev, push, prev = t; end: pop += t − prev + 1, prev = t + 1.",
}

DECODE_STRING = {
 "id": "decode-string", "lc": 394, "title": "Decode String", "diff": "Medium",
 "tags": ["Stack", "Recursion", "Parsing"], "tech": "Save (count, outer string) at \"[\"",
 "problem": ["Decode k[encoded] (encoded repeated k times), with nesting allowed. Return the decoded string.",
             "When you meet \"[\", you have to put the current work aside and come back to it at the matching \"]\": that's what a stack (or a recursive call) is for."],
 "bullets": ["1 ≤ n ≤ 30; 1 ≤ k ≤ 300.", "Input is valid; digits only appear as counts."],
 "example": "\"3[a]2[bc]\"     → \"aaabcbc\"\n\"3[a2[c]]\"      → \"accaccacc\"\n\"2[abc]3[cd]ef\" → \"abcabccdcdcdef\"",
 "example_note": "Counts can have several digits, like 12[x].",
 "approaches": [
  {"title": "Recursive descent", "time": "O(output)", "space": "O(depth)",
   "intuition": "decode() reads until \"]\" or the end. At \"[\" it calls itself for the inside and repeats the result k times.",
   "steps": ["Digit → k = k · 10 + d.", "\"[\" → out += decode() × k.", "\"]\" → return out.", "Letter → append."],
   "note": "A shared index i walks the string once.",
   "code": """func decodeString(_ s: String) -> String {
    let c = Array(s)
    var i = 0
    func decode() -> String {  // reads up to "]" or the end
        var out = "", k = 0
        while i < c.count {
            let ch = c[i]; i += 1
            if let d = ch.wholeNumberValue { k = k * 10 + d }
            else if ch == "[" {
                out += String(repeating: decode(), count: k)
                k = 0
            }
            else if ch == "]" { return out }
            else { out.append(ch) }
        }
        return out
    }
    return decode()
}"""},
  {"title": "Two stacks: counts and outer strings", "time": "O(output)", "space": "O(output)",
   "intuition": "at \"[\" push the count and the string built so far, then start fresh. At \"]\", the finished inside is repeated and appended to the saved outer string.",
   "steps": ["\"[\" → push k and cur; reset both.", "\"]\" → cur = outer.pop + cur × counts.pop.", "Digits build k; letters extend cur."],
   "note": "The same as the recursion, with the call stack made explicit.",
   "code": """func decodeString(_ s: String) -> String {
    var counts: [Int] = [], outer: [String] = []
    var cur = "", k = 0
    for ch in s {
        if let d = ch.wholeNumberValue { k = k * 10 + d }
        else if ch == "[" {
            counts.append(k); outer.append(cur)
            k = 0; cur = ""
        } else if ch == "]" {
            let times = counts.removeLast()
            cur = outer.removeLast()
                + String(repeating: cur, count: times)
        } else {
            cur.append(ch)
        }
    }
    return cur
}"""},
 ],
 "dry": {"intro": "<code>\"3[a2[c]]\"</code> · approach 2",
  "headers": ["Char", "counts", "outer", "cur"],
  "rows": [["3 [","3","\"\"","\"\""],["a","3","\"\"","a"],["2 [","3 2","\"\" a","\"\""],["c","3 2","\"\" a","c"],["]","3","\"\"","a + cc = acc"],["]","","","\"\" + acc × 3 ✓"]],
  "hit": 5},
 "side": [["Recursion", "O(output)", "O(depth)", "Reads naturally"],
          ["Two stacks", "O(output)", "O(output)", "Default answer"]],
 "trigger": "Nested <b>k[…]</b> or any \"pause this, do the inner part, resume\" → stack of saved context (or recursion).",
 "edges": "Multi-digit counts · letters after \"]\" · deep nesting.",
 "related": "#726 Number of Atoms · #224 Basic Calculator · #1190 Reverse Substrings Between Each Pair of Parentheses",
 "recall": "\"[\" push (k, cur), reset; \"]\" cur = savedCur + cur × savedK.",
}

RPN = {
 "id": "evaluate-reverse-polish", "lc": 150, "title": "Evaluate Reverse Polish Notation", "diff": "Medium",
 "tags": ["Stack", "Expression"], "tech": "Operator pops two, pushes one",
 "problem": ["Evaluate an expression in reverse Polish notation (operators after their operands): +, −, *, / on integers, with division truncating toward zero.",
             "Postfix needs no brackets: every operator applies to the two most recent results."],
 "bullets": ["1 ≤ tokens ≤ 10⁴.", "Always valid; no division by zero; fits in 32 bits."],
 "example": "[\"2\",\"1\",\"+\",\"3\",\"*\"]  → 9\n  ((2 + 1) * 3)\n[\"4\",\"13\",\"5\",\"/\",\"+\"] → 6",
 "example_note": "13 / 5 = 2 (truncated).",
 "approaches": [
  {"title": "Recursion from the end", "time": "O(n)", "space": "O(n)",
   "intuition": "the last token is the root of the expression. If it's an operator, evaluate its right operand (from the end), then its left.",
   "steps": ["t = token at i; i −= 1.", "Number → return it.", "Else b = eval(), a = eval(), apply."],
   "note": "Order matters: the right operand comes first when reading backwards.",
   "code": """func evalRPN(_ tokens: [String]) -> Int {
    var i = tokens.count - 1
    func eval() -> Int {
        let t = tokens[i]; i -= 1
        if let x = Int(t) { return x }
        let b = eval(), a = eval()  // right operand first
        switch t {
        case "+": return a + b
        case "-": return a - b
        case "*": return a * b
        default: return a / b
        }
    }
    return eval()
}"""},
  {"title": "Operand stack", "time": "O(n)", "space": "O(n)",
   "intuition": "push numbers. An operator pops b (top) then a, and pushes a op b.",
   "steps": ["Int(t) succeeds → push.", "Else b = pop, a = pop, push a op b.", "The last value left is the answer."],
   "note": "<code>Int(\"-3\")</code> parses negatives; <code>Int(\"-\")</code> is nil, so the minus operator is detected.",
   "code": """func evalRPN(_ tokens: [String]) -> Int {
    var stack: [Int] = []
    for t in tokens {
        if let x = Int(t) { stack.append(x); continue }
        let b = stack.removeLast(), a = stack.removeLast()
        switch t {
        case "+": stack.append(a + b)
        case "-": stack.append(a - b)
        case "*": stack.append(a * b)
        default: stack.append(a / b)  // truncates toward 0
        }
    }
    return stack[0]
}"""},
 ],
 "dry": {"intro": "<code>[\"4\",\"13\",\"5\",\"/\",\"+\"]</code> · approach 2",
  "headers": ["Token", "Stack"],
  "rows": [["4","4"],["13","4 13"],["5","4 13 5"],["/","4 2"],["+","6 ✓"]],
  "hit": 4},
 "side": [["Recursion", "O(n)", "O(n)", "Tree view"],
          ["Stack", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Postfix expression → <b>operand stack</b>; pop b, then a.",
 "edges": "Single number · negative numbers · truncating negative division.",
 "related": "#224 Basic Calculator · #227 Basic Calculator II · #1597 Build Binary Expression Tree From Infix Expression",
 "recall": "Number push; operator: b = pop, a = pop, push a op b.",
}

CALC_II = {
 "id": "basic-calculator-ii", "lc": 227, "title": "Basic Calculator II", "diff": "Medium",
 "tags": ["Stack", "Precedence", "Parsing"], "tech": "Apply the previous operator to each number",
 "problem": ["Evaluate a string with non-negative integers, +, −, *, / and spaces (no brackets). Division truncates toward zero. Don't use eval.",
             "* and / bind tighter, so they act on the last term immediately; + and − start a new term to be added at the end."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁵.", "Valid expression; results fit in 32 bits."],
 "example": "\"3+2*2\"     → 7\n\" 3/2 \"     → 1\n\" 3+5 / 2 \"  → 5",
 "example_note": "5 / 2 = 2 happens before the addition.",
 "approaches": [
  {"title": "Stack of terms", "time": "O(n)", "space": "O(n)",
   "intuition": "read a number, then apply the operator that came <i>before</i> it: + pushes it, − pushes its negative, * and / combine it with the top. Finally sum the stack.",
   "steps": ["Build num from digits.", "At an operator or the last char: apply op to num.", "op = this char; num = 0.", "Sum the stack."],
   "note": "Spaces are skipped because they're neither digits nor operators.",
   "code": """func calculate(_ s: String) -> Int {
    let chars = Array(s)
    var stack: [Int] = [], num = 0, op: Character = "+"
    for (i, ch) in chars.enumerated() {
        if let d = ch.wholeNumberValue { num = num * 10 + d }
        if (!ch.isNumber && ch != " ") || i == chars.count - 1 {
            switch op {  // the operator before num
            case "+": stack.append(num)
            case "-": stack.append(-num)
            case "*": stack.append(stack.removeLast() * num)
            default: stack.append(stack.removeLast() / num)
            }
            op = ch; num = 0
        }
    }
    return stack.reduce(0, +)
}"""},
  {"title": "Only the last term", "time": "O(n)", "space": "O(1)",
   "intuition": "* and / only ever touch the top of the stack, and everything below is just summed. So keep result (the sum below) and last (the top).",
   "steps": ["+ / − → result += last; last = ±num.", "* → last *= num; / → last /= num.", "Return result + last."],
   "note": "Same logic, with the stack shrunk to two numbers.",
   "code": """func calculate(_ s: String) -> Int {
    let chars = Array(s)
    var result = 0, last = 0, num = 0, op: Character = "+"
    for (i, ch) in chars.enumerated() {
        if let d = ch.wholeNumberValue { num = num * 10 + d }
        if (!ch.isNumber && ch != " ") || i == chars.count - 1 {
            switch op {
            case "+": result += last; last = num
            case "-": result += last; last = -num
            case "*": last *= num
            default: last /= num  // truncates toward 0
            }
            op = ch; num = 0
        }
    }
    return result + last
}"""},
 ],
 "dry": {"intro": "<code>\"3+2*2\"</code> · approach 2",
  "headers": ["num", "op applied", "result", "last"],
  "rows": [["3","+","0","3"],["2","+","3","2"],["2 (end)","*","3","4 → 3 + 4 = 7 ✓"]],
  "hit": 2},
 "side": [["Term stack", "O(n)", "O(n)", "Easy to extend"],
          ["result + last", "O(n)", "O(1)", "Default answer"]],
 "trigger": "+ − * / without brackets → <b>apply the previous operator</b>; * and / modify the last term.",
 "edges": "Spaces everywhere · single number · −7 / 2 style truncation (via −num).",
 "related": "#224 Basic Calculator · #772 Basic Calculator III · #150 Evaluate Reverse Polish Notation",
 "recall": "On each operator: apply the previous op to num (+ push, − push −num, * / on top); sum.",
}

CALC = {
 "id": "basic-calculator", "lc": 224, "title": "Basic Calculator", "diff": "Hard",
 "tags": ["Stack", "Brackets", "Signs"], "tech": "Push (result, sign) at \"(\"",
 "problem": ["Evaluate a string with integers, +, −, brackets and spaces. \"−\" can also be unary, as in \"−(2 + 3)\". Don't use eval.",
             "There's no * or /, so the only difficulty is brackets: a bracket is a sub-result multiplied by the sign in front of it."],
 "bullets": ["1 ≤ n ≤ 3 · 10⁵.", "Valid expression; no \"+\" as a unary sign."],
 "example": "\"1 + 1\"               → 2\n\" 2-1 + 2 \"           → 3\n\"(1+(4+5+2)-3)+(6+8)\" → 23\n\"-(2+3)\"              → -5",
 "example_note": "A leading \"−\" is just 0 − (…).",
 "approaches": [
  {"title": "Recursion for each bracket", "time": "O(n)", "space": "O(depth)",
   "intuition": "expr() evaluates until \")\" or the end. At \"(\" it calls itself; the returned value is treated like a number.",
   "steps": ["Digits build num.", "+ / − → result += sign · num; set sign.", "\"(\" → num = expr().", "\")\" → stop; return result + sign · num."],
   "note": "Reads like the grammar.",
   "code": """func calculate(_ s: String) -> Int {
    let c = Array(s)
    var i = 0
    func expr() -> Int {  // until ")" or the end
        var result = 0, num = 0, sign = 1
        while i < c.count {
            let ch = c[i]; i += 1
            if let d = ch.wholeNumberValue { num = num * 10 + d }
            else if ch == "+" || ch == "-" {
                result += sign * num; num = 0
                sign = ch == "+" ? 1 : -1
            }
            else if ch == "(" { num = expr() }  // acts as a number
            else if ch == ")" { break }
        }
        return result + sign * num
    }
    return expr()
}"""},
  {"title": "Stack of (result, sign) per bracket", "time": "O(n)", "space": "O(depth)",
   "intuition": "keep a running result and the sign of the next number. At \"(\", save (result, sign) and start a fresh result. At \")\", finish the inner result and fold it back: saved + savedSign · inner.",
   "steps": ["+ / − → result += sign · num; sign = ±1.", "\"(\" → push (result, sign); reset.", "\")\" → result = before + groupSign · (result + sign · num)."],
   "note": "Unary minus needs no special case: it's 0 − the next thing.",
   "code": """func calculate(_ s: String) -> Int {
    var result = 0, num = 0, sign = 1
    var stack: [(Int, Int)] = []  // (result before "(", sign)
    for ch in s {
        if let d = ch.wholeNumberValue {
            num = num * 10 + d; continue
        }
        switch ch {
        case "+", "-":
            result += sign * num; num = 0
            sign = ch == "+" ? 1 : -1
        case "(":
            stack.append((result, sign))
            result = 0; sign = 1
        case ")":
            result += sign * num; num = 0
            let (before, groupSign) = stack.removeLast()
            result = before + groupSign * result
        default: break  // space
        }
    }
    return result + sign * num
}"""},
 ],
 "dry": {"intro": "<code>\"1-(4+5)\"</code> · approach 2",
  "headers": ["Char", "result", "sign", "Stack"],
  "rows": [["1 −","1","−1",""],["(","0","+1","(1, −1)"],["4 +","4","+1","(1, −1)"],["5 )","4 + 5 = 9 → 1 + (−1)(9) = −8","+1","✓"]],
  "hit": 3},
 "side": [["Recursion", "O(n)", "O(depth)", "Grammar-shaped"],
          ["(result, sign) stack", "O(n)", "O(depth)", "Default answer"]],
 "trigger": "Brackets with + and − only → push <b>(result so far, sign before the bracket)</b>; fold back at \")\".",
 "edges": "Unary minus · nested \"−(−(…))\" · spaces · multi-digit numbers.",
 "related": "#227 Basic Calculator II · #772 Basic Calculator III · #394 Decode String",
 "recall": "\"(\" push (result, sign), reset; \")\" result = before + sign · (result + sign · num).",
}

QUEUE_STACKS = {
 "id": "queue-using-stacks", "lc": 232, "title": "Implement Queue using Stacks", "diff": "Easy",
 "tags": ["Design", "Two stacks", "Amortised"], "tech": "inbox / outbox, refill lazily",
 "problem": ["Build a FIFO queue (push, pop, peek, empty) using only stack operations: push to top, peek / pop from top, size, isEmpty.",
             "Pouring a stack into another reverses it, which turns last-in-first-out into first-in-first-out."],
 "bullets": ["Up to 100 calls; pop / peek only on a non-empty queue.", "Follow-up: amortised O(1) per operation."],
 "example": "push(1), push(2)\npeek() → 1\npop()  → 1\nempty() → false",
 "example_note": "Swift arrays are the stacks here: append, popLast, last.",
 "approaches": [
  {"title": "Keep one stack in queue order", "time": "O(n) push, O(1) pop", "space": "O(n)",
   "intuition": "keep the front of the queue on top. To push, move everything aside, put the new value at the bottom, and move everything back.",
   "steps": ["push: s → tmp; s.append(x); tmp → s.", "pop / peek: the top of s."],
   "note": "Every push moves the whole queue twice.",
   "code": """class MyQueue {
    private var s: [Int] = [], tmp: [Int] = []  // s.last = front

    func push(_ x: Int) {
        while let y = s.popLast() { tmp.append(y) }
        s.append(x)
        while let y = tmp.popLast() { s.append(y) }
    }
    func pop() -> Int { s.removeLast() }
    func peek() -> Int { s.last! }
    func empty() -> Bool { s.isEmpty }
}"""},
  {"title": "Inbox and outbox, refill only when empty", "time": "Amortised O(1)", "space": "O(n)",
   "intuition": "push to inbox. pop and peek read from outbox; only when outbox is empty, pour all of inbox into it, which puts the oldest value on top.",
   "steps": ["push → inbox.", "pop / peek → refill if outbox is empty, then use its top.", "empty → both empty."],
   "note": "Each value is moved at most once, so n operations cost O(n) in total.",
   "code": """class MyQueue {
    private var inbox: [Int] = [], outbox: [Int] = []

    func push(_ x: Int) { inbox.append(x) }
    func pop() -> Int { refill(); return outbox.removeLast() }
    func peek() -> Int { refill(); return outbox.last! }
    func empty() -> Bool { inbox.isEmpty && outbox.isEmpty }

    private func refill() {  // only when outbox is empty
        guard outbox.isEmpty else { return }
        while let x = inbox.popLast() { outbox.append(x) }
    }
}"""},
 ],
 "dry": {"intro": "push 1, push 2, peek, push 3, pop, pop · approach 2",
  "headers": ["Call", "inbox", "outbox", "Returns"],
  "rows": [["push 1, push 2","1 2","",""],["peek (refill)","","2 1","1"],["push 3","3","2 1",""],["pop","3","2","1"],["pop","3","","2 ✓"]],
  "hit": 4},
 "side": [["One ordered stack", "O(n) push", "O(n)", "Simple"],
          ["Inbox / outbox", "O(1) amortised", "O(n)", "Default answer"]],
 "trigger": "FIFO from LIFO parts → <b>two stacks</b>, pour only when the output side is empty.",
 "edges": "Interleaved push / pop · peek twice · pop to empty.",
 "related": "#225 Implement Stack using Queues · #641 Design Circular Deque",
 "recall": "push → inbox; pop / peek: if outbox empty, pour inbox into it; use outbox's top.",
}

STACK_QUEUES = {
 "id": "stack-using-queues", "lc": 225, "title": "Implement Stack using Queues", "diff": "Easy",
 "tags": ["Design", "Queue", "Rotation"], "tech": "Rotate the new value to the front",
 "problem": ["Build a LIFO stack (push, pop, top, empty) using only queue operations: add to back, peek / remove from front, size, isEmpty.",
             "Swift has no built-in queue, so the code uses an Array restricted to queue operations: append, removeFirst, first."],
 "bullets": ["Up to 100 calls.", "Follow-up: use only one queue."],
 "example": "push(1), push(2)\ntop() → 2\npop() → 2\nempty() → false",
 "example_note": "<code>removeFirst()</code> on an Array is O(n); a real queue would make it O(1).",
 "approaches": [
  {"title": "Two queues: move all but the last", "time": "O(n) pop", "space": "O(n)",
   "intuition": "push to q1. To pop, move everything except the last value to q2, take that last value, then swap the queues.",
   "steps": ["push → q1.", "pop → move q1.count − 1 values to q2; remove the last; swap.", "top → pop and push it back."],
   "note": "Every pop and top moves the whole stack.",
   "code": """class MyStack {
    private var q1: [Int] = [], q2: [Int] = []  // queues only

    func push(_ x: Int) { q1.append(x) }
    func pop() -> Int {
        while q1.count > 1 { q2.append(q1.removeFirst()) }
        let x = q1.removeFirst()
        (q1, q2) = (q2, [])
        return x
    }
    func top() -> Int { let x = pop(); push(x); return x }
    func empty() -> Bool { q1.isEmpty }
}"""},
  {"title": "One queue: rotate after each push", "time": "O(n) push, O(1) pop", "space": "O(n)",
   "intuition": "after appending x, move the count − 1 older values from the front to the back. Now x is at the front, so the queue's front is always the stack's top.",
   "steps": ["append x.", "Repeat count − 1 times: append(removeFirst()).", "pop / top use the front."],
   "note": "Pushes are expensive, reads are cheap; meets the one-queue follow-up.",
   "code": """class MyStack {
    private var q: [Int] = []  // used only as a queue

    func push(_ x: Int) {
        q.append(x)
        for _ in 0..<(q.count - 1) {  // rotate x to the front
            q.append(q.removeFirst())
        }
    }
    func pop() -> Int { q.removeFirst() }
    func top() -> Int { q.first! }
    func empty() -> Bool { q.isEmpty }
}"""},
 ],
 "dry": {"intro": "push 1, push 2, push 3 · approach 2",
  "headers": ["Call", "After append", "After rotating"],
  "rows": [["push 1","1","1"],["push 2","1 2","2 1"],["push 3","2 1 3","3 2 1 → front is the top ✓"]],
  "hit": 2},
 "side": [["Two queues", "O(n) pop", "O(n)", "Cheap pushes"],
          ["One queue + rotate", "O(n) push", "O(n)", "Follow-up answer"]],
 "trigger": "LIFO from a FIFO → <b>rotate</b> so the newest value is at the front.",
 "edges": "Single element · top then pop · many pushes.",
 "related": "#232 Implement Queue using Stacks · #622 Design Circular Queue",
 "recall": "push: append, then move count − 1 values from front to back; front = top.",
}

MIN_STACK = {
 "id": "min-stack", "lc": 155, "title": "Min Stack", "diff": "Medium",
 "tags": ["Design", "Auxiliary stack"], "tech": "Remember the min at each height",
 "problem": ["Design a stack with push, pop, top and getMin, all in O(1).",
             "The minimum only changes when something is pushed or popped, so record the minimum alongside each level of the stack."],
 "bullets": ["−2³¹ ≤ val ≤ 2³¹ − 1; up to 3 · 10⁴ calls.", "pop / top / getMin only on a non-empty stack."],
 "example": "push(-2), push(0), push(-3)\ngetMin() → -3\npop()\ntop()    → 0\ngetMin() → -2",
 "example_note": "After popping −3, the min goes back to −2.",
 "approaches": [
  {"title": "Scan for the min", "time": "O(n) getMin", "space": "O(n)",
   "intuition": "a plain stack; getMin looks at every element.",
   "steps": ["getMin → stack.min()."],
   "note": "Fails the O(1) requirement.",
   "code": """class MinStack {
    private var stack: [Int] = []
    func push(_ val: Int) { stack.append(val) }
    func pop() { stack.removeLast() }
    func top() -> Int { stack.last! }
    func getMin() -> Int { stack.min()! }
}"""},
  {"title": "Store (value, min so far) pairs", "time": "O(1)", "space": "O(n)",
   "intuition": "each entry remembers the minimum of itself and everything below it.",
   "steps": ["push → (val, min(val, top.min)).", "getMin → top.min."],
   "note": "Simple and always correct; stores a min for every element.",
   "code": """class MinStack {
    private var stack: [(val: Int, min: Int)] = []
    func push(_ val: Int) {
        stack.append((val, min(val, stack.last?.min ?? val)))
    }
    func pop() { stack.removeLast() }
    func top() -> Int { stack.last!.val }
    func getMin() -> Int { stack.last!.min }
}"""},
  {"title": "Second stack holding only new minimums", "time": "O(1)", "space": "O(n) worst",
   "intuition": "mins holds the history of minimums. Push onto it only when val ≤ the current min; pop from it only when the popped value equals its top.",
   "steps": ["push: val ≤ mins.last → also push to mins.", "pop: removed == mins.last → pop mins.", "getMin → mins.last."],
   "note": "<code>≤</code> (not &lt;) keeps duplicates of the minimum safe.",
   "code": """class MinStack {
    private var stack: [Int] = [], mins: [Int] = []
    func push(_ val: Int) {
        stack.append(val)
        if val <= mins.last ?? Int.max { mins.append(val) }
    }
    func pop() {
        if stack.removeLast() == mins.last { mins.removeLast() }
    }
    func top() -> Int { stack.last! }
    func getMin() -> Int { mins.last! }
}"""},
 ],
 "dry": {"intro": "the example · approach 3",
  "headers": ["Call", "stack", "mins", "Returns"],
  "rows": [["push −2, 0, −3","−2 0 −3","−2 −3",""],["getMin","","","−3"],["pop","−2 0","−2",""],["top, getMin","","","0, −2 ✓"]],
  "hit": 3},
 "side": [["Scan", "O(n) getMin", "O(n)", "Not O(1)"],
          ["Pairs", "O(1)", "O(n)", "Simplest O(1)"],
          ["Min stack", "O(1)", "O(n) worst", "Default answer"]],
 "trigger": "A stack that also answers an aggregate (min, max) in O(1) → <b>store the aggregate per level</b>.",
 "edges": "Duplicate minimums · Int.min / Int.max values · pop back to a single element.",
 "related": "#716 Max Stack · #232 Implement Queue using Stacks · #901 Online Stock Span",
 "recall": "mins gets val when val ≤ mins.last; pop mins when the popped value equals mins.last.",
}

MATCHING = [VALID_PARENS, MAX_DEPTH, MIN_ADD, MIN_REMOVE, VALID_STAR, LONGEST_VALID]
CANCEL = [ADJ_DUPES, BASEBALL, STARS, ASTEROIDS, SIMPLIFY_PATH, VALIDATE_SEQ, EXCLUSIVE_TIME, DECODE_STRING]
EXPR = [RPN, CALC_II, CALC]
DESIGN = [QUEUE_STACKS, STACK_QUEUES, MIN_STACK]
