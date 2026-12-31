# Topic 01 · Arrays and Strings Basics (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# Reuses the tested problems from the earlier Arrays / Strings / Two Pointers modules.
import arrays, strings, twopointers

import arrays_extra, strings_extra
_BY_ID = {p["id"]: p for p in arrays_extra.NEW + strings_extra.NEW}
_BY_ID.update({p["id"]: p for m in (arrays, strings, twopointers) for p in m.PROBLEMS})

INTEGER_TO_ENGLISH = {
 "id": "integer-to-english", "lc": 273, "title": "Integer to English Words", "diff": "Hard",
 "tags": ["Simulation", "Groups of three"], "tech": "Chunks of three + scale words",
 "problem": ["Convert a non-negative integer to its English words, e.g. 123 → \"One Hundred Twenty Three\". Words are capitalised and separated by single spaces.",
             "Like reading a cheque aloud: split the number at the commas, say each three-digit group, then add \"Thousand\", \"Million\" or \"Billion\"."],
 "bullets": ["0 ≤ num ≤ 2³¹ − 1 (up to the billions).", "No \"and\", no hyphens: \"Forty Five\", not \"forty-five\"."],
 "example": "123     → \"One Hundred Twenty Three\"\n12345   → \"Twelve Thousand Three\n           Hundred Forty Five\"\n1000010 → \"One Million Ten\"",
 "example_note": "The empty thousands group in 1,000,010 adds nothing, not \"Zero Thousand\".",
 "approaches": [
  {"tier": "Recursive", "title": "Recurse on place value", "time": "O(log n)", "space": "O(log n)",
   "intuition": "the number falls into one range: below 20, below 100, below 1000, or a thousands, millions or billions part. Say the leading part, its scale word, then recurse on the remainder.",
   "steps": ["Return word arrays, not strings, so spacing can't go wrong.", "1–19 and the tens come from lookup tables.", "Join with single spaces once, at the end; 0 alone is \"Zero\"."],
   "note": "Each range is one line of the switch.",
   "code": """private let below20 = ["", "One", "Two", "Three", "Four",
    "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven",
    "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen"]
private let tens = ["", "", "Twenty", "Thirty", "Forty",
    "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

func numberToWords(_ num: Int) -> String {
    num == 0 ? "Zero" : words(num).joined(separator: " ")
}

private func words(_ n: Int) -> [String] {
    let (k, m, b) = (1_000, 1_000_000, 1_000_000_000)
    switch n {
    case 0: return []
    case 1..<20: return [below20[n]]
    case 20..<100: return [tens[n / 10]] + words(n % 10)
    case 100..<k:
        return [below20[n / 100], "Hundred"] + words(n % 100)
    case k..<m: return words(n / k) + ["Thousand"] + words(n % k)
    case m..<b: return words(n / m) + ["Million"] + words(n % m)
    default: return words(n / b) + ["Billion"] + words(n % b)
    }
}"""},
  {"tier": "Iterative", "title": "Groups of three, right to left", "time": "O(log n)", "space": "O(log n)",
   "intuition": "peel off three digits at a time with % 1000. Each group is said the same way (hundreds, then 1–99); only the scale word differs. Skip groups that are 0.",
   "steps": ["chunk = n % 1000; skip it if 0.", "Words for the chunk, plus scales[i].", "Prepend; n /= 1000; i += 1."],
   "note": "Uses the same two tables as approach 1.",
   "code": """func numberToWords(_ num: Int) -> String {
    if num == 0 { return "Zero" }
    let scales = ["", "Thousand", "Million", "Billion"]
    var n = num, i = 0
    var parts: [String] = []
    while n > 0 {
        let chunk = n % 1000
        if chunk > 0 {  // an all-zero group says nothing
            var group = threeDigits(chunk)
            if !scales[i].isEmpty { group.append(scales[i]) }
            parts = group + parts
        }
        n /= 1000
        i += 1
    }
    return parts.joined(separator: " ")
}

private func threeDigits(_ n: Int) -> [String] {
    var out: [String] = []
    if n >= 100 { out += [below20[n / 100], "Hundred"] }
    let r = n % 100
    if r >= 20 {
        out.append(tens[r / 10])
        if r % 10 > 0 { out.append(below20[r % 10]) }
    } else if r > 0 {
        out.append(below20[r])
    }
    return out
}""",
   "why": "<b>What interviewers grade:</b> the edge cases, not the idea. 0 → \"Zero\"; 1,000,010 skips its empty group; 20, 30… have no ones word; 10–19 are single words. Building word arrays and joining once avoids every double-space bug."},
 ],
 "dry": {"intro": "num = <code>1234567</code> · approach 2",
  "headers": ["i", "chunk", "Group words", "parts after"],
  "rows": [["0","567","Five Hundred Sixty Seven","Five Hundred Sixty Seven"],["1","234","Two Hundred Thirty Four Thousand","Two Hundred Thirty Four Thousand Five Hundred …"],["2","1","One Million","One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven ✓"]],
  "hit": 2, "mono": [9], "note": "Groups are built right to left and prepended, so they come out in reading order."},
 "side": [["Recursive by place value", "O(log n)", "O(log n)", "Compact, mirrors the ranges"],
          ["Groups of three", "O(log n)", "O(log n)", "Easiest to explain"]],
 "side_headers": ["Approach", "Time", "Space", "Use when"],
 "trigger": "Number → words, or any <b>positional formatting</b> → split into fixed-size groups, format one group, attach the group's unit.",
 "edges": "0 → \"Zero\" · empty middle groups (1,000,010) · 10–19 and exact tens · 2³¹ − 1 · no trailing spaces.",
 "related": "#12 Integer to Roman · #13 Roman to Integer · #1556 Thousand Separator",
 "recall": "0 → Zero. Take n % 1000 groups right to left; say hundreds, then tens + ones (or 1–19); add Thousand / Million / Billion; skip empty groups; join once.",
}
_BY_ID[INTEGER_TO_ENGLISH["id"]] = INTEGER_TO_ENGLISH

