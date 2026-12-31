# Topic 36 · Advanced Algorithms (AlgoMaster AM-600). 4 problems.
# Logic tested in /home/claude/tests/ads_sweep_ports.py (Python ports vs brute force).

MIN_INTERVAL_QUERY = {
 "id": "minimum-interval-to-include-each-query", "lc": 1851, "title": "Minimum Interval to Include Each Query", "diff": "Hard",
 "tags": ["Line sweep", "Heap", "Offline queries"], "tech": "Sweep queries in order with a heap of open intervals",
 "problem": ["For each query q, return the size (right − left + 1) of the smallest interval that contains q, or −1.",
             "Sort the queries and sweep from left to right. Intervals that have started go into a min-heap by size. Before answering, drop the heap tops that have already ended. Those never matter again, because later queries are even further right."],
 "bullets": ["1 ≤ intervals, queries ≤ 10⁵; 1 ≤ values ≤ 10⁷. Uses <code>Heap&lt;T&gt;</code> from chapter 19."],
 "example": "intervals = [[1,4], [2,4], [3,6], [4,4]], queries = [2, 3, 4, 5] → [3, 3, 1, 4]\nintervals = [[2,3], [2,5], [1,8], [20,25]], queries = [2, 19, 5, 22] → [2, −1, 4, 6]",
 "example_note": "Query 4: [4, 4] has size 1.",
 "approaches": [
  {"title": "Scan every interval per query", "time": "O(n · q)", "space": "O(1) extra",
   "intuition": "for each query, the smallest size among intervals that contain it.",
   "steps": ["Filter intervals with left ≤ q ≤ right.", "Take the minimum size, or −1."],
   "note": "10¹⁰ checks at the limit.",
   "code": """func minInterval(_ intervals: [[Int]], _ queries: [Int]) -> [Int] {
    queries.map { q in
        intervals.filter { $0[0] <= q && q <= $0[1] }
            .map { $0[1] - $0[0] + 1 }
            .min() ?? -1
    }
}"""},
  {"title": "Sorted sweep with a min-heap", "time": "O((n + q) log n)", "space": "O(n + q)",
   "intuition": "visit queries in increasing order. Push every interval whose left end has been reached; pop tops whose right end is before the query; the top is the answer.",
   "steps": ["Sort intervals by left; sort query indices by value.", "Push (size, right) while left ≤ q.", "Pop while top.right &lt; q.", "Top's size, or −1; write it back at the query's original index."],
   "note": "Stale intervals below the top are fine: they are removed once they reach the top.",
   "code": """func minInterval(_ intervals: [[Int]], _ queries: [Int]) -> [Int] {
    let iv = intervals.sorted { $0[0] < $1[0] }
    let order = queries.indices.sorted { queries[$0] < queries[$1] }
    var h = Heap<(Int, Int)> { $0.0 < $1.0 }    // (size, right end)
    var out = [Int](repeating: -1, count: queries.count), i = 0
    for qi in order {
        let q = queries[qi]
        while i < iv.count && iv[i][0] <= q {      // has started
            h.push((iv[i][1] - iv[i][0] + 1, iv[i][1])); i += 1
        }
        while let top = h.top, top.1 < q { h.pop() }  // has ended
        if let top = h.top { out[qi] = top.0 }
    }
    return out
}"""},
 ],
 "dry": {"intro": "first example · approach 2", "headers": ["Query", "Pushed (size, right)", "Popped", "Answer"],
         "rows": [["2", "(4, 4), (3, 4)", "—", "3"], ["3", "(4, 6)", "—", "3"], ["4", "(1, 4)", "—", "1"], ["5", "—", "(1,4), (3,4), (4,4)", "4 ✓"]], "hit": 3, "mono": True},
 "side": [["Scan per query", "O(n·q)", "O(1)", "Tiny input"], ["Sweep + heap", "O((n+q) log n)", "O(n+q)", "Default answer"]],
 "trigger": "For many points, the <b>best interval covering each</b> → sort points, sweep, push started intervals, lazily drop ended ones.",
 "edges": "Query before every interval → −1 · intervals of size 1 · equal queries share the work.",
 "related": "#218 The Skyline Problem · #2251 Number of Flowers in Full Bloom · #2402 Meeting Rooms III",
 "recall": "Sort both; push (size, right) for left ≤ q; pop right &lt; q; answer top size or −1.",
}

