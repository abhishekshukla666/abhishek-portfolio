# Topic 06 · Prefix Sum (AlgoMaster AM-600, sub-topic layout, Dec 2026).
import ps_problems as ps, arrays

_PRODUCT = next(p for p in arrays.PROBLEMS if p["id"] == "product-except-self")
_ALL = [ps.RUNNING_SUM, ps.RANGE_SUM, ps.PIVOT_INDEX, _PRODUCT, ps.SUBARRAY_SUM_K, ps.CONTIGUOUS,
        ps.DIVISIBLE_K, ps.CONTINUOUS_SUM, ps.POPULATION, ps.RANGE_ADDITION, ps.CAR_POOLING,
        ps.INCREMENT_SUBMATRICES, ps.RANGE_SUM_2D, ps.MATRIX_BLOCK]
_BY_ID = {p["id"]: p for p in _ALL}

TOPIC = {
    "num": "06",
    "name": "Prefix Sum",
    "slug": "prefixsum",
    "lead": "Precompute running totals once and every range sum becomes a subtraction. Pair prefix sums with a hash map to count subarrays, run them backwards as a difference array for range updates, and extend them to 2D for grids.",
    "subtopics": [
        {"name": "Basic Prefix Sum",
         "spot": "many range sums, or \"everything left / right of i\".",
         "move": "prefix[i] = sum of the first i values (prefix[0] = 0); any range is prefix[r + 1] − prefix[l].",
         "template": """var prefix = [0]
for x in a { prefix.append(prefix.last! + x) }
// sum of a[l...r]
let s = prefix[r + 1] - prefix[l]""",
         "ids": ["running-sum", "range-sum-query", "find-pivot-index", "product-except-self"]},
        {"name": "Prefix Sum + Hash Map",
         "spot": "count or find the longest subarray with a target sum, balance or remainder, negatives allowed.",
         "move": "a subarray is prefix[j] − prefix[i]; keep earlier prefixes in a map (counts or first index) and look up the partner.",
         "template": """var seen = [0: 1]  // prefix → count
var sum = 0, count = 0
for x in a {
    sum += x
    count += seen[sum - k, default: 0]
    seen[sum, default: 0] += 1
}""",
         "ids": ["subarray-sum-equals-k", "contiguous-array", "subarray-sums-divisible-by-k",
                 "continuous-subarray-sum"]},
        {"name": "Difference Array",
         "spot": "many range updates (or intervals adding load), then one read of the result.",
         "move": "+v at the start, −v just past the end; one running sum rebuilds every value.",
         "template": """var diff = [Int](repeating: 0, count: n + 1)
for (l, r, v) in updates {
    diff[l] += v; diff[r + 1] -= v
}
// running sum of diff = final array""",
         "ids": ["max-population-year", "range-addition", "car-pooling", "increment-submatrices"]},
        {"name": "2D Prefix Sum",
         "spot": "rectangle sums in a grid, many times.",
         "move": "P[r+1][c+1] = cell + up + left − diagonal; a rectangle is four lookups (inclusion–exclusion).",
         "template": """P[r + 1][c + 1] = m[r][c] + P[r][c + 1]
                + P[r + 1][c] - P[r][c]
// rect = P[r2+1][c2+1] - P[r1][c2+1]
//      - P[r2+1][c1] + P[r1][c1]""",
         "ids": ["range-sum-query-2d", "matrix-block-sum"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
