# Topic 05 · Sliding Window (AlgoMaster AM-600, sub-topic layout, Dec 2026).
import sw_fixed, sw_longest, sw_short_count, twopointers

_FIXED_BOUNDS = next(p for p in twopointers.PROBLEMS if p["id"] == "fixed-bounds")
_ALL = sw_fixed.PROBLEMS + sw_longest.PROBLEMS + sw_short_count.SHORTEST + sw_short_count.COUNTING + [_FIXED_BOUNDS]
_BY_ID = {p["id"]: p for p in _ALL}

TOPIC = {
    "num": "05",
    "name": "Sliding Window",
    "slug": "slidingwindow",
    "lead": "A window [l, r] moves right through the data, updating a small summary (sum, counts, distinct values) in O(1) per step instead of recomputing it. Four shapes: fixed size, longest valid, shortest valid, and counting subarrays.",
    "subtopics": [
        {"name": "Fixed Size Window",
         "spot": "the window length k is given.",
         "move": "add the element entering at i, remove the one leaving at i − k, and read the answer once i ≥ k − 1.",
         "template": """for i in a.indices {
    sum += a[i]                // enters
    if i >= k { sum -= a[i - k] }  // leaves
    if i >= k - 1 { best = max(best, sum) }
}""",
         "ids": ["max-average-subarray", "max-vowels", "max-sum-distinct-subarrays", "find-all-anagrams",
                 "permutation-in-string", "max-points-cards", "substring-concatenation"]},
        {"name": "Variable Size (Longest Window)",
         "spot": "the longest subarray or substring meeting a rule that stays true when the window shrinks.",
         "move": "grow r every step; while the rule is broken, move l; then record the size.",
         "template": """var l = 0
for r in a.indices {
    add(a[r])
    while !valid() { remove(a[l]); l += 1 }
    best = max(best, r - l + 1)
}""",
         "ids": ["longest-substring-no-repeat", "longest-repeating-replacement", "max-consecutive-ones-iii",
                 "fruit-into-baskets", "at-most-two-distinct", "at-most-k-distinct", "frequency-most-frequent",
                 "at-least-k-repeating"]},
        {"name": "Variable Size (Shortest Window)",
         "spot": "the shortest window meeting a rule that stays true when the window grows.",
         "move": "grow r until valid; then, while still valid, record and shrink from l.",
         "template": """var l = 0
for r in a.indices {
    add(a[r])
    while valid() {
        best = min(best, r - l + 1)
        remove(a[l]); l += 1
    }
}""",
         "ids": ["min-size-subarray-sum", "minimum-window-substring", "minimum-window-subsequence"]},
        {"name": "Counting Subarrays",
         "spot": "count subarrays meeting a condition; \"exactly k\" is hard, \"at most k\" is easy.",
         "move": "the longest valid window ending at r adds r − l + 1 subarrays; exactly(k) = atMost(k) − atMost(k − 1).",
         "template": """for r in a.indices {
    add(a[r])
    while broken() { remove(a[l]); l += 1 }
    count += r - l + 1  // windows ending at r
}""",
         "ids": ["subarray-product-less-than-k", "count-nice-subarrays", "subarrays-k-different", "fixed-bounds"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
