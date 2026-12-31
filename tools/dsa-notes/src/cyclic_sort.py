# Topic 09 · Cyclic Sort (AlgoMaster AM-600, Dec 2026). Flat list (no sub-topics on AlgoMaster).
# Four problems reused from earlier topics, each now showing a cyclic-sort approach; one new.
# Cyclic-sort ports tested in /home/claude/tests/cyc_ports.py.
import bits, hashing, arrays

_OLD = {p["id"]: p for m in (bits, hashing, arrays) for p in m.PROBLEMS}

def _with(pid, index, approach, side_row, **fields):
    p = dict(_OLD[pid])
    aps = [dict(a) for a in p["approaches"]]
    aps[index] = approach
    p["approaches"] = aps
    side = [list(r) for r in p["side"]]
    side[index] = side_row
    p["side"] = side
    p.update(fields)
    return p

MISSING = _with("missing-number", 1, {
    "title": "Cyclic sort: put each value at its own index", "time": "O(n)", "space": "O(1) extra",
    "intuition": "value v belongs at index v. Swap values home (ignoring n, which has no slot); afterwards the first index i holding something other than i is the missing number.",
    "steps": ["v &lt; n and a[v] ≠ v → swap a[i] with a[v] (don't move i).", "Else i += 1.", "First i with a[i] ≠ i; none → n."],
    "note": "Each swap puts one value home for good, so at most n swaps. Works on a copy.",
    "code": """func missingNumber(_ nums: [Int]) -> Int {
    var a = nums, i = 0
    while i < a.count {
        let v = a[i]
        if v < a.count && a[v] != v {
            a.swapAt(i, v)  // send v to index v
        } else {
            i += 1
        }
    }
    return a.indices.first { a[$0] != $0 } ?? a.count
}"""},
    ["Cyclic sort", "O(n)", "O(1) extra", "The topic's pattern"],
    trigger="Values from a known range like 0…n → <b>cyclic sort</b> them home, or XOR / Gauss sum without moving anything.",
)
_ma = [dict(a) for a in MISSING["approaches"]]
_ma[2]["why"] = _ma[2].get("why", "") + " <b>Gauss sum</b> works too: n(n + 1) / 2 minus the actual sum."
MISSING["approaches"] = _ma

DISAPPEARED = _with("numbers-disappeared", 0, {
    "title": "Set of present values", "time": "O(n)", "space": "O(n)",
    "intuition": "put every value in a Set, then list 1…n not in it.",
    "steps": ["present = Set(nums).", "Filter 1…n."],
    "note": "Breaks the no-extra-space follow-up.",
    "code": """func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    let present = Set(nums)
    return (1...nums.count).filter { !present.contains($0) }
}"""},
    ["Set", "O(n)", "O(n)", "Simplest linear"],
)
DISAPPEARED = dict(DISAPPEARED)
_da = [dict(a) for a in DISAPPEARED["approaches"]]
_da[1] = {
    "title": "Cyclic sort, then read the gaps", "time": "O(n)", "space": "O(1) extra",
    "intuition": "value v belongs at index v − 1. Swap each value home; a duplicate stops when its home already holds the same value. Afterwards, index i holding something other than i + 1 means i + 1 is missing.",
    "steps": ["a[home] ≠ a[i] → swap (stay at i).", "Else i += 1.", "Collect i + 1 for every a[i] ≠ i + 1."],
    "note": "Comparing values (not indices) stops duplicates from swapping forever.",
    "code": """func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    var a = nums, i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[home] != a[i] {
            a.swapAt(i, home)  // send a[i] home
        } else {
            i += 1  // home, or its home already holds a copy
        }
    }
    return a.indices.filter { a[$0] != $0 + 1 }.map { $0 + 1 }
}"""}
DISAPPEARED["approaches"] = _da
_ds = [list(r) for r in DISAPPEARED["side"]]
_ds[1] = ["Cyclic sort", "O(n)", "O(1) extra", "The topic's pattern"]
DISAPPEARED["side"] = _ds