TOPIC = {
    "num": "01",
    "name": "Arrays and Strings Basics",
    "slug": "arrays",  # keeps the old Arrays checkbox progress
    "lead": "The warm-up topic: walk the data once, keep a little state, and edit in place. Four sub-topics, each with its own core move. Strings in Swift aren't random-access, so convert once with <code>Array(s)</code> or <code>Array(s.utf8)</code> when you need O(1) indexing.",
    "subtopics": [
        {"name": "Traversal and Counting",
         "spot": "the answer comes from a single pass: a run length, a best-so-far, a comparison with the previous element, or a count of something.",
         "move": "one loop with a few variables (current run, best, previous) updated at each element.",
         "template": """var run = 0, best = 0
for x in nums {
    run = (x == target) ? run + 1 : 0
    best = max(best, run)
}""",
         "ids": ["max-consecutive-ones", "length-of-last-word", "longest-common-prefix", "first-occurrence",
                 "third-maximum", "missing-ranges", "count-binary-substrings", "zero-filled-subarrays"]},
        {"name": "In-place Rearrangement",
         "spot": "elements must move to new positions (rotate, shuffle, next order) with O(1) extra space.",
         "move": "reversals, index arithmetic and swaps instead of a second array.",
         "template": """// rotate right by k: three reversals
k %= n
a.reverse()
a[..<k].reverse()
a[k...].reverse()""",
         "ids": ["shuffle-the-array", "rotate-string", "rotate-array", "next-permutation", "increasing-triplet"]},
        {"name": "Majority Voting (Boyer-Moore)",
         "spot": "find values appearing more than n/2 (or n/3) times in O(1) space.",
         "move": "pairs of different values cancel out; keep k − 1 candidates with counters, then verify them in a second pass.",
         "template": """var cand = 0, count = 0
for x in nums {
    if count == 0 { cand = x }
    count += (x == cand) ? 1 : -1
}""",
         "ids": ["majority-element", "majority-element-ii"]},
        {"name": "Simulation and String Building",
         "spot": "the problem spells out the rules; the difficulty is following them exactly, edge cases included.",
         "move": "build the output in a buffer (<code>[Character]</code> or <code>[String]</code>) and join once at the end.",
         "template": """var out: [String] = []
for part in parts where !part.isEmpty {
    out.append(transform(part))
}
return out.joined(separator: " ")""",
         "ids": ["reverse-words", "zigzag-conversion", "count-and-say", "one-edit-distance", "add-bold-tag",
                 "integer-to-english", "text-justification", "guess-the-word"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
