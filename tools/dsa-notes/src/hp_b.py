# Topic 19 · Heaps, part B: Greedy + Heap Scheduling (9 problems).
# Tested in /home/claude/tests/hp_ports_b.py; Reorganize String's other two approaches come from hashing.py.
import copy
import hashing

TASK_SCHEDULER = {
 "id": "task-scheduler", "lc": 621, "title": "Task Scheduler", "diff": "Medium",
 "tags": ["Max-heap", "Cooldown queue", "Math"], "tech": "Run the most remaining task; the busiest letter sets the frame",
 "problem": ["Each task takes one unit of time. The same letter must wait at least n units between two runs; the CPU may idle. Return the fewest units needed to finish all tasks.",
             "The most frequent letter is the bottleneck: its runs need n gaps between them. Either simulate (always run the task with the most copies left, park it in a cooldown queue), or count the frame it forces directly."],
 "bullets": ["1 ≤ tasks.length ≤ 10⁴; uppercase letters; 0 ≤ n ≤ 100."],
 "example": "[A, A, A, B, B, B], n = 2 → 8\n[A, A, A, B, B, B], n = 0 → 6\n[A × 6, B…G once], n = 2 → 16",
 "example_note": "First: A B idle A B idle A B.",
 "approaches": [
  {"title": "Simulate with a max-heap and a cooldown queue", "time": "O(T log 26)", "space": "O(26)",
   "intuition": "each tick, run the task with the most copies left. If copies remain, it waits in a queue until tick + n, then rejoins the heap. Idle ticks happen when the heap is empty.",
   "steps": ["time += 1; pop the largest count, if any.", "Count &gt; 1 → queue (count − 1, time + n).", "Queue front ready at this time → back into the heap.", "Loop while either holds tasks."],
   "note": "T is the answer itself, at most tasks × (n + 1).",
   "code": """func leastInterval(_ tasks: [Character], _ n: Int) -> Int {
    var count: [Character: Int] = [:]
    for t in tasks { count[t, default: 0] += 1 }
    var ready = Heap<Int>(by: >)  // copies left, per letter
    for c in count.values { ready.push(c) }
    var cooling: [(left: Int, at: Int)] = [], head = 0
    var time = 0
    while !ready.isEmpty || head < cooling.count {
        time += 1
        if let c = ready.pop(), c > 1 {
            cooling.append((c - 1, time + n))
        }
        if head < cooling.count && cooling[head].at == time {
            ready.push(cooling[head].left); head += 1
        }
    }
    return time
}"""},
  {"title": "Count the frame the busiest task forces", "time": "O(n)", "space": "O(26)", "label_time": True,
   "intuition": "with top = highest count, there are top − 1 full blocks of n + 1 slots, plus a last row holding every letter that also has count top. If other tasks overflow the idle slots, no idling is needed and the answer is just tasks.count.",
   "steps": ["top = max count; ties = letters with that count.", "frame = (top − 1) · (n + 1) + ties.", "Return max(tasks.count, frame)."],
   "note": "O(tasks) to count; the formula itself is O(1).",
   "code": """func leastInterval(_ tasks: [Character], _ n: Int) -> Int {
    var count: [Character: Int] = [:]
    for t in tasks { count[t, default: 0] += 1 }
    let top = count.values.max()!
    let ties = count.values.filter { $0 == top }.count
    return max(tasks.count, (top - 1) * (n + 1) + ties)
}""",
   "why": "<b>Why max:</b> A _ _ A _ _ A needs (3 − 1) · 3 + 1 = 7 slots. Other letters fill the gaps; if there are more tasks than slots, extra columns are added and nothing idles, so the time is the task count."},
 ],
 "dry": {"intro": "[A, A, A, B, B, B], n = 2 · approach 1",
  "headers": ["time", "Runs", "Cooling (left, at)", "Ready after"],
  "rows": [["1","A (3)","(2, 3)","3"],["2","B (3)","(2, 3) (2, 4)",""],["3","idle","(2, 4)","2"],["4","A (2)","(1, 6)","2"],["5","B (2)","(1, 6) (1, 7)",""],["6","idle","(1, 7)","1"],["7, 8","A, B","","done → 8 ✓"]],
  "hit": 6},
 "side": [["Heap + queue", "O(T log 26)", "O(26)", "Shows the schedule"],
          ["Frame formula", "O(tasks)", "O(26)", "Default answer"]],
 "trigger": "Same item needs a gap of n → the <b>most frequent</b> item dictates the frame; simulate with heap + cooldown queue.",
 "edges": "n = 0 → tasks.count · several letters tie for top · more letters than gaps.",
 "related": "#767 Reorganize String · #358 Rearrange String k Distance Apart · #1405 Longest Happy String",
 "recall": "max(tasks.count, (top − 1) · (n + 1) + ties).",
}

