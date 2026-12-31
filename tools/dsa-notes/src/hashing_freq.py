# Topic 02 · Hashing and Frequency Counting (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# Reuses tested problems from the earlier Hash Tables / Strings / Two Pointers modules.
import hashing, strings, twopointers

import arrays_extra, strings_extra
_BY_ID = {p["id"]: p for p in arrays_extra.NEW + strings_extra.NEW}
_BY_ID.update({p["id"]: p for m in (hashing, strings, twopointers) for p in m.PROBLEMS})

VALID_SUDOKU = {
 "id": "valid-sudoku", "lc": 36, "title": "Valid Sudoku", "diff": "Medium",
 "tags": ["Sets per unit", "Bitmask"], "tech": "27 \"seen\" sets, one pass",
 "problem": ["A 9 × 9 board is partly filled with digits 1–9 (\".\" is empty). Is it <b>valid</b>: no digit repeated in any row, any column, or any of the nine 3 × 3 boxes? Only filled cells are checked; the board doesn't have to be solvable.",
             "Like a seating chart with three rules: nobody shares a row, a column or a table. Keep one guest list per row, column and table, and the first repeat breaks it."],
 "bullets": ["board is 9 × 9; cells are \"1\"–\"9\" or \".\".", "Box index = (r / 3) · 3 + c / 3."],
 "example": "8 3 . | . 7 . | . . .\n6 . . | 1 9 5 | . . .\n. 9 8 | . . . | . 6 .\n8 . . | . 6 . | . . 3\n  … rows 5–9 …\n→ false",
 "example_note": "Example 2: two 8s in the top-left box (and in column 0). With a 5 in the corner it's valid.",
 "approaches": [
  {"title": "For each digit, scan its row, column and box", "time": "O(81 · 27)", "space": "O(1)",
   "intuition": "for every filled cell, look along its row, down its column and around its box for the same digit at any other position.",
   "steps": ["Skip empty cells.", "k = 0…8 walks the row, the column and the box together.", "Same digit elsewhere → false."],
   "note": "Constant for a 9 × 9 board, but each check is repeated many times.",
   "code": """func isValidSudoku(_ board: [[Character]]) -> Bool {
    for r in 0..<9 {
        for c in 0..<9 where board[r][c] != "." {
            let d = board[r][c]
            for k in 0..<9 {
                if k != c && board[r][k] == d { return false }
                if k != r && board[k][c] == d { return false }
                let br = 3 * (r / 3) + k / 3
                let bc = 3 * (c / 3) + k % 3
                if (br, bc) != (r, c) && board[br][bc] == d {
                    return false
                }
            }
        }
    }
    return true
}"""},
  {"title": "One pass with 27 Sets", "time": "O(81)", "space": "O(81)",
   "intuition": "keep a \"seen\" Set for each row, column and box. Visit each filled cell once; if its digit is already in any of its three Sets, there's a repeat.",
   "steps": ["Box index b = (r / 3) · 3 + c / 3.", "<code>insert(d).inserted</code> false in any Set → false.", "Every cell inserted → true."],
   "note": "Each cell is checked once.",
   "code": """func isValidSudoku(_ board: [[Character]]) -> Bool {
    var rows = [Set<Character>](repeating: [], count: 9)
    var cols = rows, boxes = rows
    for r in 0..<9 {
        for c in 0..<9 where board[r][c] != "." {
            let d = board[r][c], b = (r / 3) * 3 + c / 3
            if !rows[r].insert(d).inserted
                || !cols[c].insert(d).inserted
                || !boxes[b].insert(d).inserted {
                return false
            }
        }
    }
    return true
}"""},
  {"title": "Bitmask per row, column and box", "time": "O(81)", "space": "O(1)",
   "intuition": "digits are 1–9, so a Set of digits fits in the bits of one Int. Bit d set means \"d already used\" in that unit.",
   "steps": ["bit = 1 &lt;&lt; d.", "Already set in the row, column or box mask → false.", "OR the bit into all three masks."],
   "note": "27 integers instead of 27 Sets; no hashing at all.",
   "code": """func isValidSudoku(_ board: [[Character]]) -> Bool {
    var rows = [Int](repeating: 0, count: 9)
    var cols = rows, boxes = rows
    for r in 0..<9 {
        for c in 0..<9 {
            guard let d = board[r][c].wholeNumberValue else {
                continue  // "." has no digit value
            }
            let bit = 1 << d, b = (r / 3) * 3 + c / 3
            if (rows[r] | cols[c] | boxes[b]) & bit != 0 {
                return false
            }
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
        }
    }
    return true
}""",
   "why": "<b>Swift detail:</b> <code>&amp;</code> binds tighter than <code>!=</code> in Swift (unlike C), so <code>x &amp; bit != 0</code> means <code>(x &amp; bit) != 0</code>. <b>Box index:</b> r / 3 picks the band of boxes, c / 3 the box within it."},
 ],
 "dry": {"intro": "example 2 (8 in the corner) · approach 2, scanning row by row",
  "headers": ["Cell (r, c)", "Digit", "Box", "Result"],
  "rows": [["(0, 0)","8","0","rows[0], cols[0], boxes[0] get 8"],["(0, 1), (0, 4)","3, 7","0, 1","added"],["(1, 0), (1, 3–5)","6, 1, 9, 5","0, 1","added"],["(2, 1)","9","0","added"],["(2, 2)","8","0","8 already in boxes[0] → false ✓"]],
  "hit": 4, "mono": [9], "note": "The column-0 clash at (3, 0) is never reached: the box clash comes first."},
 "side": [["Scan per cell", "O(81 · 27)", "O(1)", "Opening answer"],
          ["27 Sets", "O(81)", "O(81)", "Default answer"],
          ["27 bitmasks", "O(81)", "O(1)", "Small fixed value range"]],
 "trigger": "Several <b>uniqueness rules</b> over overlapping groups → one \"seen\" set (or bitmask) per group, checked in a single pass.",
 "edges": "Empty board → true · valid but unsolvable boards are still valid · the box formula · digits as Characters, not Ints.",
 "related": "#37 Sudoku Solver · #2133 Check if Every Row and Column Contains All Numbers · #1001 Grid Illumination",
 "recall": "For each filled cell: b = (r / 3) · 3 + c / 3; if d is in rows[r], cols[c] or boxes[b] → false; else add it to all three.",
}
_BY_ID[VALID_SUDOKU["id"]] = VALID_SUDOKU