SKYLINE = {
 "id": "the-skyline-problem", "lc": 218, "title": "The Skyline Problem", "diff": "Hard",
 "tags": ["Line sweep", "Heap"], "tech": "Sweep x, keep the tallest building still standing",
 "problem": ["Buildings <code>[left, right, height]</code> stand on flat ground. Return the skyline as key points <code>[x, height]</code> where the outline's height changes.",
             "The outline changes only at building edges. Sweep the edges from left to right, keeping a max-heap of buildings that have started. Before reading the height at x, drop tops whose right edge is ≤ x. Emit a point whenever the tallest height differs from the last one emitted."],
 "bullets": ["1 ≤ buildings ≤ 10⁴; 0 ≤ left &lt; right ≤ 2³¹ − 1; 1 ≤ height ≤ 2³¹ − 1.", "Uses <code>Heap&lt;T&gt;</code> from chapter 19."],
 "example": "[[2,9,10], [3,7,15], [5,12,12], [15,20,10], [19,24,8]]\n→ [[2,10], [3,15], [7,12], [12,0], [15,10], [20,8], [24,0]]",
 "example_note": "At 7 the 15-tall building ends and 12 takes over.",
 "approaches": [
  {"title": "Height at every edge coordinate", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each edge x, the height just right of x is the tallest building with left ≤ x &lt; right. Emit it when it changes.",
   "steps": ["Collect and sort all left and right edges.", "For each x: max height of buildings covering [x, x + ε).", "Emit [x, h] if h differs from the last point."],
   "note": "Each edge scans every building.",
   "code": """func getSkyline(_ buildings: [[Int]]) -> [[Int]] {
    let xs = Array(Set(buildings.flatMap { [$0[0], $0[1]] })).sorted()
    var out: [[Int]] = []
    for x in xs {
        let h = buildings.filter { $0[0] <= x && x < $0[1] }
            .map { $0[2] }.max() ?? 0
        if out.last?[1] != h { out.append([x, h]) }
    }
    return out
}"""},
  {"title": "Edge events + max-heap with lazy removal", "time": "O(n log n)", "space": "O(n)",
   "intuition": "starts push (height, right); ends push nothing. At each event, pop every top that has ended (right ≤ x); the top is the current height. Sorting starts by −height makes the tallest start at an x count first.",
   "steps": ["Events: (left, −h, right) for starts, (right, 0, 0) for ends; sort by (x, second).", "Start → push. Then pop tops with right ≤ x.", "Height = top; emit if changed. A ground entry (0, ∞) keeps the heap non-empty."],
   "note": "Lazy removal: an ended building is only dropped when it is on top.",
   "code": """func getSkyline(_ buildings: [[Int]]) -> [[Int]] {
    var events: [(Int, Int, Int)] = []      // (x, -height or 0, right)
    for b in buildings {
        events.append((b[0], -b[2], b[1]))  // start
        events.append((b[1], 0, 0))         // end
    }
    events.sort { ($0.0, $0.1) < ($1.0, $1.1) }
    var h = Heap<(Int, Int)> { $0.0 > $1.0 }    // tallest on top
    h.push((0, Int.max))                        // the ground
    var out: [[Int]] = []
    for (x, negH, right) in events {
        if negH < 0 { h.push((-negH, right)) }
        while let top = h.top, top.1 <= x { h.pop() }  // ended
        let height = h.top!.0
        if out.last?[1] != height { out.append([x, height]) }
    }
    return out
}"""},
 ],
 "dry": {"intro": "the example · approach 2", "headers": ["x", "Event", "Tallest standing", "Emit"],
         "rows": [["2", "start 10", "10", "[2, 10]"], ["3", "start 15", "15", "[3, 15]"], ["5", "start 12", "15", "—"], ["7", "end of 15", "12", "[7, 12]"],
                  ["9", "end of 10", "12", "—"], ["12", "end of 12", "0", "[12, 0]"], ["15 … 24", "…", "10, 8, 0", "[15,10] [20,8] [24,0] ✓"]], "hit": 6, "mono": True},
 "side": [["Height per edge", "O(n²)", "O(n)", "Small input"], ["Events + heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Outline or <b>maximum over overlapping intervals</b> as x moves → sweep edges with a max-heap, lazily removing ended items.",
 "edges": "Buildings touching edge to edge with equal height → no point between · same x for several events · an end exactly where another starts.",
 "related": "#699 Falling Squares · #850 Rectangle Area II · #1851 Minimum Interval to Include Each Query",
 "recall": "Events (l, −h, r) and (r, 0, 0) sorted; push starts; pop tops with r ≤ x; emit top height if it changed.",
}

RECTANGLE_AREA_II = {
 "id": "rectangle-area-ii", "lc": 850, "title": "Rectangle Area II", "diff": "Hard",
 "tags": ["Line sweep", "Coordinate compression"], "tech": "Sweep x; covered y length times strip width",
 "problem": ["Return the total area covered by a set of axis-aligned rectangles (overlaps counted once), modulo 10⁹ + 7.",
             "Between two consecutive x edges, the set of rectangles crossing the strip doesn't change. The strip's area is its width times the total length of the union of those rectangles' y intervals. Sweep x events and merge the active y intervals at each step."],
 "bullets": ["1 ≤ rectangles ≤ 200; 0 ≤ coordinates ≤ 10⁹."],
 "example": "[[0,0,2,2], [1,0,2,3], [1,0,3,1]] → 6\n[[0,0,1000000000,1000000000]] → 49",
 "example_note": "Second: 10¹⁸ mod 10⁹ + 7 = 49.",
 "approaches": [
  {"title": "Compressed grid", "time": "O(n³)", "space": "O(n²)",
   "intuition": "the distinct x and y edges cut the plane into at most (2n)² cells. Mark every cell covered by some rectangle and add up their real areas.",
   "steps": ["Sort unique xs and ys; index them.", "Mark cells [xi(x1), xi(x2)) × [yi(y1), yi(y2)).", "Sum width · height of marked cells."],
   "note": "400 × 400 cells × 200 rectangles: fine here.",
   "code": """func rectangleArea(_ rectangles: [[Int]]) -> Int {
    let xs = Array(Set(rectangles.flatMap { [$0[0], $0[2]] })).sorted()
    let ys = Array(Set(rectangles.flatMap { [$0[1], $0[3]] })).sorted()
    var xi: [Int: Int] = [:], yi: [Int: Int] = [:]
    for (i, x) in xs.enumerated() { xi[x] = i }
    for (i, y) in ys.enumerated() { yi[y] = i }
    let row = [Bool](repeating: false, count: ys.count)
    var grid = [[Bool]](repeating: row, count: xs.count)
    for r in rectangles {
        for i in xi[r[0]]!..<xi[r[2]]! {
            for j in yi[r[1]]!..<yi[r[3]]! { grid[i][j] = true }
        }
    }
    var area = 0
    for i in 0..<(xs.count - 1) {
        for j in 0..<(ys.count - 1) where grid[i][j] {
            area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
        }
    }
    return area % 1_000_000_007
}"""},
  {"title": "Sweep x, merge active y intervals", "time": "O(n² log n)", "space": "O(n)",
   "intuition": "events at x1 (open) and x2 (close). Before applying each event, the strip from the previous x has a fixed active set: merge its sorted y intervals to get the covered length.",
   "steps": ["Sort events by x.", "covered = length of the union of active y intervals.", "area += covered · (x − prevX); then open or close the interval."],
   "note": "A segment tree over y makes each step O(log n); not needed for 200 rectangles.",
   "code": """func rectangleArea(_ rectangles: [[Int]]) -> Int {
    var events: [(x: Int, open: Bool, y1: Int, y2: Int)] = []
    for r in rectangles {
        events.append((r[0], true, r[1], r[3]))
        events.append((r[2], false, r[1], r[3]))
    }
    events.sort { $0.x < $1.x }
    var active: [(Int, Int)] = [], area = 0
    var prevX = events[0].x
    for e in events {
        var covered = 0, top = Int.min    // union of active y ranges
        for (y1, y2) in active.sorted(by: { $0.0 < $1.0 }) {
            let start = max(y1, top)
            if y2 > start { covered += y2 - start }
            top = max(top, y2)
        }
        area += covered * (e.x - prevX)   // strip [prevX, e.x)
        prevX = e.x
        if e.open {
            active.append((e.y1, e.y2))
        } else if let k = active.firstIndex(where: { $0 == (e.y1, e.y2) }) {
            active.remove(at: k)
        }
    }
    return area % 1_000_000_007
}"""},
 ],
 "dry": {"intro": "[[0,0,2,2], [1,0,2,3], [1,0,3,1]] · approach 2", "headers": ["Strip", "Active y ranges", "Covered", "Area"],
         "rows": [["[0, 1)", "[0, 2)", "2", "2"], ["[1, 2)", "[0, 2), [0, 3), [0, 1)", "3", "5"], ["[2, 3)", "[0, 1)", "1", "6 ✓"]], "hit": 2, "mono": True},
 "side": [["Compressed grid", "O(n³)", "O(n²)", "Easy to trust"], ["Sweep + merge", "O(n² log n)", "O(n)", "Default answer"]],
 "trigger": "<b>Area of a union</b> of rectangles → sweep one axis; per strip, the union length on the other axis.",
 "edges": "Zero-width rectangles add nothing · huge coordinates: 64-bit products, mod at the end · fully nested rectangles.",
 "related": "#223 Rectangle Area · #218 The Skyline Problem · #391 Perfect Rectangle",
 "recall": "Events at x1/x2; before each, area += unionLength(active y) · (x − prevX); then open/close.",
}

PERFECT_RECTANGLE = {
 "id": "perfect-rectangle", "lc": 391, "title": "Perfect Rectangle", "diff": "Hard",
 "tags": ["Geometry", "Hash set", "Counting"], "tech": "Area matches and only 4 corners appear an odd number of times",
 "problem": ["Do the given rectangles together form one exact rectangle, with no gaps and no overlaps?",
             "Two checks are enough. The total area must equal the bounding box's area. And in an exact tiling, every inner corner point is shared by an even number of rectangles (2 or 4); only the four outer corners appear an odd number of times (once). Toggle each corner in a set; the four outer corners must be all that is left."],
 "bullets": ["1 ≤ rectangles ≤ 2 · 10⁴; −10⁵ ≤ coordinates ≤ 10⁵."],
 "example": "[[1,1,3,3], [3,1,4,2], [3,2,4,4], [1,3,2,4], [2,3,3,4]] → true\n[[1,1,2,3], [1,3,2,4], [3,1,4,2], [3,2,4,4]] → false",
 "example_note": "Second: a gap between x = 2 and x = 3.",
 "approaches": [
  {"title": "Area check + no two rectangles overlap", "time": "O(n²)", "space": "O(1)",
   "intuition": "if the areas add up to the bounding box and no pair overlaps, the rectangles must fill it exactly.",
   "steps": ["Bounding box from min and max corners.", "Sum of areas == box area?", "Every pair: overlap if max(lefts) &lt; min(rights) and max(bottoms) &lt; min(tops)."],
   "note": "4 · 10⁸ pairs at the limit.",
   "code": """func isRectangleCover(_ rectangles: [[Int]]) -> Bool {
    let x1 = rectangles.map { $0[0] }.min()!
    let y1 = rectangles.map { $0[1] }.min()!
    let x2 = rectangles.map { $0[2] }.max()!
    let y2 = rectangles.map { $0[3] }.max()!
    let area = rectangles.reduce(0) {
        $0 + ($1[2] - $1[0]) * ($1[3] - $1[1])
    }
    if area != (x2 - x1) * (y2 - y1) { return false }
    for i in rectangles.indices {
        for j in (i + 1)..<rectangles.count {
            let a = rectangles[i], b = rectangles[j]
            if max(a[0], b[0]) < min(a[2], b[2]),
               max(a[1], b[1]) < min(a[3], b[3]) { return false }
        }
    }
    return true
}"""},
  {"title": "Corner parity + area", "time": "O(n)", "space": "O(n)",
   "intuition": "toggle each rectangle's four corners in a set (insert if absent, remove if present). An exact cover leaves exactly the bounding box's four corners, and the areas add up.",
   "steps": ["Track the bounding box and the area sum.", "Toggle all four corners of each rectangle.", "Area equal and the set equals the four outer corners."],
   "note": "Either check alone can be fooled; together they can't.",
   "why": "<b>Why both checks?</b> Overlaps can hide from the corner test when corners cancel in pairs, but then the area sum is too big. Gaps keep the area the same only if something overlaps elsewhere, which leaves odd corners.",
   "code": """func isRectangleCover(_ rectangles: [[Int]]) -> Bool {
    var corners = Set<[Int]>(), area = 0
    var x1 = Int.max, y1 = Int.max, x2 = Int.min, y2 = Int.min
    for r in rectangles {
        x1 = min(x1, r[0]); y1 = min(y1, r[1])
        x2 = max(x2, r[2]); y2 = max(y2, r[3])
        area += (r[2] - r[0]) * (r[3] - r[1])
        for p in [[r[0], r[1]], [r[0], r[3]], [r[2], r[1]], [r[2], r[3]]] {
            if corners.remove(p) == nil { corners.insert(p) }  // toggle
        }
    }
    let outer: Set<[Int]> = [[x1, y1], [x1, y2], [x2, y1], [x2, y2]]
    return area == (x2 - x1) * (y2 - y1) && corners == outer
}"""},
 ],
 "dry": {"intro": "first example · approach 2", "headers": ["Check", "Value", "Result"],
         "rows": [["Bounding box", "(1, 1) to (4, 4)", "area 9"], ["Sum of areas", "4 + 1 + 2 + 1 + 1", "9 ✓"], ["Corners left after toggling", "(1,1) (1,4) (4,1) (4,4)", "= outer corners ✓"], ["answer", "—", "true ✓"]], "hit": 3},
 "side": [["Area + pairwise overlap", "O(n²)", "O(1)", "Few rectangles"], ["Corner parity + area", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Do pieces <b>tile a rectangle exactly</b> → area sum equals the box, and corner points cancel in pairs except the four outer ones.",
 "edges": "A single rectangle → true · duplicated rectangle → corners cancel but area is too big · touching edges are fine.",
 "related": "#850 Rectangle Area II · #223 Rectangle Area · #836 Rectangle Overlap",
 "recall": "Area sum == box area and the toggled corner set == the 4 outer corners.",
}

TOPIC = {
 "num": "36", "name": "Advanced Algorithms", "slug": "advancedalgo",
 "lead": "A <b>line sweep</b> moves a vertical line across the plane and only stops at events: interval starts, ends, edges or queries. Between events nothing changes, so the work per stop is small. Pair the sweep with a heap (current best), a merged list of active ranges (lengths), or a counting trick (corners).",
 "subtopics": [
  {"name": "Line Sweep", "spot": "intervals, buildings or rectangles on a line or plane; the answer changes only at their edges.",
   "move": "turn edges into sorted events; keep the active set in a heap or list; read the answer between or at events.",
   "template": "events.sort { $0.x < $1.x }\nfor e in events {\n    answer += measure(active) * (e.x - prevX)\n    prevX = e.x\n    if e.isStart { active.insert(e) }\n    else { active.remove(e) }\n}",
   "ids": ["minimum-interval-to-include-each-query", "the-skyline-problem", "rectangle-area-ii", "perfect-rectangle"]},
 ],
}

_ALL = [MIN_INTERVAL_QUERY, SKYLINE, RECTANGLE_AREA_II, PERFECT_RECTANGLE]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