_REORG_HEAP = {
 "title": "Max-heap: place the two most frequent", "time": "O(n log 26)", "space": "O(26)",
 "intuition": "pop the two letters with the most copies, write both, and push them back with one fewer. Two different letters per round can't be adjacent within the pair, and ties broken by letter keep the next pair from starting with the previous pair's second letter.",
 "steps": ["Heap of (count, letter): bigger count first, tie → smaller letter.", "While 2+: pop a, b; write a b; push back if copies remain.", "One left: count 1 → write it; more → \"\"."],
 "note": "The heap version generalises to \"k apart\" (#358).",
 "code": """func reorganizeString(_ s: String) -> String {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var h = Heap<(Int, Int)> { a, b in  // (count, letter)
        a.0 != b.0 ? a.0 > b.0 : a.1 < b.1
    }
    for (c, k) in count.enumerated() where k > 0 { h.push((k, c)) }
    var out: [UInt8] = []
    while h.count >= 2 {
        let a = h.pop()!, b = h.pop()!
        out += [UInt8(97 + a.1), UInt8(97 + b.1)]
        if a.0 > 1 { h.push((a.0 - 1, a.1)) }
        if b.0 > 1 { h.push((b.0 - 1, b.1)) }
    }
    if let last = h.pop() {
        if last.0 > 1 { return "" }  // can't separate the copies
        out.append(UInt8(97 + last.1))
    }
    return String(decoding: out, as: UTF8.self)
}"""}

def _reorganize():
    p = copy.deepcopy(next(x for x in hashing.PROBLEMS if x["id"] == "reorganize-string"))
    for a in p["approaches"]:
        a.pop("tier", None)
    p["approaches"].insert(1, _REORG_HEAP)
    p["tags"] = ["Counting", "Max-heap", "Greedy"]
    p["dry"]["intro"] = p["dry"]["intro"].replace("approach 2", "approach 3")
    p["side"] = [["26-slot scan", "O(26 · n)", "O(1)", "Greedy, no heap"],
                 ["Max-heap pairs", "O(n log 26)", "O(26)", "Generalises to k apart"],
                 ["Even indices first", "O(n)", "O(n)", "Default answer"]]
    return p

REORGANIZE = _reorganize()

HAPPY = {
 "id": "longest-happy-string", "lc": 1405, "title": "Longest Happy String", "diff": "Medium",
 "tags": ["Greedy", "Max-heap"], "tech": "Use the most plentiful letter unless it makes three in a row",
 "problem": ["Build the longest string using at most a 'a's, b 'b's and c 'c's with no \"aaa\", \"bbb\" or \"ccc\" inside. Return any longest one.",
             "Spend the most plentiful letter first, since it's the one most likely to be stranded. When it would make three in a row, put one copy of the next letter in between and try again."],
 "bullets": ["0 ≤ a, b, c ≤ 100; a + b + c &gt; 0."],
 "example": "a = 1, b = 1, c = 7 → \"ccaccbcc\"\na = 7, b = 1, c = 0 → \"aabaa\"",
 "example_note": "Other answers of the same length are fine.",
 "approaches": [
  {"title": "Sort the three counts every step", "time": "O(a + b + c)", "space": "O(a + b + c)",
   "intuition": "each step, sort the three counts and take the first letter that still has copies and wouldn't make three in a row.",
   "steps": ["Sort (count, letter) descending.", "First usable letter → append, decrement.", "None usable → done."],
   "note": "Sorting three items is constant time, so this is linear.",
   "code": """func longestDiverseString(_ a: Int, _ b: Int, _ c: Int) -> String {
    var left: [(n: Int, ch: Character)] = [(a, "a"), (b, "b"), (c, "c")]
    var out: [Character] = []
    while true {
        left.sort { $0.n > $1.n }
        var pick = -1
        for i in 0..<3 where left[i].n > 0 {
            let ch = left[i].ch, m = out.count
            if m >= 2 && out[m - 1] == ch && out[m - 2] == ch {
                continue  // would make three in a row
            }
            pick = i; break
        }
        if pick < 0 { return String(out) }
        out.append(left[pick].ch); left[pick].n -= 1
    }
}"""},
  {"title": "Max-heap: step aside when blocked", "time": "O(a + b + c)", "space": "O(1)",
   "intuition": "pop the most plentiful letter. If it's blocked, pop the second, write one of it, and push both back. If nothing else is left, stop.",
   "steps": ["Heap of (count, letter) with count &gt; 0.", "Top not blocked → write it, push back count − 1.", "Blocked → write the second instead; push both back.", "Blocked with no second → done."],
   "note": "The same rule as approach 1; the heap version scales to any alphabet.",
   "code": """func longestDiverseString(_ a: Int, _ b: Int, _ c: Int) -> String {
    var h = Heap<(Int, Character)> { $0.0 > $1.0 }
    let start: [(Int, Character)] = [(a, "a"), (b, "b"), (c, "c")]
    for (n, ch) in start where n > 0 { h.push((n, ch)) }
    var out: [Character] = []
    while let first = h.pop() {
        let m = out.count
        if m >= 2 && out[m - 1] == first.1 && out[m - 2] == first.1 {
            guard let second = h.pop() else { break }  // stuck
            out.append(second.1)
            if second.0 > 1 { h.push((second.0 - 1, second.1)) }
            h.push(first)  // retry it next round
        } else {
            out.append(first.1)
            if first.0 > 1 { h.push((first.0 - 1, first.1)) }
        }
    }
    return String(out)
}"""},
 ],
 "dry": {"intro": "a = 7, b = 1, c = 0 · approach 2",
  "headers": ["Heap", "Top", "Blocked?", "Write", "out"],
  "rows": [["a7 b1","a","no","a","a"],["a6 b1","a","no","a","aa"],["a5 b1","a","yes","b","aab"],["a5","a","no","a","aaba"],["a4","a","no","a","aabaa"],["a3","a","yes, no second","stop","aabaa ✓"]],
  "hit": 5, "mono": [4]},
 "side": [["Sort 3 each step", "O(n)", "O(n)", "Fine for 3 letters"],
          ["Max-heap", "O(n log σ)", "O(σ)", "Default answer"]],
 "trigger": "Build a string with a \"no run longer than r\" rule → greedy on the <b>most remaining</b>, sidestep with the runner-up.",
 "edges": "Two counts are zero → at most two copies · one huge count · all equal.",
 "related": "#767 Reorganize String · #621 Task Scheduler · #984 String Without AAA or BBB",
 "recall": "pop max; blocked → write the second, push both back; none → stop.",
}

