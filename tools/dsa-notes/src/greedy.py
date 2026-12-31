# Topic 21 · Greedy (AlgoMaster AM-600, sub-topic layout). 16 problems.
# Logic tested in /home/claude/tests/greedy_ports.py (Python ports vs brute force).

ASSIGN_COOKIES = {
 "id": "assign-cookies", "lc": 455, "title": "Assign Cookies", "diff": "Easy",
 "tags": ["Sorting", "Two pointers"], "tech": "Smallest cookie that satisfies the least greedy child",
 "problem": ["Child i is content with a cookie of size at least <code>g[i]</code>; each child gets at most one cookie. Return the most children that can be made content.",
             "Sort both lists. The least greedy child is the easiest to please, and the smallest cookie that pleases them is the one we lose least by spending. Walking cookies in order, give each to the next child if it is big enough."],
 "bullets": ["1 ≤ g.length ≤ 3 · 10⁴; 0 ≤ s.length ≤ 3 · 10⁴; values up to 2³¹ − 1."],
 "example": "g = [1, 2, 3], s = [1, 1] → 1\ng = [1, 2], s = [1, 2, 3] → 2",
 "example_note": "Two cookies of size 1 can only please the child with greed 1.",
 "approaches": [
  {"title": "For each child, take the smallest cookie that fits", "time": "O(n · m)", "space": "O(m)",
   "intuition": "go through children from least greedy, and remove the first sorted cookie that is big enough.",
   "steps": ["Sort cookies and children.", "For each child: <code>firstIndex</code> of a cookie ≥ greed; remove it and count."],
   "note": "Correct, but each search and removal is linear.",
   "code": """func findContentChildren(_ g: [Int], _ s: [Int]) -> Int {
    var cookies = s.sorted(), count = 0
    for greed in g.sorted() {
        if let i = cookies.firstIndex(where: { $0 >= greed }) {
            cookies.remove(at: i)
            count += 1
        }
    }
    return count
}"""},
  {"title": "Sort both, two pointers", "time": "O(n log n + m log m)", "space": "O(n + m) for the sorted copies",
   "intuition": "walk cookies from small to large. If the current cookie pleases the current child, both move on; if not, that cookie is too small for every remaining child, so skip it.",
   "steps": ["Sort g and s.", "For each cookie: if <code>cookie ≥ g[child]</code>, child += 1.", "Return child."],
   "note": "Each cookie and child is looked at once after sorting.",
   "why": "<b>Why is this optimal?</b> Swapping any assignment to give the smallest sufficient cookie to the least greedy child never lowers the count.",
   "code": """func findContentChildren(_ g: [Int], _ s: [Int]) -> Int {
    let g = g.sorted(), s = s.sorted()
    var child = 0
    for cookie in s where child < g.count && cookie >= g[child] {
        child += 1                      // this cookie pleases them
    }
    return child
}"""},
 ],
 "dry": {"intro": "g = [1, 2], s = [1, 2, 3] · approach 2", "headers": ["Cookie", "Child needs", "Fits?", "child"],
         "rows": [["1", "1", "yes", "1"], ["2", "2", "yes", "2"], ["3", "—", "no child left", "2 ✓"]], "hit": 2},
 "side": [["Search per child", "O(n·m)", "O(m)", "Tiny input"], ["Sort + two pointers", "O(n log n)", "O(n + m)", "Default answer"]],
 "trigger": "Match items to requirements, <b>one each</b>, to maximise matches → sort both, pair the smallest sufficient item with the smallest need.",
 "edges": "No cookies → 0 · all cookies too small → 0 · more cookies than children → at most n.",
 "related": "#881 Boats to Save People · #826 Most Profit Assigning Work · #2410 Maximum Matching of Players With Trainers",
 "recall": "Sort both; for each cookie, if it covers g[child], child += 1.",
}

APPLE_BOXES = {
 "id": "apple-redistribution-into-boxes", "lc": 3074, "title": "Apple Redistribution into Boxes", "diff": "Easy",
 "tags": ["Sorting", "Counting"], "tech": "Largest boxes first",
 "problem": ["Packs hold <code>apple[i]</code> apples and boxes hold up to <code>capacity[j]</code>. Apples from one pack may go into different boxes. Return the fewest boxes that hold all the apples.",
             "Only the total number of apples matters, since packs can be split. To use the fewest boxes, take the biggest ones until their capacity covers the total."],
 "bullets": ["1 ≤ n, m ≤ 50; 1 ≤ apple[i], capacity[i] ≤ 50.", "The input always has enough capacity."],
 "example": "apple = [1, 3, 2], capacity = [4, 3, 1, 5, 2] → 2\napple = [5, 5, 5], capacity = [2, 4, 2, 7] → 4",
 "example_note": "Total 6: boxes 5 and 4 are enough.",
 "approaches": [
  {"title": "Sort capacities descending", "time": "O(m log m)", "space": "O(m)",
   "intuition": "subtract the largest capacities from the total until nothing is left.",
   "steps": ["need = total apples.", "For c in capacities, largest first: stop if need ≤ 0, else need −= c and count."],
   "note": "The obvious greedy; already fast enough.",
   "code": """func minimumBoxes(_ apple: [Int], _ capacity: [Int]) -> Int {
    var need = apple.reduce(0, +), used = 0
    for c in capacity.sorted(by: >) {
        if need <= 0 { break }
        need -= c
        used += 1
    }
    return used
}"""},
  {"title": "Count capacities, take from 50 down", "time": "O(m + 50)", "space": "O(51)",
   "intuition": "capacities are at most 50, so count how many boxes have each size and take them from the top, with no sort.",
   "steps": ["<code>count[c]</code> boxes of size c.", "From c = 50 down: take boxes while any are left and need &gt; 0."],
   "note": "Counting sort in place of a comparison sort.",
   "code": """func minimumBoxes(_ apple: [Int], _ capacity: [Int]) -> Int {
    var count = [Int](repeating: 0, count: 51)
    for c in capacity { count[c] += 1 }
    var need = apple.reduce(0, +), used = 0
    for c in stride(from: 50, through: 1, by: -1) {
        while count[c] > 0 && need > 0 {
            need -= c; count[c] -= 1; used += 1
        }
    }
    return used
}"""},
 ],
 "dry": {"intro": "total 6, capacity [4, 3, 1, 5, 2] · approach 1", "headers": ["Box", "need after", "used"],
         "rows": [["5", "1", "1"], ["4", "−3", "2"], ["(stop)", "≤ 0", "2 ✓"]], "hit": 2},
 "side": [["Sort descending", "O(m log m)", "O(m)", "Default answer"], ["Counting", "O(m + 50)", "O(51)", "Small value range"]],
 "trigger": "Fewest containers to reach a total when contents can be split → take the <b>largest first</b>.",
 "edges": "One box already big enough → 1 · every box needed → m.",
 "related": "#1710 Maximum Units on a Truck · #455 Assign Cookies · #2279 Maximum Bags With Full Capacity of Rocks",
 "recall": "need = sum(apple); subtract capacities largest first; count until need ≤ 0.",
}

