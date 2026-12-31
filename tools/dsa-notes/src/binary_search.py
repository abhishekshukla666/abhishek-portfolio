# Topic 08 · Binary Search — recovered. Overview text from the B5 book; problems from the tested part files.
import bs_a, bs_b

TOPIC = {
 "num": "08",
 "name": "Binary Search",
 "slug": "binarysearch",
 "lead": "Whenever one comparison lets you throw away half of what's left, binary search applies: a sorted array, a rotated one, a slope, or a range of possible answers with a yes/no check. Learn two templates, closed [lo, hi] for exact matches and half-open \"first true\", and state the invariant every time.",
 "subtopics": [
  {
   "name": "Standard Binary Search",
   "spot": "a sorted array (or number range) and an exact value, an insert position, or a boundary.",
   "move": "closed [lo, hi] for exact matches; half-open \"first index where the condition is true\" for bounds.",
   "template": "var lo = 0, hi = n  // first true in [lo, hi)\nwhile lo < hi {\n    let mid = lo + (hi - lo) / 2\n    if ok(mid) { hi = mid }\n    else { lo = mid + 1 }\n}\nreturn lo"
  },
  {
   "name": "Modified Binary Search",
   "spot": "not fully sorted, but each step can still prove which side holds the answer: rotated arrays, peaks, mountains.",
   "move": "compare mid with an end (or mid + 1) to find the side that's ordered or rising, and keep only the side that can contain the answer.",
   "template": "while lo < hi {\n    let mid = lo + (hi - lo) / 2\n    if a[mid] > a[hi] { lo = mid + 1 }\n    else { hi = mid }  // min of rotated array\n}"
  },
  {
   "name": "Binary Search on Answer",
   "spot": "\"minimum X such that…\" or \"maximise the minimum\", with a check that only flips once as X grows.",
   "move": "search X in [lowest possible, highest possible]; each step runs a greedy O(n) feasibility check.",
   "template": "var lo = minAnswer, hi = maxAnswer\nwhile lo < hi {\n    let mid = lo + (hi - lo) / 2\n    if feasible(mid) { hi = mid }\n    else { lo = mid + 1 }\n}"
  },
  {
   "name": "Binary Search on Matrix",
   "spot": "a grid with sorted rows (and maybe columns).",
   "move": "rows continue each other → one array via (k / n, k % n); otherwise a staircase from a corner.",
   "template": "let v = matrix[mid / n][mid % n]\n// or staircase from the top-right:\nif v > target { c -= 1 } else { r += 1 }"
  },
  {
   "name": "Binary Search Advanced",
   "spot": "binary search as one step of a bigger idea: weighted random, windows, nearest neighbours, partitions, k-th smallest by counting.",
   "move": "find what's monotone (prefix sums, a window start, a cut, a count ≤ d) and search that.",
   "template": "// k-th smallest by counting\nwhile lo < hi {\n    let mid = lo + (hi - lo) / 2\n    if count(atMost: mid) >= k { hi = mid }\n    else { lo = mid + 1 }\n}"
  }
 ]
}

_GROUPS = [bs_a.STANDARD, bs_a.MODIFIED, bs_b.ON_ANSWER, bs_b.ON_MATRIX, bs_b.ADVANCED]
for _s, _g in zip(TOPIC["subtopics"], _GROUPS):
    _s["ids"] = [p["id"] for p in _g]
PROBLEMS = [p for g in _GROUPS for p in g]
