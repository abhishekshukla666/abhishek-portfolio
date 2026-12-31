# Topic 14 · Queues (AlgoMaster AM-600). Tested in /home/claude/tests/q_ports.py.
# Swift has no built-in queue/deque: the notes use an Array plus a head index (front = q[head]).

RECENT = {
 "id": "number-of-recent-calls", "lc": 933, "title": "Number of Recent Calls", "diff": "Easy",
 "tags": ["Queue", "Sliding time window"], "tech": "Drop pings older than t − 3000",
 "problem": ["ping(t) records a request at time t (strictly increasing) and returns how many requests happened in [t − 3000, t].",
             "Old pings never come back into range, so they can leave from the front of a queue: first in, first out."],
 "bullets": ["1 ≤ t ≤ 10⁹; up to 10⁴ calls; t increases."],
 "example": "ping(1)    → 1\nping(100)  → 2\nping(3001) → 3\nping(3002) → 3",
 "example_note": "At 3002 the range is [2, 3002], so the ping at 1 drops out.",
 "approaches": [
  {"title": "Store everything, count each time", "time": "O(n) per call", "space": "O(n)",
   "intuition": "keep every ping and count the ones in range on each call.",
   "steps": ["Append t.", "Count pings ≥ t − 3000."],
   "note": "Recounts the whole history every time.",
   "code": """class RecentCounter {
    private var times: [Int] = []
    func ping(_ t: Int) -> Int {
        times.append(t)
        return times.filter { $0 >= t - 3000 }.count
    }
}"""},
  {"title": "Queue: drop from the front", "time": "Amortised O(1)", "space": "O(window)",
   "intuition": "append t at the back; pop from the front while the oldest ping is out of range. What's left is the answer.",
   "steps": ["q.append(t).", "While q[head] &lt; t − 3000: head += 1.", "Return count − head."],
   "note": "Every ping is added once and dropped once.",
   "code": """class RecentCounter {
    private var q: [Int] = [], head = 0  // q[head...] = live
    func ping(_ t: Int) -> Int {
        q.append(t)
        while q[head] < t - 3000 { head += 1 }  // too old
        return q.count - head
    }
}""",
   "why": "<b>Swift note:</b> <code>removeFirst()</code> on an Array is O(n). Moving a head index instead makes popping the front O(1); the old slots are simply never read again."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["t", "Dropped", "Live", "Returns"],
  "rows": [["1","","1","1"],["100","","1 100","2"],["3001","","1 100 3001","3"],["3002","1","100 3001 3002","3 ✓"]],
  "hit": 3},
 "side": [["Count all", "O(n) / call", "O(n)", "Simplest"],
          ["Queue", "O(1) amortised", "O(window)", "Default answer"]],
 "trigger": "\"How many events in the last T\" with increasing times → <b>queue</b>, drop from the front.",
 "edges": "Exactly t − 3000 counts · large gaps empty the queue.",
 "related": "#362 Design Hit Counter · #346 Moving Average from Data Stream",
 "recall": "append t; while front &lt; t − 3000 pop front; return size.",
}

MOVING_AVG = {
 "id": "moving-average-data-stream", "lc": 346, "title": "Moving Average from Data Stream", "diff": "Easy",
 "tags": ["Queue", "Running sum", "Premium"], "tech": "Running sum ± the value leaving",
 "problem": ["Given a window size, next(val) adds a number and returns the average of the last size numbers (or of all, while fewer have arrived).",
             "Keep a running sum: add the new value, subtract the one that falls out of the window."],
 "bullets": ["1 ≤ size ≤ 1000; up to 10⁴ calls.", "LeetCode Premium problem."],
 "example": "size = 3\nnext(1)  → 1.0\nnext(10) → 5.5\nnext(3)  → 4.667\nnext(5)  → 6.0",
 "example_note": "The last call averages 10, 3 and 5.",
 "approaches": [
  {"title": "Re-sum the last size values", "time": "O(size) per call", "space": "O(n)",
   "intuition": "store everything; average the suffix each time.",
   "steps": ["Append; sum the last size values."],
   "note": "Repeats work the running sum avoids.",
   "code": """class MovingAverage {
    private var vals: [Int] = []
    private let size: Int
    init(_ size: Int) { self.size = size }
    func next(_ val: Int) -> Double {
        vals.append(val)
        let window = vals.suffix(size)
        return Double(window.reduce(0, +)) / Double(window.count)
    }
}"""},
  {"title": "Queue + running sum", "time": "O(1)", "space": "O(n)",
   "intuition": "add val to the sum; if the window is over size, subtract the front value and drop it.",
   "steps": ["q.append(val); sum += val.", "Too big → sum −= q[head]; head += 1.", "sum / window count."],
   "note": "The head-index queue keeps old slots allocated.",
   "code": """class MovingAverage {
    private var q: [Int] = [], head = 0, sum = 0
    private let size: Int
    init(_ size: Int) { self.size = size }
    func next(_ val: Int) -> Double {
        q.append(val); sum += val
        if q.count - head > size {  // oldest leaves
            sum -= q[head]; head += 1
        }
        return Double(sum) / Double(q.count - head)
    }
}"""},
  {"title": "Circular buffer of size slots", "time": "O(1)", "space": "O(size)",
   "intuition": "a fixed ring of size slots: the slot being overwritten holds exactly the value leaving the window (0 while filling up).",
   "steps": ["sum += val − buf[i]; buf[i] = val.", "i = (i + 1) % size.", "count = min(count + 1, size)."],
   "note": "Memory stays at size, however long the stream runs.",
   "code": """class MovingAverage {
    private var buf: [Int], i = 0, count = 0, sum = 0
    init(_ size: Int) {
        buf = [Int](repeating: 0, count: size)
    }
    func next(_ val: Int) -> Double {
        sum += val - buf[i]  // drop what this slot held
        buf[i] = val
        i = (i + 1) % buf.count
        count = min(count + 1, buf.count)
        return Double(sum) / Double(count)
    }
}"""},
 ],
 "dry": {"intro": "size = 3 · approach 3",
  "headers": ["val", "buf", "sum", "Average"],
  "rows": [["1","1 0 0","1","1.0"],["10","1 10 0","11","5.5"],["3","1 10 3","14","4.667"],["5","5 10 3","18","6.0 ✓"]],
  "hit": 3},
 "side": [["Re-sum", "O(size)", "O(n)", "Simplest"],
          ["Queue + sum", "O(1)", "O(n)", "Clear"],
          ["Ring buffer", "O(1)", "O(size)", "Default answer"]],
 "trigger": "Fixed-size window over a stream → <b>running sum</b> + a queue or <b>ring buffer</b>.",
 "edges": "size = 1 · fewer values than size · negatives.",
 "related": "#933 Number of Recent Calls · #643 Maximum Average Subarray I · #622 Design Circular Queue",
 "recall": "sum += val − buf[i]; buf[i] = val; i = (i + 1) % size; average over min(count, size).",
}

TICKETS = {
 "id": "time-to-buy-tickets", "lc": 2073, "title": "Time Needed to Buy Tickets", "diff": "Easy",
 "tags": ["Queue", "Simulation", "Counting"], "tech": "People ahead buy up to t[k], behind up to t[k] − 1",
 "problem": ["People in a line want tickets[i] tickets. Each second, the front person buys one and, if they want more, goes to the back. Return when person k finishes.",
             "By the time k buys their last ticket, everyone ahead of k has had t[k] turns and everyone behind has had t[k] − 1, each capped at what they wanted."],
 "bullets": ["1 ≤ n ≤ 100; 1 ≤ tickets[i] ≤ 100."],
 "example": "[2, 3, 2], k = 2 → 6\n[5, 1, 1, 1], k = 0 → 8",
 "example_note": "In the second, the three 1s leave early.",
 "approaches": [
  {"title": "Simulate the line", "time": "O(n · t[k])", "space": "O(n)",
   "intuition": "go around the line, giving one ticket per turn to anyone who still needs one, until k is done.",
   "steps": ["Loop over people with tickets left.", "One ticket each; time += 1.", "Stop when k reaches 0."],
   "note": "Walking the array in rounds is the same as rotating a queue.",
   "code": """func timeRequiredToBuy(_ tickets: [Int], _ k: Int) -> Int {
    var t = tickets, time = 0
    while true {
        for i in t.indices where t[i] > 0 {
            t[i] -= 1; time += 1
            if i == k && t[i] == 0 { return time }
        }
    }
}"""},
  {"title": "Count each person's turns", "time": "O(n)", "space": "O(1)",
   "intuition": "person i ≤ k buys min(t[i], t[k]) times before k finishes; person i &gt; k buys min(t[i], t[k] − 1).",
   "steps": ["Sum the capped counts."],
   "note": "No simulation at all.",
   "code": """func timeRequiredToBuy(_ tickets: [Int], _ k: Int) -> Int {
    tickets.indices.reduce(0) { total, i in
        let cap = i <= k ? tickets[k] : tickets[k] - 1
        return total + min(tickets[i], cap)
    }
}"""},
 ],
 "dry": {"intro": "<code>[5, 1, 1, 1]</code>, k = 0 · approach 2",
  "headers": ["i", "t[i]", "cap", "Adds"],
  "rows": [["0","5","5","5"],["1","1","4","1"],["2","1","4","1"],["3","1","4","1 → 8 ✓"]],
  "hit": 3},
 "side": [["Simulate", "O(n · t[k])", "O(n)", "Literal"],
          ["Count turns", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Round-robin queue, \"when does X finish?\" → count <b>how many turns each person gets</b> before X's last.",
 "edges": "k first or last · t[k] = 1 · everyone wants 1.",
 "related": "#1823 Find the Winner of the Circular Game · #950 Reveal Cards In Increasing Order",
 "recall": "Σ min(t[i], i ≤ k ? t[k] : t[k] − 1).",
}

REVEAL = {
 "id": "reveal-cards-increasing", "lc": 950, "title": "Reveal Cards In Increasing Order", "diff": "Medium",
 "tags": ["Queue", "Simulation", "Sorting"], "tech": "Simulate the positions, not the cards",
 "problem": ["You reveal the top card, then move the next top card to the bottom, and repeat. Order the deck so that the revealed cards come out in increasing order.",
             "Run the reveal process on positions 0…n − 1 instead of cards: the order positions are revealed in is where the 1st, 2nd, 3rd… smallest cards must go."],
 "bullets": ["1 ≤ n ≤ 1000; values distinct."],
 "example": "[17,13,11,2,3,5,7]\n→ [2,13,3,11,5,17,7]",
 "example_note": "Revealing that deck gives 2, 3, 5, 7, 11, 13, 17.",
 "approaches": [
  {"title": "Run the process backwards", "time": "O(n²) with arrays", "space": "O(n)",
   "intuition": "start from the end (largest card alone) and undo each step: move the bottom card back to the top, then put the next smaller card on top.",
   "steps": ["Cards in decreasing order.", "Move last → front (undo \"to the bottom\").", "Insert the card at the front (undo \"reveal\")."],
   "note": "insert(at: 0) is O(n) on an Array; a real deque makes this O(n log n).",
   "code": """func deckRevealedIncreasing(_ deck: [Int]) -> [Int] {
    var d: [Int] = []
    for card in deck.sorted(by: >) {
        if let last = d.popLast() {
            d.insert(last, at: 0)  // undo "move to the bottom"
        }
        d.insert(card, at: 0)  // undo "reveal"
    }
    return d
}"""},
  {"title": "Queue of positions", "time": "O(n log n)", "space": "O(n)",
   "intuition": "a queue holds positions 0…n − 1. Each reveal takes the front position (it gets the next smallest card); then the next front position goes to the back.",
   "steps": ["q = 0…n − 1.", "For each card in sorted order: result[q.front] = card; pop.", "If positions remain: move the front to the back."],
   "note": "The simulation is exact; the sort dominates.",
   "code": """func deckRevealedIncreasing(_ deck: [Int]) -> [Int] {
    var q = Array(deck.indices), head = 0  // positions
    var result = deck
    for card in deck.sorted() {
        result[q[head]] = card; head += 1  // reveal
        if head < q.count {  // next one to the bottom
            q.append(q[head]); head += 1
        }
    }
    return result
}"""},
 ],
 "dry": {"intro": "4 cards <code>[a &lt; b &lt; c &lt; d]</code> · approach 2",
  "headers": ["Card", "Position", "Queue after"],
  "rows": [["a","0","2 3 1"],["b","2","1 3"],["c","1","3"],["d","3","→ deck [a, c, b, d] ✓"]],
  "hit": 3},
 "side": [["Reverse process", "O(n²) arrays", "O(n)", "Neat idea"],
          ["Position queue", "O(n log n)", "O(n)", "Default answer"]],
 "trigger": "\"Arrange so a fixed process outputs X\" → <b>simulate the process on positions</b>.",
 "edges": "n = 1 · n = 2 · already sorted input.",
 "related": "#1823 Find the Winner of the Circular Game · #2073 Time Needed to Buy Tickets",
 "recall": "q = positions; for sorted cards: result[pop] = card; move the next front to the back.",
}

WINNER = {
 "id": "winner-circular-game", "lc": 1823, "title": "Find the Winner of the Circular Game", "diff": "Medium",
 "tags": ["Josephus", "Queue", "Recurrence"], "tech": "w(m) = (w(m − 1) + k) % m",
 "problem": ["n friends sit in a circle, numbered 1…n. Counting k clockwise from the current friend (inclusive), the k-th one leaves; counting restarts from the next friend. Return the last one left.",
             "This is the Josephus problem. After one removal, the game is the same game with m − 1 people, just renumbered by an offset of k."],
 "bullets": ["1 ≤ k ≤ n ≤ 500.", "Follow-up: O(n) time, O(1) space."],
 "example": "n = 5, k = 2 → 3\n  leave: 2, 4, 1, 5\nn = 6, k = 5 → 1",
 "example_note": "Counting includes the friend you start on.",
 "approaches": [
  {"title": "Remove from an array", "time": "O(n²)", "space": "O(n)",
   "intuition": "keep the remaining friends; the next to leave is k − 1 places after the current index, wrapping.",
   "steps": ["i = (i + k − 1) % count.", "remove(at: i); the next count starts at i."],
   "note": "remove(at:) shifts the array.",
   "code": """func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var friends = Array(1...n), i = 0
    while friends.count > 1 {
        i = (i + k - 1) % friends.count
        friends.remove(at: i)  // the next round starts at i
    }
    return friends[0]
}"""},
  {"title": "Queue: pass k − 1 to the back, drop the k-th", "time": "O(n · k)", "space": "O(n · k)",
   "intuition": "the front of the queue is the current friend. Move k − 1 friends to the back, then the front leaves.",
   "steps": ["Repeat k − 1 times: move front to back.", "Pop the front.", "Until one remains."],
   "note": "Direct, but the head-index queue grows by k each round.",
   "code": """func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var q = Array(1...n), head = 0
    while q.count - head > 1 {
        for _ in 0..<(k - 1) {  // they survive this count
            q.append(q[head]); head += 1
        }
        head += 1  // the k-th friend leaves
    }
    return q[head]
}"""},
  {"title": "Josephus recurrence", "time": "O(n)", "space": "O(1)",
   "intuition": "with 1 person the (0-based) winner is 0. Adding a person shifts everyone by k: w(m) = (w(m − 1) + k) % m.",
   "steps": ["w = 0.", "For m in 2…n: w = (w + k) % m.", "Return w + 1."],
   "note": "No simulation: just renumbering.",
   "code": """func findTheWinner(_ n: Int, _ k: Int) -> Int {
    var winner = 0  // 0-based winner with one friend
    for m in stride(from: 2, through: n, by: 1) {
        winner = (winner + k) % m
    }
    return winner + 1
}"""},
 ],
 "dry": {"intro": "n = 5, k = 2 · approach 3",
  "headers": ["m", "w = (w + k) % m"],
  "rows": [["1","0"],["2","(0 + 2) % 2 = 0"],["3","(0 + 2) % 3 = 2"],["4","(2 + 2) % 4 = 0"],["5","(0 + 2) % 5 = 2 → friend 3 ✓"]],
  "hit": 4},
 "side": [["Array removal", "O(n²)", "O(n)", "Literal"],
          ["Queue", "O(n · k)", "O(n · k)", "Queue practice"],
          ["Recurrence", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Elimination every k-th around a circle → <b>Josephus</b>: w = (w + k) % m.",
 "edges": "n = 1 · k = 1 (last friend wins) · k ≥ n.",
 "related": "#390 Elimination Game · #950 Reveal Cards In Increasing Order",
 "recall": "w = 0; for m in 2…n: w = (w + k) % m; answer w + 1.",
}

FIRST_UNIQUE = {
 "id": "first-unique-number", "lc": 1429, "title": "First Unique Number", "diff": "Medium",
 "tags": ["Queue", "Hash map", "Lazy deletion"], "tech": "Pop non-unique values lazily from the front",
 "problem": ["Build a structure from an initial list with showFirstUnique() (the first value, in order, that appears exactly once, or −1) and add(value).",
             "Values only ever become non-unique, never unique again. So keep a queue of candidates and throw away stale ones from the front when you look."],
 "bullets": ["Up to 10⁵ values and 5 · 10⁴ calls.", "LeetCode Premium problem."],
 "example": "init [2, 3, 5]\nshow → 2\nadd(5); show → 2\nadd(2); show → 3\nadd(3); show → -1",
 "example_note": "After adding 3, every value is duplicated.",
 "approaches": [
  {"title": "Counts + scan the whole history", "time": "O(n) per show", "space": "O(n)",
   "intuition": "keep all values in order and a count per value; scan for the first count of 1.",
   "steps": ["add: append, count += 1.", "show: first value with count 1."],
   "note": "Each show can scan everything again.",
   "code": """class FirstUnique {
    private var all: [Int] = [], count: [Int: Int] = [:]
    init(_ nums: [Int]) { for x in nums { add(x) } }
    func showFirstUnique() -> Int {
        all.first { count[$0] == 1 } ?? -1
    }
    func add(_ value: Int) {
        all.append(value); count[value, default: 0] += 1
    }
}"""},
  {"title": "Queue of first appearances, lazy removal", "time": "Amortised O(1)", "space": "O(n)",
   "intuition": "only the first occurrence of a value is queued. show() pops from the front while the front's count has gone above 1; such a value never becomes unique again, so it's safe to drop.",
   "steps": ["add: count += 1; first time → enqueue.", "show: pop stale fronts; return the front or −1."],
   "note": "Each value is popped at most once in total.",
   "code": """class FirstUnique {
    private var q: [Int] = [], head = 0
    private var count: [Int: Int] = [:]
    init(_ nums: [Int]) { for x in nums { add(x) } }
    func showFirstUnique() -> Int {
        while head < q.count && count[q[head]]! > 1 {
            head += 1  // no longer unique: never again
        }
        return head < q.count ? q[head] : -1
    }
    func add(_ value: Int) {
        count[value, default: 0] += 1
        if count[value] == 1 { q.append(value) }
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "Queue (live part)", "Returns"],
  "rows": [["init","2 3 5",""],["show","2 3 5","2"],["add 5; show","2 3 5 (5 stale, not at front)","2"],["add 2; show","pop 2 → 3 5","3"],["add 3; show","pop 3, 5 → empty","−1 ✓"]],
  "hit": 4},
 "side": [["Scan history", "O(n) / show", "O(n)", "Simplest"],
          ["Lazy queue", "O(1) amortised", "O(n)", "Default answer"]],
 "trigger": "\"First item still satisfying X\" when items only ever stop satisfying X → <b>queue with lazy removal</b>.",
 "edges": "All duplicates (−1) · adding a brand-new value · repeated shows.",
 "related": "#387 First Unique Character in a String · #146 LRU Cache",
 "recall": "Enqueue on first sight; show pops fronts with count &gt; 1.",
}

CIRC_QUEUE = {
 "id": "design-circular-queue", "lc": 622, "title": "Design Circular Queue", "diff": "Medium",
 "tags": ["Design", "Ring buffer"], "tech": "head + count, indices mod k",
 "problem": ["Implement a fixed-capacity queue: enQueue, deQueue (both return success), Front, Rear (−1 if empty), isEmpty, isFull.",
             "A ring buffer: the slots are reused in a circle, so neither end ever has to shift."],
 "bullets": ["1 ≤ k ≤ 1000; up to 3000 calls."],
 "example": "k = 3\nenQueue 1, 2, 3 → true ×3\nenQueue 4 → false\nRear → 3; isFull → true\ndeQueue → true; enQueue 4\nRear → 4",
 "example_note": "After the deQueue, value 4 reuses the freed slot.",
 "approaches": [
  {"title": "Array with removeFirst", "time": "O(k) deQueue", "space": "O(k)",
   "intuition": "append at the back, removeFirst at the front, refuse when count == k.",
   "steps": ["Bounds check by count."],
   "note": "Shifts the whole array on every deQueue.",
   "code": """class MyCircularQueue {
    private var a: [Int] = []
    private let k: Int
    init(_ k: Int) { self.k = k }
    func enQueue(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.append(value); return true
    }
    func deQueue() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeFirst(); return true
    }
    func Front() -> Int { a.first ?? -1 }
    func Rear() -> Int { a.last ?? -1 }
    func isEmpty() -> Bool { a.isEmpty }
    func isFull() -> Bool { a.count == k }
}"""},
  {"title": "Ring buffer: head and count", "time": "O(1)", "space": "O(k)",
   "intuition": "head is the front's slot; the back is (head + count − 1) % k. enQueue writes at (head + count) % k; deQueue just moves head forward.",
   "steps": ["enQueue: buf[(head + count) % k] = v; count += 1.", "deQueue: head = (head + 1) % k; count −= 1.", "Full / empty from count."],
   "note": "Keeping count (rather than a tail index) avoids the full-vs-empty ambiguity.",
   "code": """class MyCircularQueue {
    private var buf: [Int], head = 0, count = 0
    init(_ k: Int) { buf = [Int](repeating: 0, count: k) }
    func enQueue(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        buf[(head + count) % buf.count] = value
        count += 1
        return true
    }
    func deQueue() -> Bool {
        guard !isEmpty() else { return false }
        head = (head + 1) % buf.count
        count -= 1
        return true
    }
    func Front() -> Int { isEmpty() ? -1 : buf[head] }
    func Rear() -> Int {
        isEmpty() ? -1 : buf[(head + count - 1) % buf.count]
    }
    func isEmpty() -> Bool { count == 0 }
    func isFull() -> Bool { count == buf.count }
}"""},
 ],
 "dry": {"intro": "k = 3 · approach 2",
  "headers": ["Call", "buf", "head", "count"],
  "rows": [["enQueue 1, 2, 3","1 2 3","0","3"],["enQueue 4","full → false","0","3"],["deQueue","1 2 3 (1 is stale)","1","2"],["enQueue 4","4 2 3","1","3 → Rear = buf[0] = 4 ✓"]],
  "hit": 3},
 "side": [["removeFirst", "O(k) deQueue", "O(k)", "Not circular"],
          ["Ring buffer", "O(1)", "O(k)", "Default answer"]],
 "trigger": "Fixed-capacity FIFO → <b>ring buffer</b> with head + count and % capacity.",
 "edges": "k = 1 · Front / Rear on empty · fill, empty, fill again.",
 "related": "#641 Design Circular Deque · #346 Moving Average from Data Stream",
 "recall": "write at (head + count) % k; pop moves head; rear at (head + count − 1) % k.",
}

CIRC_DEQUE = {
 "id": "design-circular-deque", "lc": 641, "title": "Design Circular Deque", "diff": "Medium",
 "tags": ["Design", "Ring buffer", "Deque"], "tech": "Front moves head back, rear grows count",
 "problem": ["Implement a fixed-capacity double-ended queue: insertFront, insertLast, deleteFront, deleteLast, getFront, getRear, isEmpty, isFull.",
             "The circular queue, plus operations at the other ends: inserting at the front moves head one step back around the ring."],
 "bullets": ["1 ≤ k ≤ 1000; up to 2000 calls."],
 "example": "k = 3\ninsertLast 1, 2 → true\ninsertFront 3 → true\ninsertFront 4 → false\ngetRear → 2; deleteLast\ninsertFront 4; getFront → 4",
 "example_note": "Front: 4 3 1 after the last insert.",
 "approaches": [
  {"title": "Array with insert(at: 0)", "time": "O(k) at the front", "space": "O(k)",
   "intuition": "an Array handles both ends, but front operations shift every element.",
   "steps": ["insertFront → insert(at: 0); deleteFront → removeFirst."],
   "note": "Correct; front operations are linear.",
   "code": """class MyCircularDeque {
    private var a: [Int] = []
    private let k: Int
    init(_ k: Int) { self.k = k }
    func insertFront(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.insert(value, at: 0); return true
    }
    func insertLast(_ value: Int) -> Bool {
        guard a.count < k else { return false }
        a.append(value); return true
    }
    func deleteFront() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeFirst(); return true
    }
    func deleteLast() -> Bool {
        guard !a.isEmpty else { return false }
        a.removeLast(); return true
    }
    func getFront() -> Int { a.first ?? -1 }
    func getRear() -> Int { a.last ?? -1 }
    func isEmpty() -> Bool { a.isEmpty }
    func isFull() -> Bool { a.count == k }
}"""},
  {"title": "Ring buffer with head and count", "time": "O(1)", "space": "O(k)",
   "intuition": "the same ring as #622. insertFront: head = (head − 1 + k) % k, write there. deleteLast: just count −= 1.",
   "steps": ["Front ops move head (back or forward).", "Rear ops change count only.", "Rear slot = (head + count − 1) % k."],
   "note": "Adding k before % keeps the index non-negative (Swift's % keeps the sign).",
   "code": """class MyCircularDeque {
    private var buf: [Int], head = 0, count = 0
    init(_ k: Int) { buf = [Int](repeating: 0, count: k) }
    private var k: Int { buf.count }
    func insertFront(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        head = (head - 1 + k) % k  // step back around the ring
        buf[head] = value; count += 1
        return true
    }
    func insertLast(_ value: Int) -> Bool {
        guard !isFull() else { return false }
        buf[(head + count) % k] = value; count += 1
        return true
    }
    func deleteFront() -> Bool {
        guard !isEmpty() else { return false }
        head = (head + 1) % k; count -= 1
        return true
    }
    func deleteLast() -> Bool {
        guard !isEmpty() else { return false }
        count -= 1
        return true
    }
    func getFront() -> Int { isEmpty() ? -1 : buf[head] }
    func getRear() -> Int {
        isEmpty() ? -1 : buf[(head + count - 1) % k]
    }
    func isEmpty() -> Bool { count == 0 }
    func isFull() -> Bool { count == k }
}"""},
 ],
 "dry": {"intro": "k = 3 · approach 2",
  "headers": ["Call", "buf", "head", "count"],
  "rows": [["insertLast 1, 2","1 2 _","0","2"],["insertFront 3","1 2 3","2","3"],["deleteLast","(2 dropped)","2","2"],["insertFront 4","1 4 3","1","3 → front 4 ✓"]],
  "hit": 3},
 "side": [["Array", "O(k) front", "O(k)", "Simplest"],
          ["Ring buffer", "O(1)", "O(k)", "Default answer"]],
 "trigger": "Fixed-capacity deque → ring buffer; <b>front insert = head − 1 (mod k)</b>.",
 "edges": "k = 1 · wrap-around at index 0 · mixed end operations.",
 "related": "#622 Design Circular Queue · #1670 Design Front Middle Back Queue · #239 Sliding Window Maximum",
 "recall": "insertFront: head = (head − 1 + k) % k; insertLast at (head + count) % k; deleteLast: count −= 1.",
}

SECRET = {
 "id": "people-aware-of-secret", "lc": 2327, "title": "Number of People Aware of a Secret", "diff": "Medium",
 "tags": ["Sliding window", "DP", "Queue of days"], "tech": "Sharers = learned in [d − forget + 1, d − delay]",
 "problem": ["Day 1: one person knows a secret. A person starts sharing delay days after learning (one new person per day) and forgets forget days after learning. How many know it at the end of day n? (mod 10⁹ + 7)",
             "Group people by the day they learned. On day d, the sharers are exactly those who learned between d − forget + 1 and d − delay: a window that slides forward one day at a time."],
 "bullets": ["2 ≤ n ≤ 1000; 1 ≤ delay &lt; forget ≤ n."],
 "example": "n = 6, delay = 2, forget = 4 → 5\nn = 4, delay = 1, forget = 3 → 6",
 "example_note": "A person forgets before sharing on day forget after learning.",
 "approaches": [
  {"title": "For each day, sum the sharers", "time": "O(n · forget)", "space": "O(n)",
   "intuition": "learned[d] = Σ learned[j] for the j that can share on day d. The answer is everyone who learned in the last forget days.",
   "steps": ["learned[1] = 1.", "learned[d] = Σ learned[j], j ∈ [d − forget + 1, d − delay].", "Sum learned over (n − forget, n]."],
   "note": "Recomputes overlapping windows.",
   "code": """func peopleAwareOfSecret(_ n: Int, _ delay: Int,
                         _ forget: Int) -> Int {
    let mod = 1_000_000_007
    var learned = [Int](repeating: 0, count: n + 1)
    learned[1] = 1
    for d in 2...n {
        for j in stride(from: max(1, d - forget + 1),
                        through: d - delay, by: 1) {
            learned[d] = (learned[d] + learned[j]) % mod
        }
    }
    return (max(1, n - forget + 1)...n)
        .reduce(0) { ($0 + learned[$1]) % mod }
}"""},
  {"title": "Running window of sharers", "time": "O(n)", "space": "O(n)",
   "intuition": "the sharer count changes by two groups per day: people from day d − delay start sharing, people from day d − forget forget. Keep it as a running sum.",
   "steps": ["share += learned[d − delay].", "share −= learned[d − forget].", "learned[d] = share."],
   "note": "Like a queue of day-groups: join at the back after delay, leave at the front after forget.",
   "code": """func peopleAwareOfSecret(_ n: Int, _ delay: Int,
                         _ forget: Int) -> Int {
    let mod = 1_000_000_007
    var learned = [Int](repeating: 0, count: n + 1)
    learned[1] = 1
    var share = 0  // people able to share today
    for d in 2...n {
        if d - delay >= 1 {  // they start sharing
            share = (share + learned[d - delay]) % mod
        }
        if d - forget >= 1 {  // they forget today
            share = (share - learned[d - forget] + mod) % mod
        }
        learned[d] = share
    }
    return (max(1, n - forget + 1)...n)
        .reduce(0) { ($0 + learned[$1]) % mod }
}"""},
 ],
 "dry": {"intro": "n = 6, delay = 2, forget = 4 · approach 2",
  "headers": ["Day", "+ start", "− forget", "share = learned[d]"],
  "rows": [["2","","","0"],["3","day 1 (1)","","1"],["4","day 2 (0)","","1"],["5","day 3 (1)","day 1 (1)","1"],["6","day 4 (1)","day 2 (0)","2"],["Answer","","","days 3…6: 1 + 1 + 1 + 2 = 5 ✓"]],
  "hit": 5},
 "side": [["Sum per day", "O(n · forget)", "O(n)", "Direct"],
          ["Running window", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Groups that join after a delay and leave after a lifetime → a <b>sliding window over days</b> with a running sum.",
 "edges": "delay = 1 · forget = n · the modulo on subtraction (+ mod).",
 "related": "#1871 Jump Game VII · #2244 Minimum Rounds to Complete All Tasks",
 "recall": "share += learned[d − delay] − learned[d − forget]; learned[d] = share; answer = last forget days.",
}

LONGEST_LIMIT = {
 "id": "longest-subarray-abs-diff-limit", "lc": 1438, "title": "Longest Continuous Subarray With Absolute Diff ≤ Limit", "diff": "Medium",
 "tags": ["Monotonic deque", "Sliding window"], "tech": "Two deques: window max and window min",
 "problem": ["Return the length of the longest subarray in which every pair differs by at most limit, i.e. max − min ≤ limit.",
             "A sliding window needs its max and min at every step. A decreasing deque gives the max at its front, an increasing deque gives the min."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ limit ≤ 10⁹."],
 "example": "[8, 2, 4, 7], limit 4  → 2\n[10,1,2,4,7,2], limit 5 → 4\n[4,2,2,2,4,4,2,2], limit 0 → 3",
 "example_note": "In the second, [2, 4, 7, 2] has max − min = 5.",
 "approaches": [
  {"title": "Every start, running max and min", "time": "O(n²)", "space": "O(1)",
   "intuition": "extend each start until max − min breaks the limit.",
   "steps": ["Track mx, mn while extending j.", "Break when mx − mn &gt; limit."],
   "note": "All-equal input makes every extension run to the end.",
   "code": """func longestSubarray(_ nums: [Int], _ limit: Int) -> Int {
    var best = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            if mx - mn > limit { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}"""},
  {"title": "Sliding window + max deque + min deque", "time": "O(n)", "space": "O(n)",
   "intuition": "maxQ holds indices with decreasing values (front = window max); minQ increasing (front = window min). While max − min is too big, move left and drop fronts that fell out.",
   "steps": ["Pop smaller values from maxQ's back, larger from minQ's back; push right.", "While nums[maxQ front] − nums[minQ front] &gt; limit: left += 1; drop fronts &lt; left.", "best = max(best, right − left + 1)."],
   "note": "Each index enters and leaves each deque once.",
   "code": """func longestSubarray(_ nums: [Int], _ limit: Int) -> Int {
    var maxQ: [Int] = [], minQ: [Int] = []  // indices
    var mh = 0, nh = 0, left = 0, best = 0  // front indices
    for (right, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(right); minQ.append(right)
        while nums[maxQ[mh]] - nums[minQ[nh]] > limit {
            left += 1  // shrink; drop fronts that left
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        best = max(best, right - left + 1)
    }
    return best
}""",
   "why": "<b>Swift note:</b> each deque is an Array with a front index (mh, nh): pop front = index += 1, pop back = removeLast() while count &gt; front."},
 ],
 "dry": {"intro": "<code>[8, 2, 4, 7]</code>, limit 4 · approach 2",
  "headers": ["right, x", "max / min", "Shrink", "Window, best"],
  "rows": [["0, 8","8 / 8","","[8], 1"],["1, 2","8 / 2","left → 1","[2], 1"],["2, 4","4 / 2","","[2, 4], 2"],["3, 7","7 / 2","left → 2","[4, 7], 2 ✓"]],
  "hit": 3, "mono": [1]},
 "side": [["All starts", "O(n²)", "O(1)", "Brute force"],
          ["Two deques", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Sliding window that needs its <b>max and min</b> → two monotonic deques.",
 "edges": "limit = 0 (equal runs) · single element · all equal.",
 "related": "#239 Sliding Window Maximum · #2762 Continuous Subarrays · #3578 Count Partitions With Max-Min Difference at Most K",
 "recall": "maxQ decreasing, minQ increasing; shrink while front difference &gt; limit; best = window size.",
}

CONT_SUBARRAYS = {
 "id": "continuous-subarrays", "lc": 2762, "title": "Continuous Subarrays", "diff": "Medium",
 "tags": ["Monotonic deque", "Sliding window", "Counting"], "tech": "Count windows ending at right",
 "problem": ["A subarray is continuous if every pair in it differs by at most 2. Count all continuous subarrays.",
             "For each right end, the valid starts are left…right, so add right − left + 1. The window itself is #1438 with limit 2."],
 "bullets": ["1 ≤ n ≤ 10⁵.", "The answer can exceed 32 bits."],
 "example": "[5, 4, 2, 4] → 8\n[1, 2, 3]    → 6",
 "example_note": "[5, 4, 2] fails: 5 − 2 = 3.",
 "approaches": [
  {"title": "Every start, stop when it breaks", "time": "O(n²)", "space": "O(1)",
   "intuition": "extend each start, counting until max − min &gt; 2.",
   "steps": ["Track mx, mn.", "Break on mx − mn &gt; 2; else count += 1."],
   "note": "All-equal arrays make it quadratic.",
   "code": """func continuousSubarrays(_ nums: [Int]) -> Int {
    var total = 0
    for i in nums.indices {
        var mx = nums[i], mn = nums[i]
        for j in i..<nums.count {
            mx = max(mx, nums[j]); mn = min(mn, nums[j])
            if mx - mn > 2 { break }
            total += 1
        }
    }
    return total
}"""},
  {"title": "Window with max / min deques, count per right", "time": "O(n)", "space": "O(n)",
   "intuition": "keep the longest valid window ending at right; every start inside it gives a valid subarray.",
   "steps": ["Maintain both deques as in #1438.", "Shrink while max − min &gt; 2.", "total += right − left + 1."],
   "note": "\"Count subarrays\" = sum of window sizes.",
   "code": """func continuousSubarrays(_ nums: [Int]) -> Int {
    var maxQ: [Int] = [], minQ: [Int] = []
    var mh = 0, nh = 0, left = 0, total = 0
    for (right, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(right); minQ.append(right)
        while nums[maxQ[mh]] - nums[minQ[nh]] > 2 {
            left += 1
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        total += right - left + 1  // starts left…right
    }
    return total
}"""},
 ],
 "dry": {"intro": "<code>[5, 4, 2, 4]</code> · approach 2",
  "headers": ["right, x", "Window", "Adds", "total"],
  "rows": [["0, 5","[5]","1","1"],["1, 4","[5, 4]","2","3"],["2, 2","[4, 2] (5 − 2 &gt; 2)","2","5"],["3, 4","[4, 2, 4]","3","8 ✓"]],
  "hit": 3},
 "side": [["All starts", "O(n²)", "O(1)", "Brute force"],
          ["Deques + count", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Count subarrays with max − min ≤ k → shrinkable window with <b>max / min deques</b>, add the window size.",
 "edges": "Single element · all equal (n(n + 1)/2) · alternating big jumps.",
 "related": "#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit · #3578 Count Partitions With Max-Min Difference at Most K · #713 Subarray Product Less Than K",
 "recall": "Same window as #1438 with limit 2; total += right − left + 1.",
}

COMPETITIVE = {
 "id": "most-competitive-subsequence", "lc": 1673, "title": "Find the Most Competitive Subsequence", "diff": "Medium",
 "tags": ["Monotonic stack", "Greedy"], "tech": "Pop bigger values while you can still afford it",
 "problem": ["Return the lexicographically smallest subsequence of nums of length k.",
             "Remove K Digits with numbers: you may drop n − k values. A smaller value pops bigger ones before it, as long as enough values remain."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵."],
 "example": "[3, 5, 2, 6], k = 2       → [2, 6]\n[2,4,3,3,5,4,9,6], k = 4  → [2, 3, 3, 4]",
 "example_note": "Smallest first value wins, then the next, and so on.",
 "approaches": [
  {"title": "Pick each position from a window", "time": "O(n · k)", "space": "O(k)",
   "intuition": "position p can use any index that still leaves enough values after it; choose the leftmost minimum there.",
   "steps": ["Window = start…n − remaining.", "Take its leftmost minimum; start = that index + 1."],
   "note": "Rescans a window for every output value.",
   "code": """func mostCompetitive(_ nums: [Int], _ k: Int) -> [Int] {
    var out: [Int] = [], start = 0
    for remaining in stride(from: k, to: 0, by: -1) {
        var best = start  // leftmost min that leaves enough
        for j in start...(nums.count - remaining)
        where nums[j] < nums[best] { best = j }
        out.append(nums[best]); start = best + 1
    }
    return out
}"""},
  {"title": "Increasing stack with a drop budget", "time": "O(n)", "space": "O(k)",
   "intuition": "drop = n − k values may be discarded. Each new value pops larger values from the stack while drops remain; then take the first k.",
   "steps": ["While drop &gt; 0 and top &gt; x: pop, drop −= 1.", "Push x.", "Return the first k."],
   "note": "Equivalent to \"pop while stack.count + remaining &gt; k\".",
   "code": """func mostCompetitive(_ nums: [Int], _ k: Int) -> [Int] {
    var stack: [Int] = [], drop = nums.count - k
    for x in nums {
        while drop > 0, let top = stack.last, top > x {
            stack.removeLast(); drop -= 1
        }
        stack.append(x)
    }
    return Array(stack.prefix(k))
}"""},
 ],
 "dry": {"intro": "<code>[3, 5, 2, 6]</code>, k = 2 · approach 2",
  "headers": ["x", "Popped", "drop left", "Stack"],
  "rows": [["3","","2","3"],["5","","2","3 5"],["2","5, 3","0","2"],["6","","0","2 6 ✓"]],
  "hit": 2},
 "side": [["Window min", "O(n · k)", "O(k)", "Greedy, slow"],
          ["Stack + budget", "O(n)", "O(k)", "Default answer"]],
 "trigger": "Smallest subsequence of length k → <b>monotonic stack</b> with a budget of n − k pops.",
 "edges": "k = n · k = 1 (the minimum) · duplicates.",
 "related": "#402 Remove K Digits · #316 Remove Duplicate Letters · #321 Create Maximum Number",
 "recall": "drop = n − k; pop bigger tops while drop &gt; 0; push; take first k.",
}

COUNT_PARTITIONS = {
 "id": "count-partitions-max-min-k", "lc": 3578, "title": "Count Partitions With Max-Min Difference at Most K", "diff": "Medium",
 "tags": ["DP", "Monotonic deque", "Prefix sum"], "tech": "dp[r + 1] = Σ dp[left…r]",
 "problem": ["Count the ways to cut nums into contiguous segments where every segment has max − min ≤ k, modulo 10⁹ + 7.",
             "dp[i] = ways to cut the first i values. The last segment ends at r and can start anywhere from left(r) to r, where left(r) is the sliding-window boundary. So dp[r + 1] is a range sum of dp."],
 "bullets": ["2 ≤ n ≤ 5 · 10⁴; 0 ≤ k ≤ 10⁹."],
 "example": "[9, 4, 1, 3, 7], k = 4 → 6\n[3, 3, 4], k = 0       → 2",
 "example_note": "[3, 3, 4] splits as [3][3][4] or [3, 3][4].",
 "approaches": [
  {"title": "For each end, extend the last segment left", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each r, walk l leftwards keeping max and min; while valid, add dp[l].",
   "steps": ["dp[0] = 1.", "For r: l = r down to 0 while mx − mn ≤ k: dp[r + 1] += dp[l]."],
   "note": "Quadratic for all-equal arrays.",
   "code": """func countPartitions(_ nums: [Int], _ k: Int) -> Int {
    let mod = 1_000_000_007, n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)
    dp[0] = 1  // empty prefix
    for r in 0..<n {
        var mx = nums[r], mn = nums[r]
        for l in stride(from: r, through: 0, by: -1) {
            mx = max(mx, nums[l]); mn = min(mn, nums[l])
            if mx - mn > k { break }
            dp[r + 1] = (dp[r + 1] + dp[l]) % mod
        }
    }
    return dp[n]
}"""},
  {"title": "Sliding window + prefix sums of dp", "time": "O(n)", "space": "O(n)",
   "intuition": "the valid starts for segment end r form one window [left, r], found with max / min deques. Their dp values are summed with a prefix array.",
   "steps": ["Window as in #1438 gives left.", "dp[r + 1] = pre[r + 1] − pre[left].", "pre[r + 2] = pre[r + 1] + dp[r + 1]."],
   "note": "pre[i] = dp[0] + … + dp[i − 1].",
   "code": """func countPartitions(_ nums: [Int], _ k: Int) -> Int {
    let mod = 1_000_000_007, n = nums.count
    var dp = [Int](repeating: 0, count: n + 1)
    var pre = [Int](repeating: 0, count: n + 2)
    dp[0] = 1; pre[1] = 1  // pre[i] = dp[0] + … + dp[i − 1]
    var maxQ: [Int] = [], minQ: [Int] = []
    var mh = 0, nh = 0, left = 0
    for (r, x) in nums.enumerated() {
        while maxQ.count > mh && nums[maxQ.last!] <= x {
            maxQ.removeLast()
        }
        while minQ.count > nh && nums[minQ.last!] >= x {
            minQ.removeLast()
        }
        maxQ.append(r); minQ.append(r)
        while nums[maxQ[mh]] - nums[minQ[nh]] > k {
            left += 1
            if maxQ[mh] < left { mh += 1 }
            if minQ[nh] < left { nh += 1 }
        }
        dp[r + 1] = (pre[r + 1] - pre[left] + mod) % mod
        pre[r + 2] = (pre[r + 1] + dp[r + 1]) % mod
    }
    return dp[n]
}"""},
 ],
 "dry": {"intro": "<code>[3, 3, 4]</code>, k = 0 · approach 2",
  "headers": ["r, x", "left", "dp[r + 1] = Σ dp[left…r]", "pre"],
  "rows": [["","","dp[0] = 1","1"],["0, 3","0","dp[0] = 1","1 2"],["1, 3","0","dp[0] + dp[1] = 2","1 2 4"],["2, 4","2","dp[2] = 2","→ 2 ✓"]],
  "hit": 3, "mono": [2]},
 "side": [["Extend left", "O(n²)", "O(n)", "Direct DP"],
          ["Window + prefix", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Count partitions where each piece satisfies a window condition → <b>dp over prefixes</b> + <b>sliding window</b> + <b>prefix sums</b>.",
 "edges": "k = 0 · whole array valid (2ⁿ⁻¹ ways) · the modulo.",
 "related": "#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit · #2762 Continuous Subarrays · #91 Decode Ways",
 "recall": "dp[0] = 1; window gives left; dp[r + 1] = pre[r + 1] − pre[left]; extend pre.",
}

WINDOW_MAX = {
 "id": "sliding-window-maximum", "lc": 239, "title": "Sliding Window Maximum", "diff": "Hard",
 "tags": ["Monotonic deque", "Sliding window"], "tech": "Deque of indices, values decreasing",
 "problem": ["Return the maximum of every window of size k as it slides from left to right.",
             "A value that has a bigger value after it in the window can never be the maximum again, so throw it away. What's left is decreasing, and its front is the answer."],
 "bullets": ["1 ≤ k ≤ n ≤ 10⁵."],
 "example": "[1,3,-1,-3,5,3,6,7], k = 3\n→ [3, 3, 5, 5, 6, 7]",
 "example_note": "6 windows for n = 8, k = 3.",
 "approaches": [
  {"title": "Max of every window", "time": "O(n · k)", "space": "O(1) extra",
   "intuition": "compute each window's max directly.",
   "steps": ["For each start: max of nums[i..&lt;i + k]."],
   "note": "10¹⁰ steps at the limits.",
   "code": """func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    (0...(nums.count - k)).map { i in
        nums[i..<(i + k)].max()!
    }
}"""},
  {"title": "Block prefix / suffix maxima", "time": "O(n)", "space": "O(n)",
   "intuition": "cut the array into blocks of k. Every window covers the end of one block and the start of the next: its max is suffixMax[i] combined with prefixMax[i + k − 1].",
   "steps": ["left[i] = max from the block start to i.", "right[i] = max from i to the block end.", "Answer = max(right[i], left[i + k − 1])."],
   "note": "No deque at all: two passes and a lookup.",
   "code": """func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    let n = nums.count
    var left = nums, right = nums  // within-block maxima
    for i in 1..<n where i % k != 0 {
        left[i] = max(left[i - 1], nums[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1)
    where (i + 1) % k != 0 {
        right[i] = max(right[i + 1], nums[i])
    }
    return (0...(n - k)).map { max(right[$0], left[$0 + k - 1]) }
}"""},
  {"title": "Monotonic deque", "time": "O(n)", "space": "O(n)",
   "intuition": "keep indices whose values decrease from front to back. A new value removes smaller ones from the back; the front leaves when it slides out of the window.",
   "steps": ["Pop back while nums[back] ≤ x; push i.", "Front ≤ i − k → pop front.", "i ≥ k − 1 → record nums[front]."],
   "note": "Each index is pushed and popped once.",
   "code": """func maxSlidingWindow(_ nums: [Int], _ k: Int) -> [Int] {
    var q: [Int] = [], head = 0  // indices, values falling
    var result: [Int] = []
    for (i, x) in nums.enumerated() {
        while q.count > head && nums[q.last!] <= x {
            q.removeLast()  // can never be a max again
        }
        q.append(i)
        if q[head] <= i - k { head += 1 }  // slid out
        if i >= k - 1 { result.append(nums[q[head]]) }
    }
    return result
}"""},
 ],
 "dry": {"intro": "<code>[1,3,-1,-3,5,3,6,7]</code>, k = 3 · approach 3",
  "headers": ["i, x", "Deque (values)", "Window max"],
  "rows": [["0–2","3 −1",  "3"],["3, −3","3 −1 −3","3"],["4, 5","5 (3 slid out, others popped)","5"],["5, 3","5 3","5"],["6, 6","6","6"],["7, 7","7","7 ✓"]],
  "hit": 2, "mono": [1]},
 "side": [["Per window", "O(n · k)", "O(1)", "Brute force"],
          ["Block maxima", "O(n)", "O(n)", "No deque"],
          ["Deque", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Max (or min) of every fixed window → <b>monotonic deque</b>.",
 "edges": "k = 1 · k = n · duplicates (pop on ≤) · negatives.",
 "related": "#1438 Longest Continuous Subarray With Absolute Diff ≤ Limit · #862 Shortest Subarray with Sum at Least K · #1696 Jump Game VI",
 "recall": "Pop back while ≤ x; push i; drop front if ≤ i − k; record front from i = k − 1.",
}

SHORTEST_K = {
 "id": "shortest-subarray-sum-k", "lc": 862, "title": "Shortest Subarray with Sum at Least K", "diff": "Hard",
 "tags": ["Prefix sum", "Monotonic deque"], "tech": "Increasing deque of prefix indices",
 "problem": ["Return the length of the shortest non-empty subarray with sum ≥ k, or −1. Values can be negative.",
             "Negatives break the usual sliding window. Use prefix sums: you want j − i minimal with pre[j] − pre[i] ≥ k. Keep candidate starts i in a deque with increasing prefix values."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁵ ≤ nums[i] ≤ 10⁵; 1 ≤ k ≤ 10⁹."],
 "example": "[1], k = 1        → 1\n[1, 2], k = 4     → -1\n[2, -1, 2], k = 3 → 3",
 "example_note": "With negatives, a longer window can have a bigger sum than a shorter one inside it.",
 "approaches": [
  {"title": "Every start, first end that reaches k", "time": "O(n²)", "space": "O(1)",
   "intuition": "for each start, add values until the sum reaches k.",
   "steps": ["Running sum from i.", "First j with sum ≥ k → j − i + 1."],
   "note": "Too slow for 10⁵.",
   "code": """func shortestSubarray(_ nums: [Int], _ k: Int) -> Int {
    var best = Int.max
    for i in nums.indices {
        var s = 0
        for j in i..<nums.count {
            s += nums[j]
            if s >= k { best = min(best, j - i + 1); break }
        }
    }
    return best == Int.max ? -1 : best
}"""},
  {"title": "Prefix sums + increasing deque", "time": "O(n)", "space": "O(n)",
   "intuition": "for each end j: while the front start gives sum ≥ k, record it and pop it (a later j can't do better with that start). Then pop from the back any start whose prefix ≥ pre[j]: j is a later and lower start, always better.",
   "steps": ["pre[0] = 0; pre[i + 1] = pre[i] + nums[i].", "Front: pre[j] − pre[front] ≥ k → record, pop.", "Back: pre[back] ≥ pre[j] → pop.", "Push j."],
   "note": "Both pops are safe for different reasons: answered, or dominated.",
   "code": """func shortestSubarray(_ nums: [Int], _ k: Int) -> Int {
    var pre = [0]
    for x in nums { pre.append(pre.last! + x) }
    var q: [Int] = [], head = 0, best = Int.max
    for j in pre.indices {
        while q.count > head && pre[j] - pre[q[head]] >= k {
            best = min(best, j - q[head])  // answered
            head += 1
        }
        while q.count > head && pre[q.last!] >= pre[j] {
            q.removeLast()  // j is a later, lower start
        }
        q.append(j)
    }
    return best == Int.max ? -1 : best
}"""},
 ],
 "dry": {"intro": "<code>[2, −1, 2]</code>, k = 3 · approach 2",
  "headers": ["j", "pre[j]", "Answered", "Deque (pre)"],
  "rows": [["0","0","","0"],["1","2","","0 2"],["2","1","","0 1 (2 popped)"],["3","3","3 − 0 ≥ 3 → length 3","1 3 → 3 ✓"]],
  "hit": 3},
 "side": [["All starts", "O(n²)", "O(1)", "Brute force"],
          ["Prefix + deque", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Shortest subarray with sum ≥ k <b>with negatives</b> → prefix sums + <b>increasing deque</b> of starts.",
 "edges": "No answer (−1) · a single element ≥ k · all negative.",
 "related": "#209 Minimum Size Subarray Sum · #239 Sliding Window Maximum · #1499 Max Value of Equation",
 "recall": "Front: while pre[j] − pre[front] ≥ k record and pop; back: pop while pre[back] ≥ pre[j]; push j.",
}

MAX_EQUATION = {
 "id": "max-value-of-equation", "lc": 1499, "title": "Max Value of Equation", "diff": "Hard",
 "tags": ["Monotonic deque", "Sliding window", "Rewrite"], "tech": "(yᵢ − xᵢ) + (yⱼ + xⱼ)",
 "problem": ["Points are sorted by x. Return the maximum of yᵢ + yⱼ + |xᵢ − xⱼ| over pairs i &lt; j with xⱼ − xᵢ ≤ k.",
             "Since xⱼ ≥ xᵢ, the value is (yᵢ − xᵢ) + (yⱼ + xⱼ). For each j, you want the largest yᵢ − xᵢ among points within distance k behind it: a sliding window maximum."],
 "bullets": ["2 ≤ n ≤ 10⁵; at least one valid pair exists.", "x strictly increasing."],
 "example": "[[1,3],[2,0],[5,10],[6,-10]]\nk = 1 → 4\n[[0,0],[3,0],[9,2]], k = 3 → 3",
 "example_note": "First: points 1 and 2 give 3 + 0 + 1 = 4.",
 "approaches": [
  {"title": "Pairs within distance k", "time": "O(n · w)", "space": "O(1)",
   "intuition": "for each j, look back while xⱼ − xᵢ ≤ k.",
   "steps": ["Scan i = j − 1 down; stop when too far.", "Track the best value."],
   "note": "w = points within k: up to n.",
   "code": """func findMaxValueOfEquation(_ points: [[Int]],
                            _ k: Int) -> Int {
    var best = Int.min
    for j in points.indices {
        for i in stride(from: j - 1, through: 0, by: -1) {
            let dx = points[j][0] - points[i][0]
            if dx > k { break }
            best = max(best, points[i][1] + points[j][1] + dx)
        }
    }
    return best
}"""},
  {"title": "Deque of the best yᵢ − xᵢ in range", "time": "O(n)", "space": "O(n)",
   "intuition": "keep indices with decreasing yᵢ − xᵢ. For each j: drop fronts more than k behind; the front gives the best partner; then insert j, removing worse values from the back.",
   "steps": ["Pop front while xⱼ − x_front &gt; k.", "Front exists → best = max(best, y − x of front + yⱼ + xⱼ).", "Pop back while its y − x ≤ yⱼ − xⱼ; push j."],
   "note": "Query before inserting j, because i must be strictly before j.",
   "code": """func findMaxValueOfEquation(_ points: [[Int]],
                            _ k: Int) -> Int {
    func key(_ i: Int) -> Int { points[i][1] - points[i][0] }
    var q: [Int] = [], head = 0, best = Int.min  // key falling
    for (j, p) in points.enumerated() {
        let xj = p[0], yj = p[1]
        while q.count > head && xj - points[q[head]][0] > k {
            head += 1  // too far behind
        }
        if q.count > head { best = max(best, key(q[head]) + yj + xj) }
        while q.count > head && key(q.last!) <= yj - xj {
            q.removeLast()
        }
        q.append(j)
    }
    return best
}"""},
 ],
 "dry": {"intro": "<code>[[1,3],[2,0],[5,10],[6,−10]]</code>, k = 1 · approach 2",
  "headers": ["j (x, y)", "Front (y − x)", "Value", "best"],
  "rows": [["0 (1, 3)","none","","−∞"],["1 (2, 0)","0 (2)","2 + 0 + 2 = 4","4"],["2 (5, 10)","all too far","","4"],["3 (6, −10)","2 (5)","5 − 10 + 6 = 1","4 ✓"]],
  "hit": 1},
 "side": [["Look back", "O(n · w)", "O(1)", "Small windows"],
          ["Deque", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Maximise f(i) + g(j) with j − i limited → <b>sliding window max of f</b> (deque).",
 "edges": "Only one valid pair · equal keys · large negative y.",
 "related": "#239 Sliding Window Maximum · #862 Shortest Subarray with Sum at Least K · #1425 Constrained Subsequence Sum",
 "recall": "Value = (yᵢ − xᵢ) + (yⱼ + xⱼ); deque max of yᵢ − xᵢ within k; query, then insert j.",
}

SIMULATION = [RECENT, MOVING_AVG, TICKETS, REVEAL, WINNER, FIRST_UNIQUE, CIRC_QUEUE, CIRC_DEQUE, SECRET]
DEQUE = [LONGEST_LIMIT, CONT_SUBARRAYS, COMPETITIVE, COUNT_PARTITIONS, WINDOW_MAX, SHORTEST_K, MAX_EQUATION]

TOPIC = {
    "num": "14",
    "name": "Queues",
    "slug": "queues",
    "lead": "A queue serves things in arrival order: first in, first out. Use it for <b>simulations</b> (lines, rounds, time windows), <b>fixed-capacity buffers</b>, and, as a <b>monotonic deque</b>, for the max or min of a sliding window in O(1) per step. Swift has no built-in queue or deque, so these notes use an Array with a head index: pop front = <code>head += 1</code>, pop back = <code>removeLast()</code>. <code>removeFirst()</code> is O(n).",
    "subtopics": [
        {"name": "Queue Simulation and Design",
         "spot": "lines, rounds, \"the last T seconds\", fixed-size buffers, or anything served in arrival order.",
         "move": "append at the back, consume from the front with a head index, or use a ring buffer (head + count, indices mod capacity).",
         "template": """var q: [Int] = [], head = 0
q.append(x)              // enqueue
let front = q[head]      // peek
head += 1                // dequeue, O(1)
let size = q.count - head
// ring: buf[(head + count) % k]""",
         "ids": [p["id"] for p in SIMULATION]},
        {"name": "Monotonic Deque",
         "spot": "the max or min of a sliding window, or the best candidate within a distance.",
         "move": "keep indices whose values stay sorted: pop the back when the new value beats it, pop the front when it leaves the window. The front is the answer.",
         "template": """for (i, x) in a.enumerated() {
    while q.count > head
          && a[q.last!] <= x {
        q.removeLast()
    }
    q.append(i)
    if q[head] <= i - k { head += 1 }
    // a[q[head]] = window max
}""",
         "ids": [p["id"] for p in DEQUE]},
    ],
}

PROBLEMS = SIMULATION + DEQUE