MOST_PROFIT_WORK = {
 "id": "most-profit-assigning-work", "lc": 826, "title": "Most Profit Assigning Work", "diff": "Medium",
 "tags": ["Sorting", "Two pointers", "Prefix max"], "tech": "Best profit among jobs I can do, as ability grows",
 "problem": ["Job i has <code>difficulty[i]</code> and <code>profit[i]</code>. Each worker can do one job with difficulty at most their ability; jobs can be done many times. Return the most total profit.",
             "Each worker independently takes the most profitable job they can do. So the question per worker is \"best profit among jobs with difficulty ≤ ability\". That best value only grows as ability grows: sort both and sweep once."],
 "bullets": ["1 ≤ n, m ≤ 10⁴; 1 ≤ difficulty, profit, ability ≤ 10⁵."],
 "example": "difficulty = [2, 4, 6, 8, 10], profit = [10, 20, 30, 40, 50]\nworker = [4, 5, 6, 7] → 100",
 "example_note": "Workers earn 20, 20, 30, 30.",
 "approaches": [
  {"title": "Scan every job per worker", "time": "O(n · m)", "space": "O(1)",
   "intuition": "for each worker, the maximum profit over jobs they are able to do.",
   "steps": ["For each worker: max profit with difficulty ≤ ability (0 if none).", "Sum them."],
   "note": "10⁸ checks at the limit.",
   "code": """func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    var total = 0
    for w in worker {
        var best = 0
        for j in difficulty.indices where difficulty[j] <= w {
            best = max(best, profit[j])
        }
        total += best
    }
    return total
}"""},
  {"title": "Best profit per difficulty, prefix maximum", "time": "O(n + m + D)", "space": "O(D)", "tier": "Better",
   "intuition": "<code>best[d]</code> = most profit for a job of difficulty exactly d; a running maximum turns it into \"at most d\".",
   "steps": ["D = largest difficulty or ability.", "best[d] = max profit at difficulty d; then best[d] = max(best[d], best[d − 1]).", "Sum best[ability]."],
   "note": "Trades sorting for an array of size 10⁵.",
   "code": """func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    let D = max(difficulty.max()!, worker.max()!)
    var best = [Int](repeating: 0, count: D + 1)
    for (d, p) in zip(difficulty, profit) { best[d] = max(best[d], p) }
    for d in stride(from: 1, through: D, by: 1) {
        best[d] = max(best[d], best[d - 1])   // at most d
    }
    return worker.reduce(0) { $0 + best[$1] }
}"""},
  {"title": "Sort jobs and workers, one sweep", "time": "O(n log n + m log m)", "space": "O(n)", "tier": "Optimal",
   "intuition": "visit workers from weakest to strongest. Each new worker unlocks the jobs up to their ability; keep the best profit unlocked so far.",
   "steps": ["Sort jobs by difficulty, workers by ability.", "Pointer i over jobs: while jobs[i].difficulty ≤ ability, update best.", "Add best for this worker."],
   "note": "Independent of the value range.",
   "code": """func maxProfitAssignment(_ difficulty: [Int], _ profit: [Int],
                         _ worker: [Int]) -> Int {
    let jobs = zip(difficulty, profit).sorted { $0.0 < $1.0 }
    var i = 0, best = 0, total = 0
    for w in worker.sorted() {
        while i < jobs.count && jobs[i].0 <= w {
            best = max(best, jobs[i].1); i += 1
        }
        total += best                   // best job this worker can do
    }
    return total
}"""},
 ],
 "dry": {"intro": "jobs (2,10) (4,20) (6,30) (8,40) (10,50) · workers [4, 5, 6, 7] · approach 3", "headers": ["Worker", "Jobs unlocked", "best", "total"],
         "rows": [["4", "d 2, 4", "20", "20"], ["5", "—", "20", "40"], ["6", "d 6", "30", "70"], ["7", "—", "30", "100 ✓"]], "hit": 3},
 "side": [["Scan per worker", "O(n·m)", "O(1)", "Tiny input"], ["Prefix max", "O(n + m + D)", "O(D)", "Small values"], ["Sort + sweep", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Each person takes the <b>best option under their limit</b> → sort options and people, sweep with a running maximum.",
 "edges": "A worker weaker than every job → 0 · a harder job can pay less than an easier one (that's why it's a running max).",
 "related": "#455 Assign Cookies · #2070 Most Beautiful Item for Each Query · #1847 Closest Room",
 "recall": "Sort jobs and workers; unlock jobs ≤ ability, keep the best profit, add it per worker.",
}

QUEUE_RECONSTRUCTION = {
 "id": "queue-reconstruction-by-height", "lc": 406, "title": "Queue Reconstruction by Height", "diff": "Medium",
 "tags": ["Sorting", "Greedy insertion"], "tech": "Tallest first, insert at index k",
 "problem": ["<code>people[i] = [h, k]</code>: a person of height h with exactly k people of height ≥ h in front. Rebuild the queue.",
             "Shorter people are invisible to taller ones. So place the tallest first: their k is exact among the people already placed. Every shorter person inserted later at their own index k doesn't change anyone's count."],
 "bullets": ["1 ≤ n ≤ 2000; 0 ≤ h ≤ 10⁶; a valid queue exists."],
 "example": "[[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]\n→ [[5,0], [7,0], [5,2], [6,1], [4,4], [7,1]]",
 "example_note": "[6,1]: only [7,0] in front is at least 6 tall.",
 "approaches": [
  {"title": "Shortest first, fill the k-th empty slot", "time": "O(n²)", "space": "O(n)", "tier": "Slots",
   "intuition": "the shortest person sees everyone else as taller or equal. Leaving exactly k empty slots in front of them reserves room for those people.",
   "steps": ["Sort by height ascending; equal heights: larger k first.", "For each person, skip k empty slots and take the next empty one."],
   "note": "Equal heights with larger k go first so they don't steal slots the smaller k needs.",
   "code": """func reconstructQueue(_ people: [[Int]]) -> [[Int]] {
    let order = people.sorted {            // short first, big k first
        $0[0] != $1[0] ? $0[0] < $1[0] : $0[1] > $1[1]
    }
    var out = [[Int]?](repeating: nil, count: people.count)
    for p in order {
        var skip = p[1]                     // leave k empty slots
        for i in out.indices where out[i] == nil {
            if skip == 0 { out[i] = p; break }
            skip -= 1
        }
    }
    return out.map { $0! }
}"""},
  {"title": "Tallest first, insert at index k", "time": "O(n²)", "space": "O(n)", "tier": "Optimal",
   "intuition": "everyone already placed is at least as tall, so inserting at index k gives exactly k taller people in front. Shorter people added later never count for anyone placed before.",
   "steps": ["Sort by height descending; equal heights: smaller k first.", "Insert each person at index k."],
   "note": "Two lines of logic. An order-statistics tree makes it O(n log n), rarely worth it.",
   "code": """func reconstructQueue(_ people: [[Int]]) -> [[Int]] {
    let order = people.sorted {            // tall first, small k first
        $0[0] != $1[0] ? $0[0] > $1[0] : $0[1] < $1[1]
    }
    var out: [[Int]] = []
    for p in order { out.insert(p, at: p[1]) }
    return out
}"""},
 ],
 "dry": {"intro": "sorted: [7,0] [7,1] [6,1] [5,0] [5,2] [4,4] · approach 2", "headers": ["Insert", "At", "Queue"],
         "rows": [["[7,0]", "0", "[7,0]"], ["[7,1]", "1", "[7,0] [7,1]"], ["[6,1]", "1", "[7,0] [6,1] [7,1]"], ["[5,0]", "0", "[5,0] [7,0] [6,1] [7,1]"],
                  ["[5,2]", "2", "[5,0] [7,0] [5,2] [6,1] [7,1]"], ["[4,4]", "4", "[5,0] [7,0] [5,2] [6,1] [4,4] [7,1] ✓"]], "hit": 5, "mono": True},
 "side": [["Shortest, empty slots", "O(n²)", "O(n)", "Same idea, mirrored"], ["Tallest, insert at k", "O(n²)", "O(n)", "Default answer"]],
 "trigger": "Each item states how many <b>bigger</b> items are before it → place the biggest first; smaller ones never disturb them.",
 "edges": "All the same height → order by k · a single person · equal heights must be ordered by k.",
 "related": "#315 Count of Smaller Numbers After Self · #1996 The Number of Weak Characters in the Game · #2179 Count Good Triplets in an Array",
 "recall": "Sort (h desc, k asc); insert each at index k.",
}

JUMP_GAME = {
 "id": "jump-game", "lc": 55, "title": "Jump Game", "diff": "Medium",
 "tags": ["Greedy", "Reachability"], "tech": "Track the farthest reachable index",
 "problem": ["From index i you may jump up to <code>nums[i]</code> steps forward. Starting at 0, can you reach the last index?",
             "The reachable indices always form a prefix 0…far: if you can reach far, you can reach everything before it. So keep only far. If the scan ever reaches an index beyond far, you are stuck."],
 "bullets": ["1 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 10⁵."],
 "example": "[2, 3, 1, 1, 4] → true\n[3, 2, 1, 0, 4] → false",
 "example_note": "Second: every path lands on the 0 at index 3.",
 "approaches": [
  {"title": "Mark reachable indices", "time": "O(n · max jump)", "space": "O(n)",
   "intuition": "from every reachable index, mark all the indices it can jump to.",
   "steps": ["ok[0] = true.", "For each reachable i, mark i + 1 … i + nums[i].", "Return ok[n − 1]."],
   "note": "Revisits the same indices many times.",
   "code": """func canJump(_ nums: [Int]) -> Bool {
    let n = nums.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    for i in 0..<n where ok[i] {
        let end = min(i + nums[i], n - 1)
        if i < end {
            for j in (i + 1)...end { ok[j] = true }
        }
    }
    return ok[n - 1]
}"""},
  {"title": "Move the goal backwards", "time": "O(n)", "space": "O(1)", "tier": "Better",
   "intuition": "start with the goal at the end. Any index that can jump to the goal becomes the new goal. At the end, ask whether the goal moved to 0.",
   "steps": ["goal = n − 1.", "For i from n − 2 down: if i + nums[i] ≥ goal, goal = i.", "Return goal == 0."],
   "note": "Same answer, read from the other end.",
   "code": """func canJump(_ nums: [Int]) -> Bool {
    var goal = nums.count - 1
    for i in stride(from: nums.count - 2, through: 0, by: -1)
    where i + nums[i] >= goal {
        goal = i                        // i can reach the goal
    }
    return goal == 0
}"""},
  {"title": "Farthest reach, forward", "time": "O(n)", "space": "O(1)",
   "intuition": "walk forward keeping the farthest index reachable so far. An index beyond it can't be reached, and neither can anything after.",
   "steps": ["far = 0.", "For each i: if i &gt; far, return false; far = max(far, i + nums[i]).", "Return true."],
   "note": "Can also stop early once far ≥ n − 1.",
   "code": """func canJump(_ nums: [Int]) -> Bool {
    var far = 0
    for i in nums.indices {
        if i > far { return false }     // stuck before i
        far = max(far, i + nums[i])
    }
    return true
}"""},
 ],
 "dry": {"intro": "[3, 2, 1, 0, 4] · approach 3", "headers": ["i", "nums[i]", "i > far?", "far"],
         "rows": [["0", "3", "no", "3"], ["1", "2", "no", "3"], ["2", "1", "no", "3"], ["3", "0", "no", "3"], ["4", "4", "4 > 3 yes", "false ✓"]], "hit": 4},
 "side": [["Mark reachable", "O(n·k)", "O(n)", "Small jumps"], ["Goal backwards", "O(n)", "O(1)", "Also natural"], ["Farthest forward", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Can you reach the end?\" with jump lengths → reachable set is a prefix; track only <b>the farthest index</b>.",
 "edges": "Single element → true · nums[0] = 0 with n &gt; 1 → false · zeros you can jump over are harmless.",
 "related": "#45 Jump Game II · #1306 Jump Game III · #1871 Jump Game VII",
 "recall": "far = 0; for i: if i &gt; far return false; far = max(far, i + nums[i]).",
}

JUMP_GAME_II = {
 "id": "jump-game-ii", "lc": 45, "title": "Jump Game II", "diff": "Medium",
 "tags": ["Greedy", "BFS levels"], "tech": "One jump = one BFS level of indices",
 "problem": ["Same jumps as Jump Game, and the end is always reachable. Return the minimum number of jumps to reach the last index.",
             "Think in BFS levels: the indices reachable with 0 jumps are [0, 0]; with one more jump, everything up to the farthest point reached from that range. Each level is a contiguous range, so a single scan counts the levels."],
 "bullets": ["1 ≤ n ≤ 10⁴; 0 ≤ nums[i] ≤ 1000; the last index is reachable."],
 "example": "[2, 3, 1, 1, 4] → 2\n[2, 3, 0, 1, 4] → 2",
 "example_note": "0 → 1 → 4.",
 "approaches": [
  {"title": "DP: fewest jumps to each index", "time": "O(n · max jump)", "space": "O(n)",
   "intuition": "dp[j] = fewest jumps to reach j. From each i, every j within range can be reached with dp[i] + 1.",
   "steps": ["dp[0] = 0, others ∞.", "For each i, relax i + 1 … i + nums[i].", "Return dp[n − 1]."],
   "note": "Correct, but repeats work across overlapping ranges.",
   "code": """func jump(_ nums: [Int]) -> Int {
    let n = nums.count
    var dp = [Int](repeating: Int.max, count: n)
    dp[0] = 0
    for i in 0..<n where dp[i] != Int.max {
        let end = min(i + nums[i], n - 1)
        if i < end {
            for j in (i + 1)...end { dp[j] = min(dp[j], dp[i] + 1) }
        }
    }
    return dp[n - 1]
}"""},
  {"title": "Greedy BFS levels", "time": "O(n)", "space": "O(1)",
   "intuition": "<code>end</code> is the last index reachable with the current number of jumps; <code>far</code> is how far one more jump can go. Passing <code>end</code> means one more jump is needed.",
   "steps": ["jumps = 0, end = 0, far = 0.", "For i in 0 ..&lt; n − 1: far = max(far, i + nums[i]).", "If i == end: jumps += 1, end = far."],
   "note": "Stop the loop before the last index, or an extra jump is counted when end lands exactly on it.",
   "code": """func jump(_ nums: [Int]) -> Int {
    var jumps = 0, end = 0, far = 0
    for i in 0..<(nums.count - 1) {
        far = max(far, i + nums[i])
        if i == end {                   // this level is used up
            jumps += 1
            end = far
        }
    }
    return jumps
}"""},
 ],
 "dry": {"intro": "[2, 3, 1, 1, 4] · approach 2", "headers": ["i", "far", "i == end?", "jumps / end"],
         "rows": [["0", "2", "yes", "1 / 2"], ["1", "4", "no", "1 / 2"], ["2", "4", "yes", "2 / 4"], ["3", "4", "no", "2 ✓"]], "hit": 3},
 "side": [["DP", "O(n·k)", "O(n)", "Small jumps"], ["BFS levels", "O(n)", "O(1)", "Default answer"]],
 "trigger": "<b>Fewest jumps</b> with jump lengths → BFS where each level is a contiguous range; track end and far.",
 "edges": "n = 1 → 0 jumps · big first jump → 1 · loop must stop at n − 2.",
 "related": "#55 Jump Game · #1306 Jump Game III · #1326 Minimum Number of Taps to Open to Water a Garden",
 "recall": "for i &lt; n − 1: far = max(far, i + nums[i]); if i == end { jumps += 1; end = far }.",
}

JUMP_GAME_VII = {
 "id": "jump-game-vii", "lc": 1871, "title": "Jump Game VII", "diff": "Medium",
 "tags": ["Sliding window", "Prefix count", "BFS"], "tech": "Count reachable indices in a sliding window",
 "problem": ["<code>s</code> is a binary string with s[0] = '0'. From i you may jump to j if <code>i + minJump ≤ j ≤ i + maxJump</code> and s[j] = '0'. Can you reach the last index?",
             "Index i is reachable if s[i] = '0' and at least one reachable index lies in the window [i − maxJump, i − minJump]. That window slides right by one each step, so keep a running count of reachable indices inside it."],
 "bullets": ["2 ≤ n ≤ 10⁵; 1 ≤ minJump ≤ maxJump &lt; n."],
 "example": "s = \"011010\", minJump = 2, maxJump = 3 → true\ns = \"01101110\", minJump = 2, maxJump = 3 → false",
 "example_note": "First: 0 → 3 → 5.",
 "approaches": [
  {"title": "Mark from every reachable index", "time": "O(n · (maxJump − minJump))", "space": "O(n)",
   "intuition": "from each reachable index, mark every '0' within its jump range.",
   "steps": ["ok[0] = true.", "For reachable i: mark j in [i + minJump, i + maxJump] with s[j] = '0'."],
   "note": "Up to 10¹⁰ steps when the range is wide.",
   "code": """func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    for i in 0..<n where ok[i] {
        let lo = i + minJump, hi = min(i + maxJump, n - 1)
        if lo > hi { continue }
        for j in lo...hi where c[j] == UInt8(ascii: "0") {
            ok[j] = true
        }
    }
    return ok[n - 1]
}"""},
  {"title": "BFS that never rescans an index", "time": "O(n)", "space": "O(n)", "tier": "Better",
   "intuition": "ranges of later indices overlap earlier ones. Remember the farthest index already scanned and start each new range after it.",
   "steps": ["Queue starts with 0; done = 0.", "Pop i: scan j from max(i + minJump, done + 1) to min(i + maxJump, n − 1); queue the '0's.", "done = max(done, that end)."],
   "note": "Each index is scanned once overall.",
   "code": """func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var queue = [0], head = 0, done = 0    // scanned up to done
    while head < queue.count {
        let i = queue[head]; head += 1
        if i == n - 1 { return true }
        let lo = max(i + minJump, done + 1)
        let hi = min(i + maxJump, n - 1)
        if lo <= hi {
            for j in lo...hi where c[j] == UInt8(ascii: "0") {
                queue.append(j)
            }
        }
        done = max(done, hi)
    }
    return false
}"""},
  {"title": "Sliding window count of reachable indices", "time": "O(n)", "space": "O(n)", "tier": "Optimal",
   "intuition": "for each i, <code>live</code> counts reachable indices in [i − maxJump, i − minJump]. One index enters and one leaves per step.",
   "steps": ["ok[0] = true; live = 0.", "At i: add ok[i − minJump] (enters), subtract ok[i − maxJump − 1] (leaves).", "ok[i] = live &gt; 0 and s[i] = '0'."],
   "note": "A prefix-sum array of ok gives the same count.",
   "code": """func canReach(_ s: String, _ minJump: Int,
              _ maxJump: Int) -> Bool {
    let c = Array(s.utf8), n = c.count
    var ok = [Bool](repeating: false, count: n)
    ok[0] = true
    var live = 0        // reachable in [i - maxJump, i - minJump]
    for i in 1..<n {
        if i >= minJump && ok[i - minJump] { live += 1 }
        if i > maxJump && ok[i - maxJump - 1] { live -= 1 }
        ok[i] = live > 0 && c[i] == UInt8(ascii: "0")
    }
    return ok[n - 1]
}"""},
 ],
 "dry": {"intro": "s = \"011010\", minJump 2, maxJump 3 · approach 3", "headers": ["i", "Enters / leaves", "live", "s[i]", "ok[i]"],
         "rows": [["1", "—", "0", "1", "no"], ["2", "+ok[0]", "1", "1", "no"], ["3", "+ok[1] (no)", "1", "0", "yes"], ["4", "+ok[2] (no), −ok[0]", "0", "1", "no"], ["5", "+ok[3]", "1", "0", "yes ✓"]], "hit": 4},
 "side": [["Mark ranges", "O(n·w)", "O(n)", "Narrow ranges"], ["BFS, no rescans", "O(n)", "O(n)", "BFS thinking"], ["Sliding count", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Reachable if <b>any reachable index sits in a sliding range behind you</b> → keep a running count of reachable indices in that window.",
 "edges": "Last character '1' → false at once · minJump = maxJump → fixed step · window starts once i ≥ minJump.",
 "related": "#55 Jump Game · #1696 Jump Game VI · #1306 Jump Game III",
 "recall": "live += ok[i − minJump]; live −= ok[i − maxJump − 1]; ok[i] = live &gt; 0 && s[i] == '0'.",
}

GAS_STATION = {
 "id": "gas-station", "lc": 134, "title": "Gas Station", "diff": "Medium",
 "tags": ["Greedy", "Running balance"], "tech": "Reset the start after the tank goes negative",
 "problem": ["Stations on a circle give <code>gas[i]</code>; driving to the next costs <code>cost[i]</code>. Return the start index from which you can drive round once, or −1. The answer is unique if it exists.",
             "If the total gas is at least the total cost, some start works. Run a tank from a candidate start; if it goes negative at i, no start between the candidate and i can work either (each began with a non-negative tank and still failed). So restart from i + 1."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ gas[i], cost[i] ≤ 10⁴."],
 "example": "gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2] → 3\ngas = [2, 3, 4], cost = [3, 4, 3] → −1",
 "example_note": "From 3: tank 3, 6, 4, 2, 0.",
 "approaches": [
  {"title": "Simulate from every start", "time": "O(n²)", "space": "O(1)",
   "intuition": "try each start, drive round, and stop as soon as the tank goes negative.",
   "steps": ["For each start: tank += gas − cost around the circle.", "Return the first start that never goes negative."],
   "note": "10¹⁰ steps at the limit.",
   "code": """func canCompleteCircuit(_ gas: [Int], _ cost: [Int]) -> Int {
    let n = gas.count
    for start in 0..<n {
        var tank = 0, ok = true
        for k in 0..<n {
            let i = (start + k) % n
            tank += gas[i] - cost[i]
            if tank < 0 { ok = false; break }
        }
        if ok { return start }
    }
    return -1
}"""},
  {"title": "One pass with a reset", "time": "O(n)", "space": "O(1)",
   "intuition": "track the total balance and a running tank. When the tank drops below 0 at i, the start must be after i.",
   "steps": ["total and tank add gas[i] − cost[i].", "tank &lt; 0 → start = i + 1, tank = 0.", "Return start if total ≥ 0, else −1."],
   "note": "No need to wrap around: total ≥ 0 guarantees the last start completes the circle.",
   "why": "<b>Why skip all of start…i?</b> Starting at any k in between means arriving at k with tank ≥ 0 and dropping that gas, which can only make the failure at i come sooner.",
   "code": """func canCompleteCircuit(_ gas: [Int], _ cost: [Int]) -> Int {
    var total = 0, tank = 0, start = 0
    for i in gas.indices {
        let d = gas[i] - cost[i]
        total += d
        tank += d
        if tank < 0 {                   // nothing up to i works
            start = i + 1
            tank = 0
        }
    }
    return total >= 0 ? start : -1
}"""},
 ],
 "dry": {"intro": "gas [1,2,3,4,5], cost [3,4,5,1,2] · approach 2", "headers": ["i", "d", "tank", "start", "total"],
         "rows": [["0", "−2", "−2 → 0", "1", "−2"], ["1", "−2", "−2 → 0", "2", "−4"], ["2", "−2", "−2 → 0", "3", "−6"], ["3", "3", "3", "3", "−3"], ["4", "3", "6", "3", "0 ≥ 0 → 3 ✓"]], "hit": 4},
 "side": [["Every start", "O(n²)", "O(1)", "Tiny input"], ["Reset on negative", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Circular route with a <b>running balance</b> that must stay ≥ 0 → one pass; a negative balance rules out every start so far.",
 "edges": "total &lt; 0 → −1 · single station with gas ≥ cost → 0 · start can be the last index.",
 "related": "#53 Maximum Subarray · #2202 Maximize the Topmost Element After K Moves · #1094 Car Pooling",
 "recall": "total += d; tank += d; tank &lt; 0 → start = i + 1, tank = 0; answer total ≥ 0 ? start : −1.",
}

SPLIT_CONSECUTIVE = {
 "id": "split-array-into-consecutive-subsequences", "lc": 659, "title": "Split Array into Consecutive Subsequences", "diff": "Medium",
 "tags": ["Greedy", "Hash map", "Counting"], "tech": "Extend an existing run before starting a new one",
 "problem": ["<code>nums</code> is sorted. Can it be split into subsequences that are each consecutive increasing runs of length at least 3?",
             "For each number x, extending a run that ends at x − 1 is always at least as good as starting a new run. If no run ends at x − 1, x must start a new run, and that run needs x + 1 and x + 2 right away."],
 "bullets": ["1 ≤ n ≤ 10⁴; −1000 ≤ nums[i] ≤ 1000; sorted ascending."],
 "example": "[1, 2, 3, 3, 4, 5] → true\n[1, 2, 3, 3, 4, 4, 5, 5] → true\n[1, 2, 3, 4, 4, 5] → false",
 "example_note": "First: 1 2 3 and 3 4 5.",
 "approaches": [
  {"title": "Chains by end value, extend the shortest", "time": "O(n · k)", "space": "O(n)", "tier": "Chains",
   "intuition": "keep, for each value, the lengths of chains ending there. Add x to the shortest chain ending at x − 1 (the one most in need), or start a chain of length 1.",
   "steps": ["ends[v] = lengths of chains ending at v.", "x: if a chain ends at x − 1, take the shortest, move it to x with length + 1.", "Otherwise new chain [x]. At the end, all lengths ≥ 3?"],
   "note": "Finding the shortest is a linear min here; a heap would make it O(n log n).",
   "code": """func isPossible(_ nums: [Int]) -> Bool {
    var ends: [Int: [Int]] = [:]    // value -> chain lengths
    for x in nums {
        var len = 1
        if var prev = ends[x - 1], let m = prev.min() {
            prev.remove(at: prev.firstIndex(of: m)!)  // shortest
            ends[x - 1] = prev
            len = m + 1
        }
        ends[x, default: []].append(len)
    }
    return ends.values.allSatisfy { $0.allSatisfy { $0 >= 3 } }
}"""},
  {"title": "Counts left + chains waiting for the next number", "time": "O(n)", "space": "O(n)", "tier": "Optimal",
   "intuition": "<code>left[x]</code> = copies of x not yet used; <code>tails[x]</code> = runs (length ≥ 3) ending at x that want x + 1. Each x extends a waiting run if possible, else starts x, x + 1, x + 2 at once, else fails.",
   "steps": ["Count every value in left.", "For each x still left: use it.", "tails[x − 1] &gt; 0 → move that run to x. Else if x + 1 and x + 2 are left → take them, tails[x + 2] += 1. Else false."],
   "note": "Starting a run immediately with three numbers means no run is ever left too short.",
   "code": """func isPossible(_ nums: [Int]) -> Bool {
    var left: [Int: Int] = [:], tails: [Int: Int] = [:]
    for x in nums { left[x, default: 0] += 1 }
    for x in nums where left[x, default: 0] > 0 {
        left[x]! -= 1
        if tails[x - 1, default: 0] > 0 {   // extend a run
            tails[x - 1]! -= 1
            tails[x, default: 0] += 1
        } else if left[x + 1, default: 0] > 0,
                  left[x + 2, default: 0] > 0 {
            left[x + 1]! -= 1               // start x, x+1, x+2
            left[x + 2]! -= 1
            tails[x + 2, default: 0] += 1
        } else {
            return false
        }
    }
    return true
}"""},
 ],
 "dry": {"intro": "[1, 2, 3, 3, 4, 4, 5, 5] · approach 2", "headers": ["x", "Action", "tails after"],
         "rows": [["1", "start 1 2 3", "{3: 1}"], ["3", "start 3 4 5", "{3: 1, 5: 1}"], ["4", "extend run ending at 3", "{4: 1, 5: 1}"], ["5", "extend run ending at 4", "{5: 2} → true ✓"]], "hit": 3, "mono": True,
         "note": "x = 2, 4 (first copy) and 5 (first copy) were already used when their runs started."},
 "side": [["Chains, shortest first", "O(n·k)", "O(n)", "Shows the idea"], ["left + tails", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Split a sorted multiset into <b>consecutive runs of length ≥ k</b> → extend a waiting run first, otherwise start a full-length run at once.",
 "edges": "Fewer than 3 numbers → false · duplicates force parallel runs · gaps in values break runs.",
 "related": "#846 Hand of Straights · #1296 Divide Array in Sets of K Consecutive Numbers · #2007 Find Original Array From Doubled Array",
 "recall": "For each x left: extend tails[x − 1]; else take x + 1, x + 2 and add tails[x + 2]; else false.",
}

AVOID_FLOOD = {
 "id": "avoid-flood-in-the-city", "lc": 1488, "title": "Avoid Flood in The City", "diff": "Medium",
 "tags": ["Greedy", "Union-find", "Binary search"], "tech": "Dry the lake on the earliest free day after it filled",
 "problem": ["<code>rains[i] &gt; 0</code>: lake rains[i] fills (a full lake floods). <code>rains[i] == 0</code>: you may dry one lake. Return a plan: −1 on rain days and the lake dried on each dry day, or [] if a flood can't be avoided.",
             "A flood threat appears only when a lake rains a second time. Then you must have dried it on some dry day between its last fill and today. Pick the earliest such free day: later free days stay available for later threats."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ rains[i] ≤ 10⁹."],
 "example": "[1, 2, 0, 0, 2, 1] → [−1, −1, 2, 1, −1, −1]\n[1, 2, 0, 1, 2] → []",
 "example_note": "Second: one dry day, but lakes 1 and 2 both need drying after it.",
 "approaches": [
  {"title": "List of free dry days, scan for the first after the fill", "time": "O(n²) worst case", "space": "O(n)",
   "intuition": "keep unused dry days in order. When a full lake rains again, find the first free day after it filled and spend it on that lake.",
   "steps": ["full[lake] = day it last filled.", "Dry day: append to the free list (default answer 1).", "Rain on a full lake: first free day &gt; full[lake], else []. Use it and remove it."],
   "note": "Fine in practice; a sorted set or a skip pointer removes the linear search.",
   "code": """func avoidFlood(_ rains: [Int]) -> [Int] {
    var ans = [Int](repeating: -1, count: rains.count)
    var full: [Int: Int] = [:]      // lake -> day it filled
    var dry: [Int] = []             // free dry days, in order
    for (day, lake) in rains.enumerated() {
        if lake == 0 { dry.append(day); ans[day] = 1; continue }
        if let filled = full[lake] {
            guard let k = dry.firstIndex(where: { $0 > filled })
            else { return [] }      // no free day in between
            ans[dry[k]] = lake
            dry.remove(at: k)
        }
        full[lake] = day
    }
    return ans
}"""},
  {"title": "Next-free-day pointers (union-find)", "time": "O(n · α(n))", "space": "O(n)",
   "intuition": "<code>nxt[d]</code> points to the first free dry day at or after d. Rain days and used dry days point past themselves; path compression makes each lookup nearly O(1).",
   "steps": ["nxt[d] = d for dry days, d + 1 for rain days.", "Rain on a full lake: d = find(filled + 1); if d ≥ today → [].", "Use d: ans[d] = lake, nxt[d] = d + 1."],
   "note": "The same skip-pointer trick appears in \"next free slot\" problems.",
   "code": """func avoidFlood(_ rains: [Int]) -> [Int] {
    let n = rains.count
    var ans = [Int](repeating: -1, count: n)
    var nxt = Array(0...n)          // first free dry day >= d
    for d in 0..<n where rains[d] != 0 { nxt[d] = d + 1 }
    func find(_ d: Int) -> Int {
        var r = d
        while nxt[r] != r { r = nxt[r] }
        var d = d
        while nxt[d] != r {         // path compression
            let up = nxt[d]; nxt[d] = r; d = up
        }
        return r
    }
    var full: [Int: Int] = [:]
    for (day, lake) in rains.enumerated() {
        if lake == 0 { ans[day] = 1; continue }
        if let filled = full[lake] {
            let d = find(filled + 1)
            if d >= day { return [] }
            ans[d] = lake
            nxt[d] = d + 1          // that day is used now
        }
        full[lake] = day
    }
    return ans
}"""},
 ],
 "dry": {"intro": "[1, 2, 0, 0, 2, 1] · approach 1", "headers": ["Day", "rains", "Free dry days", "Action"],
         "rows": [["0", "1", "—", "lake 1 full"], ["1", "2", "—", "lake 2 full"], ["2", "0", "[2]", "—"], ["3", "0", "[2, 3]", "—"],
                  ["4", "2", "[2, 3]", "lake 2 filled day 1 → dry it on day 2"], ["5", "1", "[3]", "lake 1 filled day 0 → dry on day 3 ✓"]], "hit": 5},
 "side": [["Scan free days", "O(n²)", "O(n)", "Few dry days"], ["Skip pointers", "O(n·α)", "O(n)", "Default answer"]],
 "trigger": "Use a resource from a pool <b>after a given time</b>, earliest first → find the next free slot ≥ t (sorted set or skip pointers).",
 "edges": "Unused dry days can dry any lake (1 is fine) · a lake raining twice with no dry day in between → [] · lake ids are large: use a dictionary.",
 "related": "#1353 Maximum Number of Events That Can Be Attended · #1834 Single-Threaded CPU · #2402 Meeting Rooms III",
 "recall": "On a repeat rain, take the first free dry day after the lake last filled; none → [].",
}

MAXIMUM_SWAP = {
 "id": "maximum-swap", "lc": 670, "title": "Maximum Swap", "diff": "Medium",
 "tags": ["Greedy", "Digits"], "tech": "Leftmost digit with a bigger digit to its right",
 "problem": ["Swap two digits of <code>num</code> at most once to get the largest number.",
             "The swap should improve the leftmost position possible. Find the first digit that has a larger digit somewhere to its right, and swap it with the <b>largest</b> such digit, taking its <b>last</b> occurrence so the smaller digit lands as far right as possible."],
 "bullets": ["0 ≤ num ≤ 10⁸."],
 "example": "2736 → 7236\n9973 → 9973\n1993 → 9913",
 "example_note": "1993: swap 1 with the last 9, not the first.",
 "approaches": [
  {"title": "Try every swap", "time": "O(d³)", "space": "O(d)",
   "intuition": "at most nine digits, so try every pair, build the number and keep the largest.",
   "steps": ["For i &lt; j: swap, read the number, swap back.", "Keep the maximum (starting from num)."],
   "note": "Only 36 pairs; fine, but doesn't show the idea.",
   "code": """func maximumSwap(_ num: Int) -> Int {
    var d = Array(String(num)), best = num
    for i in d.indices {
        for j in (i + 1)..<d.count {
            d.swapAt(i, j)
            best = max(best, Int(String(d))!)
            d.swapAt(i, j)
        }
    }
    return best
}"""},
  {"title": "Last index of each digit", "time": "O(10 · d)", "space": "O(10)", "tier": "Better",
   "intuition": "record where each digit last appears. Going left to right, look for a bigger digit (9 down) whose last index is to the right.",
   "steps": ["last[x] = last position of digit x.", "For each i, for big from 9 down to d[i] + 1: if last[big] &gt; i, swap and return."],
   "note": "Trying 9 first makes the swap the largest possible.",
   "code": """func maximumSwap(_ num: Int) -> Int {
    var d = String(num).utf8.map { Int($0) - 48 }
    var last = [Int](repeating: -1, count: 10)
    for (i, x) in d.enumerated() { last[x] = i }
    for i in d.indices {
        for big in stride(from: 9, to: d[i], by: -1)
        where last[big] > i {
            d.swapAt(i, last[big])
            return d.reduce(0) { $0 * 10 + $1 }
        }
    }
    return num
}"""},
  {"title": "One scan from the right", "time": "O(d)", "space": "O(d)", "tier": "Optimal",
   "intuition": "walking from the right, keep the index of the largest digit seen (rightmost on ties). Any digit smaller than it is a swap candidate; the leftmost candidate wins.",
   "steps": ["maxIdx = last index.", "For i from right to left: bigger → new maxIdx; smaller → candidate (i, maxIdx).", "Swap the last candidate recorded (the leftmost)."],
   "note": "Not updating maxIdx on equal digits keeps the rightmost copy.",
   "code": """func maximumSwap(_ num: Int) -> Int {
    var d = String(num).utf8.map { Int($0) - 48 }
    var maxIdx = d.count - 1, swapI = -1, swapJ = -1
    for i in stride(from: d.count - 2, through: 0, by: -1) {
        if d[i] > d[maxIdx] {
            maxIdx = i
        } else if d[i] < d[maxIdx] {
            swapI = i; swapJ = maxIdx   // leftmost so far
        }
    }
    if swapI >= 0 { d.swapAt(swapI, swapJ) }
    return d.reduce(0) { $0 * 10 + $1 }
}"""},
 ],
 "dry": {"intro": "1993 · approach 3", "headers": ["i", "d[i]", "maxIdx (digit)", "Candidate"],
         "rows": [["2", "9", "2 (9)", "—"], ["1", "9", "2 (9)", "equal, none"], ["0", "1", "2 (9)", "(0, 2)"], ["swap", "—", "—", "9913 ✓"]], "hit": 3},
 "side": [["All swaps", "O(d³)", "O(d)", "Quick check"], ["Last index", "O(10·d)", "O(10)", "Also clear"], ["Right-to-left scan", "O(d)", "O(d)", "Default answer"]],
 "trigger": "One swap to <b>maximise</b> a number → fix the leftmost digit that can grow, with the largest, rightmost bigger digit.",
 "edges": "Already non-increasing (9973) → unchanged · repeated maximum digits → take the last · single digit.",
 "related": "#31 Next Permutation · #402 Remove K Digits · #1323 Maximum 69 Number",
 "recall": "From the right, track the max digit's index; a smaller digit records a swap; swap the leftmost one.",
}

MATRIX_SUM = {
 "id": "maximum-matrix-sum", "lc": 1975, "title": "Maximum Matrix Sum", "diff": "Medium",
 "tags": ["Greedy", "Parity"], "tech": "Only the parity of negatives matters",
 "problem": ["You may multiply any two adjacent cells by −1, any number of times. Return the largest possible sum of the matrix.",
             "Flipping a path of adjacent pairs moves a minus sign anywhere, and two minus signs cancel when they meet. So every negative can be removed in pairs. If the count of negatives is odd, one minus sign must stay: put it on the cell with the smallest absolute value."],
 "bullets": ["2 ≤ n ≤ 250; −10⁵ ≤ matrix[i][j] ≤ 10⁵."],
 "example": "[[1, −1], [−1, 1]] → 4\n[[1, 2, 3], [−1, −2, −3], [1, 2, 3]] → 16",
 "example_note": "Second: three negatives; the leftover minus goes on a 1, so 18 − 2 = 16.",
 "approaches": [
  {"title": "Sort absolute values", "time": "O(N log N), N = n²", "space": "O(N)",
   "intuition": "sum of absolute values, minus twice the smallest absolute value if the number of negatives is odd.",
   "steps": ["Collect absolute values; count negatives.", "Sort to find the smallest.", "Odd count → subtract 2 · smallest."],
   "note": "The sort only finds a minimum; one pass is enough.",
   "code": """func maxMatrixSum(_ matrix: [[Int]]) -> Int {
    let flat = matrix.flatMap { $0 }
    let negatives = flat.filter { $0 < 0 }.count
    let abs = flat.map { Swift.abs($0) }.sorted()
    let total = abs.reduce(0, +)
    return negatives % 2 == 0 ? total : total - 2 * abs[0]
}"""},
  {"title": "One pass: total, negative count, smallest |x|", "time": "O(N)", "space": "O(1)",
   "intuition": "the same rule, gathered in a single scan.",
   "steps": ["total += |x|; count x &lt; 0; track min |x|.", "Even → total; odd → total − 2 · min."],
   "note": "A zero makes the leftover minus free (min |x| = 0).",
   "why": "<b>Why can a minus sign move anywhere?</b> Flipping (a, b) then (b, c) changes a and c and leaves b as it was: the sign hops two cells along any path.",
   "code": """func maxMatrixSum(_ matrix: [[Int]]) -> Int {
    var total = 0, negatives = 0, smallest = Int.max
    for row in matrix {
        for x in row {
            total += abs(x)
            if x < 0 { negatives += 1 }
            smallest = min(smallest, abs(x))
        }
    }
    return negatives % 2 == 0 ? total : total - 2 * smallest
}"""},
 ],
 "dry": {"intro": "[[1, 2, 3], [−1, −2, −3], [1, 2, 3]] · approach 2", "headers": ["Value", "Result"],
         "rows": [["sum of |x|", "18"], ["negatives", "3 (odd)"], ["smallest |x|", "1"], ["answer", "18 − 2 = 16 ✓"]], "hit": 3},
 "side": [["Sort", "O(N log N)", "O(N)", "Not needed"], ["One pass", "O(N)", "O(1)", "Default answer"]],
 "trigger": "An operation that flips signs <b>in pairs</b> → only the parity of negatives matters; leave one minus on the smallest value if odd.",
 "edges": "A zero anywhere → total of |x| · all negative with even count → all positive · large sums fit in Int.",
 "related": "#1005 Maximize Sum Of Array After K Negations · #2499 Minimum Total Cost to Make Arrays Unequal · #53 Maximum Subarray",
 "recall": "total = Σ|x|; odd number of negatives → subtract 2 · min |x|.",
}

REMOVE_SUBSTRINGS = {
 "id": "maximum-score-from-removing-substrings", "lc": 1717, "title": "Maximum Score From Removing Substrings", "diff": "Medium",
 "tags": ["Greedy", "Stack", "Counting"], "tech": "Remove the more valuable pair first",
 "problem": ["Removing \"ab\" from <code>s</code> scores x; removing \"ba\" scores y. Remove pairs in any order, any number of times. Return the highest total.",
             "Inside a run of a's and b's, every removal takes one a and one b, so the number of pairs is fixed by the counts. What can change is how many are the valuable kind. Removing all the valuable pairs first, then the cheap ones, gets the most of the valuable kind."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ x, y ≤ 10⁴; lowercase letters."],
 "example": "s = \"cdbcbbaaabab\", x = 4, y = 5 → 19\ns = \"aabbaaxybbaabb\", x = 5, y = 4 → 20",
 "example_note": "First: three \"ba\" (15) then one \"ab\" (4).",
 "approaches": [
  {"title": "Repeatedly find and remove the better pair", "time": "O(n²)", "space": "O(n)",
   "intuition": "while the valuable pair occurs, remove it; then do the same with the other pair.",
   "steps": ["Order the pairs by value.", "For each: while <code>range(of:)</code> finds it, remove it and add its score."],
   "note": "Every search starts again from the beginning.",
   "code": """func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    var s = s, score = 0
    let order = x >= y ? [("ab", x), ("ba", y)]
                       : [("ba", y), ("ab", x)]
    for (pair, gain) in order {
        while let r = s.range(of: pair) {
            s.removeSubrange(r)
            score += gain
        }
    }
    return score
}"""},
  {"title": "Two stack passes", "time": "O(n)", "space": "O(n)", "tier": "Better",
   "intuition": "a stack removes a pair the moment its second letter arrives, including pairs that only meet after earlier removals. Run it for the valuable pair, then on what is left for the other.",
   "steps": ["Pass 1: push letters; if the top + current is the valuable pair, pop and score.", "Pass 2 on the leftover stack with the other pair."],
   "note": "The standard bracket-matching shape.",
   "code": """func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    let a = UInt8(ascii: "a"), b = UInt8(ascii: "b")
    let (p, q) = x >= y ? (a, b) : (b, a)  // p then q pays more
    func remove(_ s: [UInt8], _ c1: UInt8, _ c2: UInt8,
                _ gain: Int) -> ([UInt8], Int) {
        var st: [UInt8] = [], score = 0
        for c in s {
            if c == c2, st.last == c1 { st.removeLast(); score += gain }
            else { st.append(c) }
        }
        return (st, score)
    }
    let (rest, first) = remove(Array(s.utf8), p, q, max(x, y))
    let (_, second) = remove(rest, q, p, min(x, y))
    return first + second
}"""},
  {"title": "Counting, no stack", "time": "O(n)", "space": "O(1)", "tier": "Optimal",
   "intuition": "within a segment of a's and b's, the stack only ever holds q's followed by p's. So keep two counts: unmatched p's and q's. A q with a p waiting forms a valuable pair; at the segment end, min(p, q) cheap pairs remain.",
   "steps": ["p, q = letters of the valuable pair, in order.", "p → cp += 1; q → pair with a waiting p (score hi) or cq += 1.", "Any other letter, and the end: score += min(cp, cq) · lo; reset."],
   "note": "Other letters split the string into independent segments.",
   "code": """func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    let a = UInt8(ascii: "a"), b = UInt8(ascii: "b")
    let (p, q) = x >= y ? (a, b) : (b, a)
    let hi = max(x, y), lo = min(x, y)
    var score = 0, cp = 0, cq = 0   // unmatched in this segment
    for c in s.utf8 {
        if c == p {
            cp += 1
        } else if c == q {
            if cp > 0 { cp -= 1; score += hi }  // valuable pair
            else { cq += 1 }
        } else {                    // segment ends
            score += min(cp, cq) * lo
            cp = 0; cq = 0
        }
    }
    return score + min(cp, cq) * lo
}"""},
 ],
 "dry": {"intro": "segment \"bbaaabab\" of the first example, ba = 5 first · approach 3", "headers": ["Char", "cp (b)", "cq (a)", "score"],
         "rows": [["b", "1", "0", "0"], ["b", "2", "0", "0"], ["a", "1", "0", "5"], ["a", "0", "0", "10"], ["a", "0", "1", "10"], ["b", "1", "1", "10"], ["a", "0", "1", "15"], ["b", "1", "1", "15"], ["end", "min = 1 → +4", "—", "19 ✓"]], "hit": 8},
 "side": [["Find and remove", "O(n²)", "O(n)", "Short strings"], ["Two stacks", "O(n)", "O(n)", "Easy to trust"], ["Counting", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Two removable pairs with <b>different values</b> made of the same two letters → greedily remove the valuable one first (stack or counts).",
 "edges": "x == y → order doesn't matter · no a or b → 0 · other letters reset the counts.",
 "related": "#1047 Remove All Adjacent Duplicates In String · #2696 Minimum String Length After Removing Substrings · #20 Valid Parentheses",
 "recall": "Valuable pair first: count waiting p's, pair each q; segment end adds min(cp, cq) · lo.",
}

CANDY = {
 "id": "candy", "lc": 135, "title": "Candy", "diff": "Hard",
 "tags": ["Greedy", "Two passes"], "tech": "Satisfy left neighbours, then right neighbours",
 "problem": ["Children stand in a line with <code>ratings</code>. Each gets at least one candy, and a child with a higher rating than a neighbour gets more than that neighbour. Return the fewest candies.",
             "The two rules don't interfere if handled separately. A left-to-right pass fixes every \"higher than the left neighbour\" rule with the smallest counts. A right-to-left pass fixes the other side, taking the maximum so the first pass's work is kept."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁴; 0 ≤ ratings[i] ≤ 2 · 10⁴."],
 "example": "[1, 0, 2] → 5\n[1, 2, 2] → 4",
 "example_note": "Second: 1, 2, 1; equal ratings need nothing extra.",
 "approaches": [
  {"title": "Fix violations until nothing changes", "time": "O(n²)", "space": "O(n)",
   "intuition": "start with one candy each and keep raising any child who breaks a rule, until a full sweep changes nothing.",
   "steps": ["c = all 1.", "Repeat: for each i, raise c[i] above a lower-rated neighbour that has as many or more."],
   "note": "A long decreasing run needs n sweeps.",
   "code": """func candy(_ ratings: [Int]) -> Int {
    let n = ratings.count
    var c = [Int](repeating: 1, count: n), changed = true
    while changed {
        changed = false
        for i in 0..<n {
            if i > 0, ratings[i] > ratings[i - 1], c[i] <= c[i - 1] {
                c[i] = c[i - 1] + 1; changed = true
            }
            if i < n - 1, ratings[i] > ratings[i + 1],
               c[i] <= c[i + 1] {
                c[i] = c[i + 1] + 1; changed = true
            }
        }
    }
    return c.reduce(0, +)
}"""},
  {"title": "Two passes", "time": "O(n)", "space": "O(n)",
   "intuition": "left pass: rising from the left gets one more than the left neighbour. Right pass: rising from the right needs one more than the right neighbour; keep the larger of the two.",
   "steps": ["c = all 1.", "Left to right: ratings[i] &gt; ratings[i − 1] → c[i] = c[i − 1] + 1.", "Right to left: ratings[i] &gt; ratings[i + 1] → c[i] = max(c[i], c[i + 1] + 1)."],
   "note": "A one-pass O(1)-space version counts up and down slopes; much harder to get right.",
   "why": "<b>Why max in the second pass?</b> A peak must beat both neighbours. The left pass gave the left requirement; max adds the right one without breaking it.",
   "code": """func candy(_ ratings: [Int]) -> Int {
    let n = ratings.count
    var c = [Int](repeating: 1, count: n)
    for i in 1..<n where ratings[i] > ratings[i - 1] {
        c[i] = c[i - 1] + 1                 // beat the left
    }
    for i in stride(from: n - 2, through: 0, by: -1)
    where ratings[i] > ratings[i + 1] {
        c[i] = max(c[i], c[i + 1] + 1)      // beat the right too
    }
    return c.reduce(0, +)
}"""},
 ],
 "dry": {"intro": "[1, 3, 4, 5, 2] · approach 2", "headers": ["i", "rating", "After left pass", "After right pass"],
         "rows": [["0", "1", "1", "1"], ["1", "3", "2", "2"], ["2", "4", "3", "3"], ["3", "5", "4", "max(4, 2) = 4"], ["4", "2", "1", "1"], ["sum", "—", "—", "11 ✓"]], "hit": 5},
 "side": [["Relax until stable", "O(n²)", "O(n)", "To see the rules"], ["Two passes", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Constraints from <b>both neighbours</b> in a line → one pass per direction, combine with max.",
 "edges": "Equal neighbours impose nothing · single child → 1 · strictly decreasing line → n(n + 1)/2.",
 "related": "#42 Trapping Rain Water · #238 Product of Array Except Self · #2909 Minimum Sum of Mountain Triplets II",
 "recall": "Left pass +1 over a lower left; right pass max(c[i], c[i + 1] + 1) over a lower right; sum.",
}

REFUELING = {
 "id": "minimum-number-of-refueling-stops", "lc": 871, "title": "Minimum Number of Refueling Stops", "diff": "Hard",
 "tags": ["Greedy", "Heap", "DP"], "tech": "Refuel late: from the biggest station already passed",
 "problem": ["A car starts with <code>startFuel</code> and drives to <code>target</code>; one litre per mile. Stations <code>[position, fuel]</code> are sorted by position. Return the fewest stops, or −1.",
             "You don't need to decide at a station whether to stop. Drive as far as the fuel allows, remembering every station passed. When you can't reach further, pretend you stopped at the passed station with the most fuel. Each such choice adds the most range for one stop."],
 "bullets": ["1 ≤ target, startFuel ≤ 10⁹; 0 ≤ stations.length ≤ 500.", "Positions increase and are below target. Uses <code>Heap&lt;T&gt;</code> from chapter 19."],
 "example": "target = 100, startFuel = 10\nstations = [[10,60], [20,30], [30,30], [60,40]] → 2",
 "example_note": "Stop at 10 (reach 70), then at 60 (reach 110).",
 "approaches": [
  {"title": "DP: farthest reach with k stops", "time": "O(n²)", "space": "O(n)",
   "intuition": "far[k] = farthest distance reachable using k stops among the stations seen so far. Station i can extend any k whose reach gets there.",
   "steps": ["far[0] = startFuel.", "For each station, for k from i down to 0: if far[k] ≥ position, far[k + 1] = max(far[k + 1], far[k] + fuel).", "Answer: smallest k with far[k] ≥ target."],
   "note": "k goes downwards so a station is used once (0/1 knapsack shape).",
   "code": """func minRefuelStops(_ target: Int, _ startFuel: Int,
                    _ stations: [[Int]]) -> Int {
    var far = [Int](repeating: 0, count: stations.count + 1)
    far[0] = startFuel              // far[k]: reach with k stops
    for (i, st) in stations.enumerated() {
        for k in stride(from: i, through: 0, by: -1)
        where far[k] >= st[0] {
            far[k + 1] = max(far[k + 1], far[k] + st[1])
        }
    }
    return far.firstIndex { $0 >= target } ?? -1
}"""},
  {"title": "Max-heap of stations passed", "time": "O(n log n)", "space": "O(n)",
   "intuition": "push the fuel of every station within reach. When the target is still out of reach, take the largest fuel from the heap: that is the stop. An empty heap means stuck.",
   "steps": ["reach = startFuel.", "While reach &lt; target: push all stations with position ≤ reach.", "Pop the largest (none → −1); reach += it; stops += 1."],
   "note": "Order of stops doesn't matter, only which ones; the car could have stopped there.",
   "why": "<b>Why the largest?</b> Any set of k stops that works can swap a smaller passed station for the largest one and still reach at least as far.",
   "code": """func minRefuelStops(_ target: Int, _ startFuel: Int,
                    _ stations: [[Int]]) -> Int {
    var h = Heap<Int> { $0 > $1 }   // fuel of passed stations
    var reach = startFuel, stops = 0, i = 0
    while reach < target {
        while i < stations.count && stations[i][0] <= reach {
            h.push(stations[i][1]); i += 1
        }
        guard let fuel = h.pop() else { return -1 }  // stuck
        reach += fuel
        stops += 1
    }
    return stops
}"""},
 ],
 "dry": {"intro": "target 100, start 10, stations (10,60) (20,30) (30,30) (60,40) · approach 2", "headers": ["reach", "Pushed", "Pop", "stops"],
         "rows": [["10", "60", "60", "1 → reach 70"], ["70", "30, 30, 40", "40", "2 → reach 110"], ["110 ≥ 100", "—", "—", "2 ✓"]], "hit": 2},
 "side": [["DP over stops", "O(n²)", "O(n)", "Few stations"], ["Max-heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Fewest <b>refills</b> along a line → keep options passed in a max-heap and only spend one when forced.",
 "edges": "startFuel ≥ target → 0 · no stations and too little fuel → −1 · reaching a station with exactly 0 fuel still counts.",
 "related": "#1642 Furthest Building You Can Reach · #630 Course Schedule III · #502 IPO",
 "recall": "Push fuel of stations within reach; while short of target, pop the largest (empty → −1) and count a stop.",
}

SET_INTERSECTION = {
 "id": "set-intersection-size-at-least-two", "lc": 757, "title": "Set Intersection Size At Least Two", "diff": "Hard",
 "tags": ["Greedy", "Sorting", "Intervals"], "tech": "Sort by end, add the two largest points when needed",
 "problem": ["Find the smallest set of integers that contains at least two points from every interval <code>[start, end]</code>.",
             "Handle intervals by end. Points chosen near an interval's end are the most useful for later intervals, which end later. So when an interval needs points, add the largest ones possible: end, then end − 1."],
 "bullets": ["1 ≤ intervals.length ≤ 3000; 0 ≤ start &lt; end ≤ 10⁸."],
 "example": "[[1,3], [3,7], [8,9]] → 5\n[[1,3], [1,4], [2,5], [3,5]] → 3",
 "example_note": "Second: {2, 3, 4} hits every interval twice.",
 "approaches": [
  {"title": "Keep the chosen points, fill from the end", "time": "O(n · |S|)", "space": "O(|S|)", "tier": "Simple",
   "intuition": "sort by end (equal ends: larger start first). For each interval, count chosen points inside; while fewer than two, add the largest free points.",
   "steps": ["Sort.", "have = chosen points in [start, end].", "Add end, end − 1, … (skipping chosen ones) until have = 2."],
   "note": "Counting inside the set is linear per interval.",
   "code": """func intersectionSizeTwo(_ intervals: [[Int]]) -> Int {
    let sorted = intervals.sorted {
        $0[1] != $1[1] ? $0[1] < $1[1] : $0[0] > $1[0]
    }
    var chosen: [Int] = []
    for iv in sorted {
        var have = chosen.filter { $0 >= iv[0] && $0 <= iv[1] }.count
        var p = iv[1]
        while have < 2 {                // largest free points
            if !chosen.contains(p) { chosen.append(p); have += 1 }
            p -= 1
        }
    }
    return chosen.count
}"""},
  {"title": "Track only the two largest points", "time": "O(n log n)", "space": "O(1)", "tier": "Optimal",
   "intuition": "with that sort order, only the two largest chosen points (a &lt; b) can fall inside a later interval's start. Three cases: both inside, only b inside, none.",
   "steps": ["Sort by end ascending, start descending.", "start &gt; b: add end − 1 and end (+2).", "start &gt; a: add end (+1), a = b, b = end. Otherwise both already inside."],
   "note": "Larger starts first on equal ends puts the tighter interval first.",
   "why": "<b>Why are a and b enough?</b> Every chosen point is ≤ b ≤ current end, and the largest ones are the most likely to be ≥ start. If b and a aren't inside, no smaller point is.",
   "code": """func intersectionSizeTwo(_ intervals: [[Int]]) -> Int {
    let sorted = intervals.sorted {
        $0[1] != $1[1] ? $0[1] < $1[1] : $0[0] > $1[0]
    }
    var a = -1, b = -1, count = 0   // two largest chosen, a < b
    for iv in sorted {
        let (s, e) = (iv[0], iv[1])
        if s > b {                      // neither inside
            count += 2; a = e - 1; b = e
        } else if s > a {               // only b inside
            count += 1; a = b; b = e
        }
    }
    return count
}"""},
 ],
 "dry": {"intro": "[[1,3], [1,4], [2,5], [3,5]] → sorted [1,3] [1,4] [3,5] [2,5] · approach 2", "headers": ["Interval", "a, b before", "Case", "count / a, b"],
         "rows": [["[1,3]", "−1, −1", "none inside", "2 / 2, 3"], ["[1,4]", "2, 3", "both inside", "2 / 2, 3"], ["[3,5]", "2, 3", "only b", "3 / 3, 5"], ["[2,5]", "3, 5", "both inside", "3 ✓"]], "hit": 3, "mono": True},
 "side": [["Explicit set", "O(n·|S|)", "O(|S|)", "To see the greedy"], ["Two largest points", "O(n log n)", "O(1)", "Default answer"]],
 "trigger": "Cover every interval with <b>at least k points</b>, fewest points → sort by end, add points as far right as possible.",
 "edges": "Equal ends: tighter (larger start) first · disjoint intervals need 2 each · nested intervals share points.",
 "related": "#452 Minimum Number of Arrows to Burst Balloons · #435 Non-overlapping Intervals · #2589 Minimum Time to Complete All Tasks",
 "recall": "Sort (end ↑, start ↓); s &gt; b → +2 (e − 1, e); s &gt; a → +1 (a = b, b = e).",
}

TOPIC = {
 "num": "21", "name": "Greedy", "slug": "greedy",
 "lead": "A greedy algorithm makes the best-looking local choice and never revisits it. It is right only when an exchange argument holds: any optimal answer can be changed, step by step, into the greedy one without getting worse. The usual shapes are sorting and matching, tracking the farthest reach, a running balance that resets, and a local choice at each position.",
 "subtopics": [
  {"name": "Sort and Match", "spot": "pair items with needs, take the biggest or best first, or place items in an order where earlier ones are not disturbed.",
   "move": "sort one or both sides so the greedy pairing is a single sweep.",
   "template": "let a = items.sorted(), b = needs.sorted()\nvar j = 0\nfor x in a where j < b.count && x >= b[j] {\n    j += 1                       // x covers need j\n}",
   "ids": ["assign-cookies", "apple-redistribution-into-boxes", "most-profit-assigning-work", "queue-reconstruction-by-height"]},
  {"name": "Reachability", "spot": "jumps along an array: can you reach the end, how few jumps, or reach from a sliding range.",
   "move": "reachable indices form a range; track the farthest index (or BFS levels as ranges).",
   "template": "var far = 0\nfor i in nums.indices {\n    if i > far { return false }\n    far = max(far, i + nums[i])\n}\nreturn true",
   "ids": ["jump-game", "jump-game-ii", "jump-game-vii"]},
  {"name": "Running Balance and Grouping", "spot": "a balance that must stay non-negative, or items that must join groups as they arrive.",
   "move": "one pass; reset the candidate when the balance fails, or attach each item to a waiting group before starting a new one.",
   "template": "var total = 0, tank = 0, start = 0\nfor i in a.indices {\n    total += a[i]; tank += a[i]\n    if tank < 0 { start = i + 1; tank = 0 }\n}\nreturn total >= 0 ? start : -1",
   "ids": ["gas-station", "split-array-into-consecutive-subsequences", "avoid-flood-in-the-city"]},
  {"name": "Local Choice", "spot": "one swap, sign flips in pairs, or removals of pairs with different values.",
   "move": "find the single choice that dominates: the leftmost improvable digit, the parity of negatives, the valuable pair first.",
   "template": "// best single improvement, found by one scan\nvar best = -1\nfor i in stride(from: n - 1, through: 0, by: -1) {\n    if improves(i) { best = i }  // leftmost wins\n}",
   "ids": ["maximum-swap", "maximum-matrix-sum", "maximum-score-from-removing-substrings"]},
  {"name": "Hard Greedy", "spot": "constraints from both sides, choices you can postpone, or covering intervals with points.",
   "move": "two passes combined with max, a max-heap of options already passed, or points placed as far right as possible.",
   "template": "var h = Heap<Int> { $0 > $1 }\nwhile reach < target {\n    while i < n && pos[i] <= reach { h.push(f[i]); i += 1 }\n    guard let x = h.pop() else { return -1 }\n    reach += x; stops += 1\n}",
   "ids": ["candy", "minimum-number-of-refueling-stops", "set-intersection-size-at-least-two"]},
 ],
}

_ALL = [ASSIGN_COOKIES, APPLE_BOXES, MOST_PROFIT_WORK, QUEUE_RECONSTRUCTION, JUMP_GAME, JUMP_GAME_II, JUMP_GAME_VII,
        GAS_STATION, SPLIT_CONSECUTIVE, AVOID_FLOOD, MAXIMUM_SWAP, MATRIX_SUM, REMOVE_SUBSTRINGS, CANDY, REFUELING, SET_INTERSECTION]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