TOPIC = {
    "num": "02",
    "name": "Hashing and Frequency Counting",
    "slug": "hashing",  # keeps the old Hash Tables checkbox progress
    "lead": "Trade memory for speed: a Dictionary or Set answers \"seen it?\" and \"how many?\" in O(1) on average. Five sub-topics: build the table, look things up, count, find a canonical key, and use hashing as bookkeeping in bigger designs. Small integer or letter keys? A plain array beats hashing.",
    "cheat_title": "Swift hashing toolkit",
    "cheat_mono": True,
    "cheat": hashing.TOPIC["cheat"],
    "subtopics": [
        {"name": "Implementation",
         "spot": "you're asked to build the hash table itself.",
         "move": "hash the key to a bucket, chain colliding entries, and grow the table when it gets too full.",
         "template": """let b = slot(key)  // hash % capacity
if let i = buckets[b].firstIndex(
    where: { $0.key == key }) {
    buckets[b][i].value = value
} else {
    buckets[b].append((key, value))
}""",
         "ids": ["design-hashmap"]},
        {"name": "Lookup and Complement",
         "spot": "\"have I seen x before?\" or \"have I seen the partner target − x?\".",
         "move": "a Set or Dictionary of what's been seen, checked <b>before</b> inserting the current element.",
         "template": """var seen: [Int: Int] = [:]  // value → i
for (i, x) in nums.enumerated() {
    if let j = seen[target - x] {
        return [j, i]
    }
    seen[x] = i
}""",
         "ids": ["two-sum", "contains-duplicate", "contains-duplicate-ii", "intersection-ii",
                 "longest-consecutive", "valid-sudoku"]},
        {"name": "Frequency Counting",
         "spot": "the answer depends on <b>how many times</b> each value occurs, not where.",
         "move": "count into a Dictionary (or a 26-slot array for letters), then compare or scan the counts.",
         "template": """var count = [Int](repeating: 0, count: 26)
for c in s.utf8 {
    count[Int(c) - 97] += 1
}
// compare, spend or scan the counts""",
         "ids": ["valid-anagram", "ransom-note", "first-unique-character", "max-balloons", "good-pairs",
                 "longest-palindrome", "close-strings", "unique-frequencies", "good-splits"]},
        {"name": "Canonical Keys and Bijection",
         "spot": "items that are \"the same up to\" a reordering or shift, or a required one-to-one mapping.",
         "move": "compute a key the transformation doesn't change and group by it; for a bijection, check both directions.",
         "template": """let groups = Dictionary(grouping: strs) {
    String($0.sorted())  // canonical key
}
return Array(groups.values)""",
         "ids": ["isomorphic-strings", "word-pattern", "group-anagrams", "group-shifted"]},
        {"name": "Hashing in Practice",
         "spot": "a small system or a batch of queries where maps do the bookkeeping.",
         "move": "maps from IDs to data and back, or buckets keyed by what each item is waiting for.",
         "template": """var codeToURL: [String: String] = [:]
var urlToCode: [String: String] = [:]
// or: waiting[letter] = [items needing it]""",
         "ids": ["tinyurl", "matching-subsequences"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