SINGLE_CPU = {
 "id": "single-threaded-cpu", "lc": 1834, "title": "Single-Threaded CPU", "diff": "Medium",
 "tags": ["Sort + min-heap", "Simulation"], "tech": "Sort by arrival; among arrived tasks take (shortest, lowest index)",
 "problem": ["tasks[i] = [enqueueTime, processingTime]. A single CPU, when idle, picks the available task with the shortest processing time (ties → smaller index) and runs it to completion. If none is available, it waits. Return the order the tasks run in.",
             "Two orders interact: arrival time decides what's available, and processing time decides what runs. Sort by arrival and walk a pointer; keep what has arrived in a min-heap keyed by (processing time, index)."],
 "bullets": ["1 ≤ n ≤ 10⁵; times up to 10⁹, so the clock can reach 10¹⁴ (fits Int)."],
 "example": "[[1, 2], [2, 4], [3, 2], [4, 1]]\n→ [0, 2, 3, 1]\n[[7, 10], [7, 12], [7, 5],\n [7, 4], [7, 2]] → [4, 3, 2, 0, 1]",
 "example_note": "In the second, all arrive together, so shortest first.",
 "approaches": [
  {"title": "Scan every task at each decision", "time": "O(n²)", "space": "O(n)",
   "intuition": "each time the CPU is free, look through all tasks for the best available one; if none, jump the clock to the next arrival.",
   "steps": ["best = unrun task with enqueue ≤ time, smallest (processing, index).", "None → time = earliest unrun arrival.", "Run it: time += processing."],
   "note": "Tuples compare left to right, which handles the tie-break.",
   "code": """func getOrder(_ tasks: [[Int]]) -> [Int] {
    var done = [Bool](repeating: false, count: tasks.count)
    var time = 0, order: [Int] = []
    while order.count < tasks.count {
        var pick = -1
        for i in tasks.indices where !done[i] && tasks[i][0] <= time {
            if pick < 0 || (tasks[i][1], i) < (tasks[pick][1], pick) {
                pick = i
            }
        }
        if pick < 0 {  // idle: jump to the next arrival
            time = tasks.indices.filter { !done[$0] }
                .map { tasks[$0][0] }.min()!
            continue
        }
        done[pick] = true; order.append(pick)
        time += tasks[pick][1]
    }
    return order
}"""},
  {"title": "Sort by arrival + min-heap of (processing, index)", "time": "O(n log n)", "space": "O(n)",
   "intuition": "if nothing is waiting, jump the clock to the next arrival. Push everything that has arrived by now, pop the best, advance the clock by its processing time.",
   "steps": ["byStart = indices sorted by enqueue time.", "Heap empty and next arrival later → time = that arrival.", "Push arrivals ≤ time; pop (len, i); time += len."],
   "note": "Each task is pushed and popped once.",
   "code": """func getOrder(_ tasks: [[Int]]) -> [Int] {
    let byStart = tasks.indices.sorted { tasks[$0][0] < tasks[$1][0] }
    var h = Heap<(Int, Int)> { $0 < $1 }  // (processing, index)
    var time = 0, j = 0, order: [Int] = []
    while order.count < tasks.count {
        if h.isEmpty && time < tasks[byStart[j]][0] {
            time = tasks[byStart[j]][0]  // idle until next arrival
        }
        while j < byStart.count && tasks[byStart[j]][0] <= time {
            h.push((tasks[byStart[j]][1], byStart[j])); j += 1
        }
        let (len, i) = h.pop()!
        order.append(i); time += len
    }
    return order
}"""},
 ],
 "dry": {"intro": "[[1, 2], [2, 4], [3, 2], [4, 1]] · approach 2",
  "headers": ["time", "Pushed", "Heap (len, i)", "Run", "time after"],
  "rows": [["0 → 1","(2, 0)","(2, 0)","0","3"],["3","(4, 1) (2, 2)","(2, 2) (4, 1)","2","5"],["5","(1, 3)","(1, 3) (4, 1)","3","6"],["6","","(4, 1)","1","10 ✓"]],
  "hit": 3},
 "side": [["Scan each time", "O(n²)", "O(n)", "Brute force"],
          ["Sort + heap", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "Jobs arrive over time and a scheduler picks the best <b>available</b> one → sort by arrival, pointer + <b>min-heap</b>.",
 "edges": "Gaps where the CPU idles · equal processing times (index decides) · all arrive at once.",
 "related": "#1882 Process Tasks Using Servers · #2402 Meeting Rooms III · #1353 Maximum Number of Events That Can Be Attended",
 "recall": "idle → jump to next arrival; push arrived (len, i); pop; time += len.",
}

SERVERS = {
 "id": "process-tasks-using-servers", "lc": 1882, "title": "Process Tasks Using Servers", "diff": "Medium",
 "tags": ["Two heaps", "Simulation"], "tech": "Free servers by (weight, index); busy servers by (free time, weight, index)",
 "problem": ["Task j arrives at second j and takes tasks[j] seconds. Tasks are assigned in order to the free server with the smallest weight (ties → smaller index). If none is free, the task waits for the first server to free up. Return the server each task runs on.",
             "Two pools: free servers ordered by (weight, index), and busy servers ordered by when they free up. Before assigning, move every server whose time has come back into the free pool."],
 "bullets": ["1 ≤ n, m ≤ 2 · 10⁵; weights and times up to 2 · 10⁵."],
 "example": "servers = [3, 3, 2]\ntasks = [1, 2, 3, 2, 1, 2]\n→ [2, 2, 0, 2, 1, 2]",
 "example_note": "Task 5 waits until second 5, when all three are free again.",
 "approaches": [
  {"title": "Scan the servers for each task", "time": "O(m · n)", "space": "O(n)",
   "intuition": "keep freeAt per server. For each task the clock is max(j, previous assignment time); if all servers are busy, jump to the earliest freeAt. Then scan for the best free server.",
   "steps": ["time = max(time, j).", "All busy → time = min(freeAt).", "Best free (weight, index) → freeAt = time + len."],
   "note": "Tasks are assigned in order, so the clock never goes backwards.",
   "code": """func assignTasks(_ servers: [Int], _ tasks: [Int]) -> [Int] {
    var freeAt = [Int](repeating: 0, count: servers.count)
    var ans: [Int] = [], time = 0
    for (j, len) in tasks.enumerated() {
        time = max(time, j)
        if freeAt.allSatisfy({ $0 > time }) {
            time = freeAt.min()!  // wait for the first finisher
        }
        var pick = -1
        for s in servers.indices where freeAt[s] <= time {
            if pick < 0 || (servers[s], s) < (servers[pick], pick) {
                pick = s
            }
        }
        freeAt[pick] = time + len; ans.append(pick)
    }
    return ans
}"""},
  {"title": "Two heaps: free and busy", "time": "O((n + m) log n)", "space": "O(n)",
   "intuition": "free orders by (weight, index); busy orders by (free time, weight, index). For each task: set the clock, release every busy server finished by then, take the best free one.",
   "steps": ["time = max(time, j); free empty → time = busy.top's free time.", "Release busy servers with free time ≤ time.", "Pop free (w, i); push busy (time + len, w, i)."],
   "note": "Each assignment and release costs O(log n).",
   "code": """func assignTasks(_ servers: [Int], _ tasks: [Int]) -> [Int] {
    var free = Heap<(Int, Int)> { $0 < $1 }       // (weight, i)
    var busy = Heap<(Int, Int, Int)> { $0 < $1 }  // (at, w, i)
    for (i, w) in servers.enumerated() { free.push((w, i)) }
    var ans: [Int] = [], time = 0
    for (j, len) in tasks.enumerated() {
        time = max(time, j)
        if free.isEmpty { time = busy.top!.0 }  // wait
        while let b = busy.top, b.0 <= time {
            busy.pop(); free.push((b.1, b.2))
        }
        let (w, i) = free.pop()!
        busy.push((time + len, w, i)); ans.append(i)
    }
    return ans
}""",
   "why": "<b>Swift note:</b> tuples of Comparable values support <code>&lt;</code> up to six elements, comparing left to right, so <code>{ $0 &lt; $1 }</code> gives the (weight, index) tie-break for free."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Task j", "time", "Released", "Picked (w, i)", "Busy until"],
  "rows": [["0","0","","(2, 2)","1"],["1","1","server 2","(2, 2)","3"],["2","2","","(3, 0)","5"],["3","3","server 2","(2, 2)","5"],["4","4","","(3, 1)","5"],["5","5 (wait)","2, 0, 1","(2, 2)","7 ✓"]],
  "hit": 5},
 "side": [["Scan servers", "O(m · n)", "O(n)", "Brute force"],
          ["Two heaps", "O((n + m) log n)", "O(n)", "Default answer"]],
 "trigger": "Resources become busy until time t and are picked by a priority → <b>free heap + busy heap</b> keyed by release time.",
 "edges": "All servers busy (clock jumps) · equal weights · many servers freeing at the same time.",
 "related": "#2402 Meeting Rooms III · #1834 Single-Threaded CPU · #253 Meeting Rooms II",
 "recall": "time = max(time, j); free empty → jump; release busy ≤ time; pop free; push busy (time + len, w, i).",
}

STICKS = {
 "id": "minimum-cost-connect-sticks", "lc": 1167, "title": "Minimum Cost to Connect Sticks", "diff": "Medium",
 "tags": ["Min-heap", "Greedy", "Premium"], "tech": "Always join the two shortest (Huffman)",
 "problem": ["Joining sticks of lengths x and y costs x + y and makes one stick of length x + y. Return the minimum cost to join all sticks into one.",
             "A stick's length is paid again every time it's part of a join, so long sticks should be joined as late as possible. Always joining the two shortest is Huffman coding."],
 "bullets": ["1 ≤ sticks.length ≤ 10⁴; 1 ≤ sticks[i] ≤ 10⁴.", "LeetCode Premium problem."],
 "example": "[2, 4, 3] → 14\n[1, 8, 3, 5] → 30\n[5] → 0",
 "example_note": "First: 2 + 3 = 5 (cost 5), then 5 + 4 = 9 (cost 9).",
 "approaches": [
  {"title": "Sort every round", "time": "O(n² log n)", "space": "O(n)",
   "intuition": "sort descending, join the two at the end, append the result, repeat.",
   "steps": ["Sort descending.", "Pop the two shortest; cost += sum; append sum.", "Repeat until one stick."],
   "note": "Each round re-sorts nearly the same array.",
   "code": """func connectSticks(_ sticks: [Int]) -> Int {
    var s = sticks, cost = 0
    while s.count > 1 {
        s.sort(by: >)
        let a = s.removeLast(), b = s.removeLast()
        cost += a + b; s.append(a + b)
    }
    return cost
}"""},
  {"title": "Min-heap", "time": "O(n log n)", "space": "O(n)",
   "intuition": "pop the two shortest, pay their sum, push the joined stick back.",
   "steps": ["Push all.", "While 2+: joined = pop + pop; cost += joined; push joined."],
   "note": "The standard answer.",
   "code": """func connectSticks(_ sticks: [Int]) -> Int {
    var h = Heap<Int>(by: <), cost = 0
    for s in sticks { h.push(s) }
    while h.count > 1 {
        let joined = h.pop()! + h.pop()!
        cost += joined; h.push(joined)
    }
    return cost
}"""},
  {"title": "Sort once + two queues", "time": "O(n log n)", "space": "O(n)",
   "intuition": "joined sticks come out in non-decreasing order, so they form a second sorted queue. The next shortest is at the front of one of the two queues.",
   "steps": ["a = sticks sorted; b = joined sticks (append only).", "takeSmallest compares a[i] and b[j].", "n − 1 times: join two smallest, append to b."],
   "note": "After the sort, every step is O(1).",
   "code": """func connectSticks(_ sticks: [Int]) -> Int {
    let a = sticks.sorted()  // originals, ascending
    var b: [Int] = []        // joined sticks, also ascending
    var i = 0, j = 0, cost = 0
    func takeSmallest() -> Int {
        if j >= b.count || (i < a.count && a[i] <= b[j]) {
            i += 1; return a[i - 1]
        }
        j += 1; return b[j - 1]
    }
    for _ in 1..<a.count {
        let joined = takeSmallest() + takeSmallest()
        cost += joined; b.append(joined)
    }
    return cost
}"""},
 ],
 "dry": {"intro": "[1, 8, 3, 5] · approach 3",
  "headers": ["a front", "b", "Join", "cost"],
  "rows": [["1 3 5 8","","1 + 3 = 4","4"],["5 8","4","4 + 5 = 9","13"],["8","9","8 + 9 = 17","30 ✓"]],
  "hit": 2},
 "side": [["Sort each round", "O(n² log n)", "O(n)", "Brute force"],
          ["Min-heap", "O(n log n)", "O(n)", "Default answer"],
          ["Two queues", "O(n log n)", "O(n)", "O(n) after sorting"]],
 "trigger": "Merge items where each merge costs the combined size → <b>Huffman</b>: always combine the two smallest.",
 "edges": "One stick → 0 · all equal · large values (sum fits Int).",
 "related": "#1046 Last Stone Weight · #1000 Minimum Cost to Merge Stones · #2611 Mice and Cheese",
 "recall": "min-heap; joined = pop + pop; cost += joined; push joined.",
}

FURTHEST = {
 "id": "furthest-building-reach", "lc": 1642, "title": "Furthest Building You Can Reach", "diff": "Medium",
 "tags": ["Min-heap", "Greedy", "Binary search"], "tech": "Ladders go to the biggest climbs seen so far",
 "problem": ["Walk from building 0 to the right. Going down or level is free; climbing h needs h bricks or one ladder. Return the furthest index you can reach.",
             "A ladder is worth most on the tallest climb. Tentatively give every climb a ladder, keeping those climbs in a min-heap. When you run out of ladders, the smallest laddered climb switches to bricks."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ bricks ≤ 10⁹; 0 ≤ ladders ≤ n."],
 "example": "[4, 2, 7, 6, 9, 14, 12]\nbricks = 5, ladders = 1 → 4\n[4, 12, 2, 7, 3, 18, 20, 3, 19]\nbricks = 10, ladders = 2 → 7",
 "example_note": "First: bricks for 6 → 9 (3); the climb 9 → 14 can't be paid.",
 "approaches": [
  {"title": "Binary search on the answer", "time": "O(n log² n)", "space": "O(n)",
   "intuition": "reaching index t is possible if, giving ladders to the largest climbs before t, the rest cost at most bricks. Reachability is monotonic in t, so binary-search the furthest t.",
   "steps": ["canReach(t): sort climbs in 0…t, drop the ladders largest, sum the rest ≤ bricks?", "Binary-search the largest t with canReach(t)."],
   "note": "Re-sorts the climbs for every probe.",
   "code": """func furthestBuilding(
    _ heights: [Int], _ bricks: Int, _ ladders: Int
) -> Int {
    func canReach(_ t: Int) -> Bool {
        let climbs = (0..<t).map { heights[$0 + 1] - heights[$0] }
            .filter { $0 > 0 }.sorted()
        // ladders take the biggest climbs; bricks pay the rest
        return climbs.dropLast(ladders).reduce(0, +) <= bricks
    }
    var lo = 0, hi = heights.count - 1
    while lo < hi {
        let mid = (lo + hi + 1) / 2
        if canReach(mid) { lo = mid } else { hi = mid - 1 }
    }
    return lo
}"""},
  {"title": "Min-heap of laddered climbs", "time": "O(n log L)", "space": "O(L)",
   "intuition": "push every climb as if it used a ladder. If the heap holds more climbs than ladders, the smallest one pays in bricks instead. When bricks go negative, the current building is as far as you get.",
   "steps": ["d = next − current; skip if ≤ 0.", "Push d.", "count &gt; ladders → bricks −= pop; bricks &lt; 0 → return i."],
   "note": "L = number of ladders; the heap never holds more than L + 1 climbs.",
   "code": """func furthestBuilding(
    _ heights: [Int], _ bricks: Int, _ ladders: Int
) -> Int {
    var h = Heap<Int>(by: <)  // climbs currently on ladders
    var bricks = bricks
    for i in 0..<heights.count - 1 {
        let d = heights[i + 1] - heights[i]
        guard d > 0 else { continue }
        h.push(d)
        if h.count > ladders {  // smallest climb pays in bricks
            bricks -= h.pop()!
            if bricks < 0 { return i }
        }
    }
    return heights.count - 1
}"""},
 ],
 "dry": {"intro": "[4, 2, 7, 6, 9, 14, 12], bricks 5, ladders 1 · approach 2",
  "headers": ["i → i + 1", "Climb", "Heap", "Bricks pay", "Bricks left"],
  "rows": [["0 → 1","down","","","5"],["1 → 2","5","5","","5"],["2 → 3","down","5","","5"],["3 → 4","3","3 5 → keep 5","3","2"],["4 → 5","5","5 5 → keep 5","5","−3 → stop at 4 ✓"]],
  "hit": 4},
 "side": [["Binary search", "O(n log² n)", "O(n)", "Monotonic check"],
          ["Min-heap", "O(n log L)", "O(L)", "Default answer"]],
 "trigger": "A few \"free passes\" (ladders) should cover the biggest costs → <b>min-heap of size passes</b>, overflow pays.",
 "edges": "No climbs · ladders ≥ climbs · bricks = 0 · equal climbs.",
 "related": "#871 Minimum Number of Refueling Stops · #630 Course Schedule III · #1383 Maximum Performance of a Team",
 "recall": "push climb; if count &gt; ladders, bricks −= pop; bricks &lt; 0 → return i.",
}

TEAM = {
 "id": "maximum-performance-team", "lc": 1383, "title": "Maximum Performance of a Team", "diff": "Hard",
 "tags": ["Sort + min-heap", "Greedy"], "tech": "Fix the minimum efficiency; keep the k fastest so far",
 "problem": ["Pick at most k engineers. A team's performance is (sum of speeds) × (minimum efficiency). Return the maximum performance modulo 10⁹ + 7.",
             "Try each engineer as the one with the lowest efficiency. Everyone allowed alongside them has efficiency ≥ theirs, and from those you want the fastest. Sorting by efficiency descending makes \"allowed\" a growing prefix."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵; speed up to 10⁵; efficiency up to 10⁸.", "Maximise first, then take the modulo (the product fits Int)."],
 "example": "speed = [2, 10, 3, 1, 5, 8]\neff   = [5, 4, 3, 9, 7, 2]\nk = 2 → 60\nk = 3 → 68",
 "example_note": "k = 2: engineers 1 and 4, (10 + 5) × min(4, 7) = 60.",
 "approaches": [
  {"title": "Each engineer as the minimum, sort the rest", "time": "O(n² log n)", "space": "O(n)",
   "intuition": "for engineer i as the minimum, take i plus the k − 1 fastest among those with efficiency ≥ theirs.",
   "steps": ["Filter efficiency ≥ e[i], excluding i.", "Sort speeds descending; take k − 1.", "(speed[i] + sum) × e[i]; keep the best."],
   "note": "Teams smaller than k are covered because prefix(k − 1) takes what exists.",
   "code": """func maxPerformance(_ n: Int, _ speed: [Int],
                    _ efficiency: [Int], _ k: Int) -> Int {
    var best = 0
    for i in 0..<n {  // i has the team's minimum efficiency
        let others = (0..<n).filter {
            $0 != i && efficiency[$0] >= efficiency[i]
        }.map { speed[$0] }.sorted(by: >)
        let total = speed[i] + others.prefix(k - 1).reduce(0, +)
        best = max(best, total * efficiency[i])
    }
    return best % 1_000_000_007
}"""},
  {"title": "Sort by efficiency desc + min-heap of k speeds", "time": "O(n log n)", "space": "O(k)",
   "intuition": "walk engineers from most to least efficient. The current one has the lowest efficiency so far. Keep the k fastest seen in a min-heap with a running sum; evict the slowest when over k.",
   "steps": ["Sort indices by efficiency descending.", "Push speed; sum += speed; count &gt; k → sum −= pop.", "best = max(best, sum × efficiency[i])."],
   "note": "If the newcomer itself gets evicted, the value computed is only an underestimate of a team already counted.",
   "code": """func maxPerformance(_ n: Int, _ speed: [Int],
                    _ efficiency: [Int], _ k: Int) -> Int {
    let order = (0..<n).sorted { efficiency[$0] > efficiency[$1] }
    var h = Heap<Int>(by: <)  // team speeds, slowest on top
    var sum = 0, best = 0
    for i in order {
        h.push(speed[i]); sum += speed[i]
        if h.count > k { sum -= h.pop()! }  // drop the slowest
        best = max(best, sum * efficiency[i])
    }
    return best % 1_000_000_007
}"""},
 ],
 "dry": {"intro": "the example, k = 2 · approach 2",
  "headers": ["Engineer (s, e)", "Heap", "sum", "sum × e", "Best"],
  "rows": [["3 (1, 9)","1","1","9","9"],["4 (5, 7)","1 5","6","42","42"],["0 (2, 5)","2 5 (drop 1)","7","35","42"],["1 (10, 4)","5 10 (drop 2)","15","60","60"],["2 (3, 3)","5 10 (drop 3)","15","45","60"],["5 (8, 2)","8 10 (drop 5)","18","36","60 ✓"]],
  "hit": 3},
 "side": [["Each as minimum", "O(n² log n)", "O(n)", "Brute force"],
          ["Sort + heap", "O(n log n)", "O(k)", "Default answer"]],
 "trigger": "Score = (sum of one attribute) × (min of another), pick ≤ k → <b>sort by the min attribute desc + min-heap of size k</b> on the sum attribute.",
 "edges": "k = 1 → max of speed × efficiency · equal efficiencies · modulo only at the end.",
 "related": "#857 Minimum Cost to Hire K Workers · #2542 Maximum Subsequence Score · #502 IPO",
 "recall": "sort by efficiency desc; push speed, sum; over k → pop slowest; best = max(sum × e).",
}

HIRE = {
 "id": "minimum-cost-hire-k-workers", "lc": 857, "title": "Minimum Cost to Hire K Workers", "diff": "Hard",
 "tags": ["Sort + max-heap", "Greedy", "Ratios"], "tech": "The highest wage/quality ratio sets everyone's pay rate",
 "problem": ["Hire exactly k workers. Pay is proportional to quality within the group, and nobody may get less than their minimum wage. Return the least total cost.",
             "In a group, everyone is paid r × quality where r is the largest wage/quality ratio in the group (the \"captain\"). Cost = r × (sum of qualities). Fix the captain by walking ratios in increasing order and keep the k smallest qualities seen."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁴; quality and wage up to 10⁴.", "Answers within 10⁻⁵ are accepted."],
 "example": "quality = [10, 20, 5]\nwage    = [70, 50, 30], k = 2\n→ 105.0",
 "example_note": "Hire 0 and 2: ratio 7 → 70 + 35.",
 "approaches": [
  {"title": "Each worker as captain", "time": "O(n² log n)", "space": "O(n)",
   "intuition": "for captain c with ratio r, anyone with ratio ≤ r can join at rate r. Take the k smallest qualities among them.",
   "steps": ["r = wage[c] / quality[c].", "Qualities of workers with ratio ≤ r, sorted.", "At least k → r × (sum of the first k); keep the minimum."],
   "note": "If the captain isn't among the k picked, a cheaper captain covers that group anyway.",
   "code": """func mincostToHireWorkers(_ quality: [Int], _ wage: [Int],
                          _ k: Int) -> Double {
    let n = quality.count
    let ratio = (0..<n).map { Double(wage[$0]) / Double(quality[$0]) }
    var best = Double.infinity
    for c in 0..<n {
        let qs = (0..<n).filter { ratio[$0] <= ratio[c] }
            .map { quality[$0] }.sorted()
        guard qs.count >= k else { continue }
        best = min(best, ratio[c] * Double(qs.prefix(k).reduce(0, +)))
    }
    return best
}"""},
  {"title": "Sort by ratio + max-heap of qualities", "time": "O(n log n)", "space": "O(k)",
   "intuition": "walk workers by increasing ratio; the current one is the captain. Keep the k smallest qualities so far in a max-heap with a running sum; with exactly k, cost = ratio × sum.",
   "steps": ["Sort by wage/quality (cross-multiply to avoid division).", "Push quality; sum += q; over k → sum −= pop (largest).", "count == k → best = min(best, ratio × sum)."],
   "note": "The same pattern as #1383, with min and max swapped.",
   "code": """func mincostToHireWorkers(_ quality: [Int], _ wage: [Int],
                          _ k: Int) -> Double {
    let order = quality.indices.sorted {  // by wage / quality
        wage[$0] * quality[$1] < wage[$1] * quality[$0]
    }
    var h = Heap<Int>(by: >)  // group qualities, largest on top
    var sumQ = 0, best = Double.infinity
    for i in order {
        h.push(quality[i]); sumQ += quality[i]
        if h.count > k { sumQ -= h.pop()! }
        if h.count == k {
            let r = Double(wage[i]) / Double(quality[i])
            best = min(best, r * Double(sumQ))
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Worker (q, ratio)", "Heap", "sumQ", "Cost", "Best"],
  "rows": [["1 (20, 2.5)","20","20","",""],["2 (5, 6)","20 5","25","6 × 25 = 150","150"],["0 (10, 7)","10 5 (drop 20)","15","7 × 15 = 105","105 ✓"]],
  "hit": 2},
 "side": [["Each as captain", "O(n² log n)", "O(n)", "Brute force"],
          ["Sort + max-heap", "O(n log n)", "O(k)", "Default answer"]],
 "trigger": "Cost = (max of one value) × (sum of another) over exactly k → <b>sort by the max value + max-heap</b> keeping the smallest sums.",
 "edges": "k = 1 → the cheapest single wage · equal ratios · k = n.",
 "related": "#1383 Maximum Performance of a Team · #2542 Maximum Subsequence Score · #502 IPO",
 "recall": "sort by wage/quality; push quality; over k → pop largest; at k → best = min(ratio × sumQ).",
}

SCHEDULING = [TASK_SCHEDULER, REORGANIZE, HAPPY, SINGLE_CPU, SERVERS, STICKS, FURTHEST, TEAM, HIRE]