MISMATCH = _with("set-mismatch", 1, {
    "title": "Cyclic sort: the duplicate lands in the missing slot", "time": "O(n)", "space": "O(1) extra",
    "intuition": "swap each value v to index v − 1. One value has two copies, so one copy can't go home; it ends up in the slot of the missing number.",
    "steps": ["Swap home unless the home already holds the same value.", "Find the index k with a[k] ≠ k + 1.", "Return [a[k], k + 1]."],
    "note": "One pass to place, one pass to read.",
    "code": """func findErrorNums(_ nums: [Int]) -> [Int] {
    var a = nums, i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[home] != a[i] { a.swapAt(i, home) } else { i += 1 }
    }
    let k = a.indices.first { a[$0] != $0 + 1 }!
    return [a[k], k + 1]  // [duplicate, missing]
}"""},
    ["Cyclic sort", "O(n)", "O(1) extra", "The topic's pattern"],
    trigger="Values 1…n with one repeated and one missing → <b>cyclic sort</b> (the duplicate sits in the missing slot), or XOR split.",
)
_mm = [dict(a) for a in MISMATCH["approaches"]]
_mm[2]["why"] = _mm[2].get("why", "") + " <b>Maths alternative:</b> the sum and the sum of squares give two equations for dup and missing."
MISMATCH["approaches"] = _mm

FIRST_MISSING = _OLD["first-missing-positive"]

FIND_DUPLICATE = {
 "id": "find-duplicate-number", "lc": 287, "title": "Find the Duplicate Number", "diff": "Medium",
 "tags": ["Cycle detection", "Pigeonhole"], "tech": "Floyd's tortoise and hare",
 "problem": ["<code>nums</code> has n + 1 values, each in 1…n, so at least one repeats; exactly one value repeats (possibly many times). Return it <b>without modifying</b> nums and with O(1) extra space.",
             "Read each value as a pointer: index i points to index nums[i]. Two indices point at the same place (the duplicate), so following the pointers from index 0 must fall into a loop, and the loop's entrance is the duplicate."],
 "bullets": ["1 ≤ n ≤ 10⁵; nums.count = n + 1.", "Follow-up: O(n) time, O(1) space, no changes to nums."],
 "example": "[1, 3, 4, 2, 2] → 2\n[3, 1, 3, 4, 2] → 3\n[3, 3, 3, 3, 3] → 3",
 "example_note": "The duplicate can appear more than twice.",
 "approaches": [
  {"title": "Cyclic sort on a copy", "time": "O(n)", "space": "O(n)",
   "intuition": "the topic's move: swap each value v to index v − 1. When the home already holds v and it isn't this slot, v is the duplicate.",
   "steps": ["home = a[i] − 1.", "a[home] == a[i]: if home ≠ i return a[i], else i += 1.", "Otherwise swap."],
   "note": "Fast, but it rearranges the array, so it needs a copy (the input must stay unchanged).",
   "code": """func findDuplicate(_ nums: [Int]) -> Int {
    var a = nums  // a copy: the input must stay unchanged
    var i = 0
    while true {
        let home = a[i] - 1
        if a[home] == a[i] {
            if home != i { return a[i] }  // a copy is already home
            i += 1
        } else {
            a.swapAt(i, home)
        }
    }
}"""},
  {"title": "Binary search on the value (pigeonhole)", "time": "O(n log n)", "space": "O(1)",
   "intuition": "count how many values are ≤ mid. Without a duplicate at or below mid, that count is at most mid; if it's more, the duplicate is in 1…mid.",
   "steps": ["lo = 1, hi = n.", "count(≤ mid) &gt; mid → hi = mid; else lo = mid + 1.", "Return lo."],
   "note": "Respects every constraint, at a log factor.",
   "code": """func findDuplicate(_ nums: [Int]) -> Int {
    var lo = 1, hi = nums.count - 1
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        let count = nums.filter { $0 <= mid }.count
        if count > mid { hi = mid } else { lo = mid + 1 }
    }
    return lo
}"""},
  {"title": "Floyd's cycle detection", "time": "O(n)", "space": "O(1)",
   "intuition": "treat i → nums[i] as a linked list starting at 0. The duplicate has two incoming pointers, so it's where a cycle begins. Phase 1: slow moves 1 step and fast 2 until they meet inside the cycle. Phase 2: restart slow at 0 and move both 1 step; they meet at the entrance.",
   "steps": ["slow = nums[0], fast = nums[nums[0]]; until equal: slow 1 step, fast 2.", "slow = 0; move both 1 step until equal.", "That index is the duplicate."],
   "note": "The answer to every follow-up.",
   "code": """func findDuplicate(_ nums: [Int]) -> Int {
    var slow = nums[0], fast = nums[nums[0]]
    while slow != fast {  // phase 1: meet inside the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]
    }
    slow = 0
    while slow != fast {  // phase 2: meet at the entrance
        slow = nums[slow]
        fast = nums[fast]
    }
    return slow
}""",
   "why": "<b>Why do they meet at the entrance?</b> If the entrance is μ steps from 0 and the meeting point is k steps into a cycle of length λ, then μ + k is a multiple of λ. So walking μ more steps from the meeting point lands on the entrance, exactly when the restarted pointer gets there."},
 ],
 "dry": {"intro": "nums = <code>[1, 3, 4, 2, 2]</code> (0 → 1 → 3 → 2 → 4 → 2 …) · approach 3",
  "headers": ["Phase", "slow", "fast"],
  "rows": [["1 (start)","1","3"],["1","3","4"],["1","2","4"],["1","4","4 → meet"],["2","0 → 1 → 3 → 2","4 → 2 → 4 → 2"],["2","2","2 → entrance = 2 ✓"]],
  "hit": 5, "note": "Index 2 is reached from both 3 and 4: two pointers into it."},
 "side": [["Cyclic sort on a copy", "O(n)", "O(n)", "If modifying were allowed"],
          ["Binary search on value", "O(n log n)", "O(1)", "Meets constraints"],
          ["Floyd's cycle", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Values 1…n in n + 1 slots, <b>read-only</b>, O(1) space → treat values as pointers and find the <b>cycle entrance</b>.",
 "edges": "Duplicate appears many times · duplicate is 1 or n · n = 1 ([1, 1]).",
 "related": "#142 Linked List Cycle II · #41 First Missing Positive · #442 Find All Duplicates in an Array",
 "recall": "Phase 1: slow = nums[slow], fast = nums[nums[fast]] until equal. Phase 2: slow = 0; step both until equal.",
}

TOPIC = {
    "num": "09",
    "name": "Cyclic Sort",
    "slug": "cyclicsort",
    "lead": "When values come from a known range like 1…n, each value has a <b>home index</b>. Swap every value home in O(n) (each swap fixes one value for good), then scan once: any slot not holding its own value reveals what's missing or duplicated. When the input can't be changed, the same \"value as index\" idea becomes sign marking or pointer chasing.",
    "cheat_title": "Cyclic sort at a glance",
    "cheat": {
        "headers": ["Values", "Home of v", "After placing, look for"],
        "rows": [
            ["0…n, one missing", "index v (skip v = n)", "first i with a[i] ≠ i (none → n)"],
            ["1…n, some repeated", "index v − 1", "every i with a[i] ≠ i + 1 → i + 1 is missing"],
            ["1…n, one dup + one missing", "index v − 1", "the slot k with a[k] ≠ k + 1 → [a[k], k + 1]"],
            ["Any integers", "v − 1 if 1 ≤ v ≤ n, else ignore", "first i with a[i] ≠ i + 1 → i + 1"],
        ],
        "note": "Swap while <code>a[home] != a[i]</code>: comparing values, not indices, keeps duplicates from swapping forever. Don't advance i after a swap: the new value at i still needs placing.",
    },
}

PROBLEMS = [MISSING, DISAPPEARED, MISMATCH, FIND_DUPLICATE, FIRST_MISSING]
