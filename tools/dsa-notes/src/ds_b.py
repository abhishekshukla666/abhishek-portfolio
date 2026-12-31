# Topic 22 · Data Structure Design, part B: caches, frequency structures, complex systems (10 problems).
# Tested in /home/claude/tests/ds_ports.py. Heap<T> is the struct from topic 19.

LRU = {
 "id": "lru-cache", "lc": 146, "title": "LRU Cache", "diff": "Medium",
 "tags": ["Hash map", "Doubly linked list"], "tech": "Map for lookup, list for recency order",
 "problem": ["A cache with a fixed capacity. get(key) returns the value or −1; put(key, value) inserts or updates. Both count as a use. When full, put evicts the least recently used key. Both must run in O(1).",
             "Two jobs, two structures: a dictionary finds a key's node in O(1), and a doubly linked list keeps nodes in recency order so a node can be moved to the front, or the oldest removed from the back, in O(1)."],
 "bullets": ["1 ≤ capacity ≤ 3000; up to 2 · 10⁵ calls."],
 "example": "LRUCache(2)\nput(1, 1); put(2, 2)\nget(1) → 1\nput(3, 3)   // evicts 2\nget(2) → −1\nput(4, 4)   // evicts 1\nget(1) → −1; get(3) → 3; get(4) → 4",
 "example_note": "get(1) made key 1 recent, so key 2 was the one to go.",
 "approaches": [
  {"title": "Dictionary + array of keys in use order", "time": "O(n) per call", "space": "O(n)",
   "intuition": "order lists keys from least to most recent. A use moves the key to the end; eviction removes the first.",
   "steps": ["get: missing → −1; else touch(key).", "put: new key and full → evict order.removeFirst().", "touch: remove the key from order, append it."],
   "note": "firstIndex(of:) and removal shift the array: O(capacity).",
   "code": """class LRUCache {
    private var vals: [Int: Int] = [:]
    private var order: [Int] = []  // least recent first
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }
    func get(_ key: Int) -> Int {
        guard let v = vals[key] else { return -1 }
        touch(key); return v
    }
    func put(_ key: Int, _ value: Int) {
        if vals[key] == nil && vals.count == cap {
            vals[order.removeFirst()] = nil  // evict the LRU key
        }
        vals[key] = value; touch(key)
    }
    private func touch(_ key: Int) {
        if let i = order.firstIndex(of: key) { order.remove(at: i) }
        order.append(key)
    }
}"""},
  {"title": "Dictionary + doubly linked list with sentinels", "time": "O(1)", "space": "O(capacity)",
   "intuition": "head.next is the most recent node, tail.prev the least recent. A use unlinks the node and pushes it after head; eviction unlinks tail.prev and deletes its key from the map.",
   "steps": ["get: node → move to front → value.", "put existing: update, move to front.", "put new: full → drop tail.prev; then insert at front."],
   "note": "Nodes store their key so eviction can delete it from the map.",
   "code": """final class Node {
    let key: Int
    var val: Int
    var next: Node?
    weak var prev: Node?  // weak: no reference cycles
    init(_ key: Int, _ val: Int) { self.key = key; self.val = val }
}

class LRUCache {
    private var map: [Int: Node] = [:]
    private let head = Node(0, 0), tail = Node(0, 0)  // sentinels
    private let cap: Int
    init(_ capacity: Int) {
        cap = capacity
        head.next = tail; tail.prev = head
    }
    func get(_ key: Int) -> Int {
        guard let node = map[key] else { return -1 }
        unlink(node); pushFront(node)
        return node.val
    }
    func put(_ key: Int, _ value: Int) {
        if let node = map[key] {
            node.val = value; unlink(node); pushFront(node)
            return
        }
        if map.count == cap, let lru = tail.prev {  // evict
            unlink(lru); map[lru.key] = nil
        }
        let node = Node(key, value)
        map[key] = node; pushFront(node)
    }
    private func unlink(_ n: Node) {
        n.prev?.next = n.next; n.next?.prev = n.prev
    }
    private func pushFront(_ n: Node) {  // most recent
        n.next = head.next; n.prev = head
        head.next?.prev = n; head.next = n
    }
}""",
   "why": "<b>Why sentinels:</b> the dummy head and tail mean every real node always has a prev and a next, so unlink and pushFront need no special cases for an empty list or the ends."},
 ],
 "dry": {"intro": "capacity 2 · approach 2 (list from most recent)",
  "headers": ["Call", "List", "Evicted", "Returns"],
  "rows": [["put(1), put(2)","2 1","",""],["get(1)","1 2","","1"],["put(3)","3 1","2",""],["get(2)","3 1","","−1"],["put(4)","4 3","1",""],["get(1), get(3), get(4)","4 3","","−1, 3, 4 ✓"]],
  "hit": 5},
 "side": [["Map + key array", "O(n)", "O(n)", "Small capacity"],
          ["Map + linked list", "O(1)", "O(capacity)", "Default answer"]],
 "trigger": "O(1) lookup <b>and</b> O(1) reordering → hash map pointing into a <b>doubly linked list</b>.",
 "edges": "Capacity 1 · put on an existing key (no eviction) · get of a missing key.",
 "related": "#460 LFU Cache · #432 All O`one Data Structure · #1472 Design Browser History",
 "recall": "map key → node; use = unlink + push front; evict tail.prev and delete its key.",
}

LFU = {
 "id": "lfu-cache", "lc": 460, "title": "LFU Cache", "diff": "Hard",
 "tags": ["Hash map", "Linked list per frequency"], "tech": "One recency list per use count, plus minFreq",
 "problem": ["Like LRU Cache, but when full, evict the least <b>frequently</b> used key; among keys with the same count, the least recently used. get and put count as uses and must be O(1).",
             "Group nodes by use count: lists[f] is a recency list of keys used f times. A use moves a node from list f to list f + 1. Track minFreq, the smallest non-empty count; eviction takes the oldest node of lists[minFreq]."],
 "bullets": ["1 ≤ capacity ≤ 10⁴; up to 2 · 10⁵ calls."],
 "example": "LFUCache(2)\nput(1, 1); put(2, 2)\nget(1) → 1\nput(3, 3)   // evicts 2\nget(2) → −1; get(3) → 3\nput(4, 4)   // evicts 1\nget(1) → −1; get(3) → 3; get(4) → 4",
 "example_note": "Keys 1 and 3 both have count 2 before put(4); 1 was used longer ago.",
 "approaches": [
  {"title": "Store (value, count, last use); scan to evict", "time": "get O(1), put O(n)", "space": "O(capacity)",
   "intuition": "keep each key's count and last-use tick. Eviction finds the minimum (count, tick).",
   "steps": ["Use: count += 1; tick += 1; used = tick.", "Full put of a new key: remove min (count, used).", "Insert (value, 1, tick)."],
   "note": "Simple and correct, but eviction is linear.",
   "code": """class LFUCache {
    private var entry: [Int: (val: Int, freq: Int, used: Int)] = [:]
    private var tick = 0
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }
    func get(_ key: Int) -> Int {
        guard var e = entry[key] else { return -1 }
        tick += 1; e.freq += 1; e.used = tick; entry[key] = e
        return e.val
    }
    func put(_ key: Int, _ value: Int) {
        tick += 1
        if var e = entry[key] {
            e.val = value; e.freq += 1; e.used = tick
            entry[key] = e; return
        }
        if entry.count == cap {  // rarest, then least recent
            let victim = entry.min {
                ($0.value.freq, $0.value.used) < ($1.value.freq, $1.value.used)
            }!.key
            entry[victim] = nil
        }
        entry[key] = (value, 1, tick)
    }
}"""},
  {"title": "Map of nodes + a linked list per frequency", "time": "O(1)", "space": "O(capacity)",
   "intuition": "nodes[key] finds the node; lists[f] holds nodes used f times, newest first. bump moves a node from f to f + 1 and raises minFreq if list f just emptied. A new key always has count 1, so minFreq resets to 1.",
   "steps": ["get / update: bump(node).", "New key, full: remove lists[minFreq].oldest.", "Insert into lists[1]; minFreq = 1."],
   "note": "Each list reuses the sentinel trick from LRU Cache.",
   "code": """final class Node {
    let key: Int
    var val: Int, freq = 1
    var next: Node?
    weak var prev: Node?
    init(_ key: Int, _ val: Int) { self.key = key; self.val = val }
}

final class List {  // doubly linked, newest at the front
    let head = Node(0, 0), tail = Node(0, 0)
    var count = 0
    init() { head.next = tail; tail.prev = head }
    var oldest: Node { tail.prev! }
    func pushFront(_ n: Node) {
        n.next = head.next; n.prev = head
        head.next?.prev = n; head.next = n; count += 1
    }
    func remove(_ n: Node) {
        n.prev?.next = n.next; n.next?.prev = n.prev; count -= 1
    }
}

class LFUCache {
    private var nodes: [Int: Node] = [:]
    private var lists: [Int: List] = [:]  // use count → nodes
    private var minFreq = 0
    private let cap: Int
    init(_ capacity: Int) { cap = capacity }

    func get(_ key: Int) -> Int {
        guard let n = nodes[key] else { return -1 }
        bump(n); return n.val
    }
    func put(_ key: Int, _ value: Int) {
        if let n = nodes[key] { n.val = value; bump(n); return }
        if nodes.count == cap {  // oldest of the rarest
            let victim = lists[minFreq]!.oldest
            lists[minFreq]!.remove(victim); nodes[victim.key] = nil
        }
        let n = Node(key, value)
        nodes[key] = n
        list(1).pushFront(n); minFreq = 1
    }
    private func bump(_ n: Node) {  // count f → f + 1
        let old = lists[n.freq]!
        old.remove(n)
        if old.count == 0 && minFreq == n.freq { minFreq += 1 }
        n.freq += 1
        list(n.freq).pushFront(n)
    }
    private func list(_ f: Int) -> List {
        if let l = lists[f] { return l }
        let l = List(); lists[f] = l; return l
    }
}"""},
 ],
 "dry": {"intro": "capacity 2 · approach 2 (lists newest first)",
  "headers": ["Call", "lists[1]", "lists[2]", "minFreq", "Note"],
  "rows": [["put(1), put(2)","2 1","","1",""],["get(1)","2","1","1","1 bumped"],["put(3)","3","1","1","evict 2 (oldest in [1])"],["get(3)","","3 1","2","list 1 emptied"],["put(4)","4","3","1","evict 1 (oldest in [2])"],["get(1), get(3), get(4)","","","","−1, 3, 4 ✓"]],
  "hit": 5},
 "side": [["Scan on evict", "O(n) put", "O(capacity)", "Clear baseline"],
          ["Lists per count", "O(1)", "O(capacity)", "Default answer"]],
 "trigger": "Evict by <b>count, then recency</b> in O(1) → map of nodes + one LRU list per count + minFreq.",
 "edges": "Capacity 1 · updating an existing key also bumps it · ties within the minimum count.",
 "related": "#146 LRU Cache · #432 All O`one Data Structure · #895 Maximum Frequency Stack",
 "recall": "bump: move f → f + 1, raise minFreq if f emptied; evict lists[minFreq].oldest; new key → list 1, minFreq = 1.",
}

FREQ_STACK = {
 "id": "maximum-frequency-stack", "lc": 895, "title": "Maximum Frequency Stack", "diff": "Hard",
 "tags": ["Stack of stacks", "Hash map", "Heap"], "tech": "group[f] = values in the order they reached count f",
 "problem": ["push(val) adds val; pop() removes and returns the most frequent value in the stack. Ties go to the value closest to the top (pushed most recently).",
             "When a value is pushed for the f-th time, put it on stack number f. The highest-numbered non-empty stack holds the most frequent values, newest on top. Popping from it is exactly the rule."],
 "bullets": ["Up to 2 · 10⁴ calls; pop only when the stack is non-empty."],
 "example": "push 5, 7, 5, 7, 4, 5\npop() → 5\npop() → 7\npop() → 5\npop() → 4",
 "example_note": "After the first pop, 5 and 7 tie at 2; 7 was pushed more recently.",
 "approaches": [
  {"title": "Scan for the most frequent, most recent", "time": "push O(1), pop O(n)", "space": "O(n)",
   "intuition": "keep the stack and counts. To pop, find the top count, then the last position holding a value with that count.",
   "steps": ["top = max count.", "i = last index whose value has count top.", "Remove stack[i]; decrement its count."],
   "note": "The last such index is the newest copy of the winning value.",
   "code": """class FreqStack {
    private var stack: [Int] = [], freq: [Int: Int] = [:]
    func push(_ val: Int) {
        stack.append(val); freq[val, default: 0] += 1
    }
    func pop() -> Int {
        let top = freq.values.max()!
        let i = stack.lastIndex { freq[$0] == top }!  // newest
        let val = stack.remove(at: i)
        freq[val]! -= 1
        return val
    }
}"""},
  {"title": "Max-heap of (count, push order, value)", "time": "O(log n)", "space": "O(n)",
   "intuition": "each push records the value with its count at that moment and a sequence number. The heap top is the highest count, newest push.",
   "steps": ["push: freq += 1; seq += 1; push (freq, seq, val).", "pop: take the top; freq −= 1."],
   "note": "Each copy is its own heap entry, so no lazy deletion is needed.",
   "code": """class FreqStack {
    private var h = Heap<(Int, Int, Int)> { $0 > $1 }  // f, seq, v
    private var freq: [Int: Int] = [:], seq = 0
    func push(_ val: Int) {
        freq[val, default: 0] += 1; seq += 1
        h.push((freq[val]!, seq, val))
    }
    func pop() -> Int {
        let val = h.pop()!.2
        freq[val]! -= 1
        return val
    }
}"""},
  {"title": "Stack of stacks by frequency", "time": "O(1)", "space": "O(n)",
   "intuition": "group[f] lists values in the order they reached count f. Pop from the last group; drop the group when it empties.",
   "steps": ["push: f = freq + 1; append group if needed; group[f].append(val).", "pop: val = group.last.removeLast(); freq −= 1.", "Empty last group → remove it."],
   "note": "A value with count 3 sits in groups 1, 2 and 3 at once; that's intended.",
   "code": """class FreqStack {
    private var freq: [Int: Int] = [:]
    private var group: [[Int]] = [[]]  // group[f]: reached count f
    func push(_ val: Int) {
        let f = freq[val, default: 0] + 1
        freq[val] = f
        if f == group.count { group.append([]) }
        group[f].append(val)
    }
    func pop() -> Int {
        let val = group[group.count - 1].removeLast()
        freq[val]! -= 1
        if group[group.count - 1].isEmpty { group.removeLast() }
        return val
    }
}"""},
 ],
 "dry": {"intro": "push 5, 7, 5, 7, 4, 5 · approach 3",
  "headers": ["Step", "group[1]", "group[2]", "group[3]", "Pop"],
  "rows": [["after pushes","5 7 4","5 7","5",""],["pop","5 7 4","5 7","","5"],["pop","5 7 4","5","","7"],["pop","5 7 4","","","5"],["pop","5 7","","","4 ✓"]],
  "hit": 4},
 "side": [["Scan", "O(n) pop", "O(n)", "Brute force"],
          ["Max-heap", "O(log n)", "O(n)", "Generic"],
          ["Stack of stacks", "O(1)", "O(n)", "Default answer"]],
 "trigger": "Pop by frequency, ties by recency → <b>one stack per frequency level</b> (the f-th copy goes on stack f).",
 "edges": "All values distinct (behaves like a stack) · one value repeated · ties.",
 "related": "#460 LFU Cache · #716 Max Stack · #155 Min Stack",
 "recall": "group[f] gets the f-th copy; pop from the last group; drop it when empty.",
}

MAX_STACK = {
 "id": "max-stack", "lc": 716, "title": "Max Stack", "diff": "Hard",
 "tags": ["Stack", "Heap", "Lazy deletion", "Premium"], "tech": "Same items in a stack and a max-heap; delete lazily by id",
 "problem": ["A stack with push, pop, top, peekMax and popMax. popMax removes the maximum, and if several are maximal, the one closest to the top. top is O(1); the rest should be O(log n).",
             "Keep every item twice: in a stack (for top and pop) and in a max-heap (for peekMax and popMax), tagged with a unique id. Removing from one side just records the id; the other side discards it when it reaches its top."],
 "bullets": ["−10⁷ ≤ x ≤ 10⁷; up to 10⁵ calls; never called on an empty stack.", "LeetCode Premium problem."],
 "example": "push(5); push(1); push(5)\ntop()     → 5\npopMax()  → 5\ntop()     → 1\npeekMax() → 5\npop()     → 1\ntop()     → 5",
 "example_note": "popMax removes the upper 5, so 1 becomes the top.",
 "approaches": [
  {"title": "Stack + running max; popMax digs", "time": "popMax O(n), rest O(1)", "space": "O(n)",
   "intuition": "maxes[i] is the max of stack[0…i], like Min Stack. popMax pops into a buffer until it reaches the maximum, removes it, then pushes the buffer back.",
   "steps": ["push: maxes.append(max(x, maxes.last)).", "popMax: m = maxes.last; pop into buffer until top == m.", "Pop m; re-push the buffer."],
   "note": "Simple; popMax can touch the whole stack.",
   "code": """class MaxStack {
    private var stack: [Int] = []
    private var maxes: [Int] = []  // maxes[i] = max of stack[0...i]
    func push(_ x: Int) {
        stack.append(x); maxes.append(max(x, maxes.last ?? x))
    }
    func pop() -> Int { maxes.removeLast(); return stack.removeLast() }
    func top() -> Int { stack.last! }
    func peekMax() -> Int { maxes.last! }
    func popMax() -> Int {
        let m = maxes.last!
        var buffer: [Int] = []
        while stack.last! != m { buffer.append(pop()) }  // dig
        _ = pop()  // the top-most maximum
        while let x = buffer.popLast() { push(x) }
        return m
    }
}"""},
  {"title": "Stack + max-heap with lazy deletion", "time": "O(log n) amortised", "space": "O(n)",
   "intuition": "items are (value, id). The heap orders by value, then id, so the newest maximum is on top. Removing from one structure adds the id to removed; clean() discards removed ids from the top of both before every operation.",
   "steps": ["push: same (x, id) into stack and heap.", "pop / popMax: clean, remove from that side, mark id removed.", "top / peekMax: clean, then read."],
   "note": "Each id is discarded once from the other side, then forgotten.",
   "code": """class MaxStack {
    private var stack: [(val: Int, id: Int)] = []
    private var h = Heap<(Int, Int)> { $0 > $1 }  // (val, id)
    private var removed: Set<Int> = []  // ids gone from one side
    private var nextId = 0
    func push(_ x: Int) {
        stack.append((x, nextId)); h.push((x, nextId)); nextId += 1
    }
    func pop() -> Int {
        clean()
        let t = stack.removeLast()
        removed.insert(t.id)
        return t.val
    }
    func top() -> Int { clean(); return stack.last!.val }
    func peekMax() -> Int { clean(); return h.top!.0 }
    func popMax() -> Int {
        clean()
        let (val, id) = h.pop()!
        removed.insert(id)
        return val
    }
    private func clean() {  // discard ids removed via the other side
        while let t = stack.last, removed.contains(t.id) {
            stack.removeLast(); removed.remove(t.id)
        }
        while let t = h.top, removed.contains(t.1) {
            h.pop(); removed.remove(t.1)
        }
    }
}""",
   "why": "<b>Other O(log n) design:</b> a doubly linked list for the stack plus a sorted map from value to nodes. Swift has no sorted map, so the heap with lazy deletion is the practical choice."},
 ],
 "dry": {"intro": "the example · approach 2 (items as value·id)",
  "headers": ["Call", "Stack", "Heap top", "removed", "Returns"],
  "rows": [["push ×3","5·0 1·1 5·2","5·2","",""],["top","5·0 1·1 5·2","5·2","","5"],["popMax","5·0 1·1 5·2","5·0","2","5"],["top","5·0 1·1","5·0","","1 (5·2 discarded)"],["peekMax","5·0 1·1","5·0","","5"],["pop","5·0","5·0","1","1"],["top","5·0","5·0","1","5 ✓"]],
  "hit": 6},
 "side": [["Running max, dig", "O(n) popMax", "O(n)", "Simple"],
          ["Heap + lazy delete", "O(log n)", "O(n)", "Default answer"]],
 "trigger": "Remove by two different orders (LIFO and by value) → keep both structures, tag items with ids, <b>delete lazily</b>.",
 "edges": "Several equal maxima (newest goes first) · popMax when the max is on top · one element.",
 "related": "#155 Min Stack · #895 Maximum Frequency Stack · #480 Sliding Window Median",
 "recall": "(value, id) in stack + heap; remove → mark id; clean both tops before each op.",
}

ALL_ONE = {
 "id": "all-oone-data-structure", "lc": 432, "title": "All O`one Data Structure", "diff": "Hard",
 "tags": ["Doubly linked list", "Hash map", "Buckets"], "tech": "Buckets of keys by count, kept in ascending order",
 "problem": ["inc(key) adds 1 to a key's count (starting at 0); dec(key) subtracts 1 and removes the key at 0. getMaxKey and getMinKey return any key with the highest or lowest count, or \"\". All four must be O(1).",
             "Counts only change by 1, so a key only ever moves to a neighbouring bucket. Keep a doubly linked list of buckets (count, set of keys) in ascending count; the first and last buckets give the min and max."],
 "bullets": ["Keys are lowercase, up to 10 letters; up to 5 · 10⁴ calls.", "dec is only called on keys that exist."],
 "example": "inc(\"hello\"); inc(\"hello\")\ngetMaxKey() → \"hello\"\ngetMinKey() → \"hello\"\ninc(\"leet\")\ngetMaxKey() → \"hello\"\ngetMinKey() → \"leet\"",
 "example_note": "Buckets after: [1: leet] ⇄ [2: hello].",
 "approaches": [
  {"title": "Dictionary of counts; scan for max and min", "time": "inc/dec O(1), get O(n)", "space": "O(n)",
   "intuition": "counts are easy to keep; finding the extremes needs a scan.",
   "steps": ["inc / dec the count; delete at 0.", "getMaxKey / getMinKey: max or min by value."],
   "note": "Fails the O(1) requirement for the getters.",
   "code": """class AllOne {
    private var count: [String: Int] = [:]
    func inc(_ key: String) { count[key, default: 0] += 1 }
    func dec(_ key: String) {
        count[key]! -= 1
        if count[key] == 0 { count[key] = nil }
    }
    func getMaxKey() -> String {
        count.max { $0.value < $1.value }?.key ?? ""
    }
    func getMinKey() -> String {
        count.min { $0.value < $1.value }?.key ?? ""
    }
}"""},
  {"title": "Linked list of count buckets", "time": "O(1)", "space": "O(n)",
   "intuition": "bucketOf[key] points at its bucket. inc moves the key to the next bucket (creating count + 1 right after if missing); dec moves it to the previous one (creating count − 1 if missing) or drops it at 1. Empty buckets are unlinked.",
   "steps": ["inc: cur = bucketOf[key] ?? head; ensure bucket cur + 1 after it; move key.", "dec: count 1 → forget key; else ensure bucket cur − 1 before it; move key.", "Leave the old bucket; unlink it if empty."],
   "note": "Sentinel head (count 0) and tail keep the list edits uniform.",
   "code": """final class Bucket {
    let count: Int
    var keys: Set<String> = []
    var next: Bucket?
    weak var prev: Bucket?
    init(_ count: Int) { self.count = count }
}

class AllOne {
    private let head = Bucket(0), tail = Bucket(0)  // sentinels
    private var bucketOf: [String: Bucket] = [:]
    init() { head.next = tail; tail.prev = head }

    func inc(_ key: String) {
        let cur = bucketOf[key] ?? head
        var dest = cur.next!
        if dest === tail || dest.count != cur.count + 1 {
            dest = insert(Bucket(cur.count + 1), after: cur)
        }
        dest.keys.insert(key); bucketOf[key] = dest
        if cur !== head { leave(cur, key) }
    }
    func dec(_ key: String) {
        guard let cur = bucketOf[key] else { return }
        if cur.count == 1 {
            bucketOf[key] = nil
        } else {
            var dest = cur.prev!
            if dest === head || dest.count != cur.count - 1 {
                dest = insert(Bucket(cur.count - 1), after: cur.prev!)
            }
            dest.keys.insert(key); bucketOf[key] = dest
        }
        leave(cur, key)
    }
    func getMaxKey() -> String {
        tail.prev === head ? "" : tail.prev!.keys.first!
    }
    func getMinKey() -> String {
        head.next === tail ? "" : head.next!.keys.first!
    }

    private func insert(_ b: Bucket, after p: Bucket) -> Bucket {
        b.prev = p; b.next = p.next
        p.next?.prev = b; p.next = b
        return b
    }
    private func leave(_ b: Bucket, _ key: String) {
        b.keys.remove(key)
        if b.keys.isEmpty {  // unlink an empty bucket
            b.prev?.next = b.next; b.next?.prev = b.prev
        }
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "Buckets (count: keys)", "Returns"],
  "rows": [["inc(hello)","[1: hello]",""],["inc(hello)","[2: hello]  (bucket 1 unlinked)",""],["getMax / getMin","[2: hello]","hello, hello"],["inc(leet)","[1: leet] ⇄ [2: hello]",""],["getMax / getMin","","hello, leet ✓"]],
  "hit": 4},
 "side": [["Counts + scan", "O(n) getters", "O(n)", "Brute force"],
          ["Bucket list", "O(1)", "O(n)", "Default answer"]],
 "trigger": "Counts that change by ±1 with O(1) min/max → <b>ordered list of count buckets</b> + key → bucket map.",
 "edges": "dec to 0 removes the key · empty structure → \"\" · many keys in one bucket.",
 "related": "#460 LFU Cache · #146 LRU Cache · #895 Maximum Frequency Stack",
 "recall": "bucket list ascending; inc → next bucket (create count + 1), dec → previous (create count − 1); unlink empties.",
}

TWITTER = {
 "id": "design-twitter", "lc": 355, "title": "Design Twitter", "diff": "Medium",
 "tags": ["Hash map", "Heap", "K-way merge"], "tech": "Merge followees' newest-first tweet lists",
 "problem": ["postTweet(user, tweetId), follow(a, b), unfollow(a, b), and getNewsFeed(user): the 10 most recent tweet ids from the user and everyone they follow, newest first.",
             "Each user's tweets are already in time order. The feed is the first 10 items of a merge of those lists, newest first, so a max-heap seeded with each list's newest tweet gives a k-way merge that stops after 10."],
 "bullets": ["1 ≤ userId, followerId, followeeId ≤ 500; up to 3 · 10⁴ calls.", "A user never follows themselves; tweet ids are unique."],
 "example": "postTweet(1, 5)\ngetNewsFeed(1) → [5]\nfollow(1, 2)\npostTweet(2, 6)\ngetNewsFeed(1) → [6, 5]\nunfollow(1, 2)\ngetNewsFeed(1) → [5]",
 "example_note": "A global counter gives every tweet a time.",
 "approaches": [
  {"title": "Gather every relevant tweet and sort", "time": "feed O(T log T)", "space": "O(all tweets)",
   "intuition": "collect all tweets of the user and their followees, sort by time descending, take 10.",
   "steps": ["post: time += 1; append (time, id) to the user's list.", "follow / unfollow: update a set.", "feed: flatMap, sort by time desc, prefix 10."],
   "note": "T = tweets of those users; sorts far more than 10 tweets.",
   "code": """class Twitter {
    private var tweets: [Int: [(time: Int, id: Int)]] = [:]
    private var follows: [Int: Set<Int>] = [:]
    private var time = 0
    func postTweet(_ userId: Int, _ tweetId: Int) {
        time += 1
        tweets[userId, default: []].append((time, tweetId))
    }
    func getNewsFeed(_ userId: Int) -> [Int] {
        follows[userId, default: []].union([userId])
            .flatMap { tweets[$0] ?? [] }
            .sorted { $0.time > $1.time }
            .prefix(10).map { $0.id }
    }
    func follow(_ followerId: Int, _ followeeId: Int) {
        guard followerId != followeeId else { return }
        follows[followerId, default: []].insert(followeeId)
    }
    func unfollow(_ followerId: Int, _ followeeId: Int) {
        follows[followerId]?.remove(followeeId)
    }
}"""},
  {"title": "K-way merge with a max-heap", "time": "feed O(f + 10 log f)", "space": "O(f)",
   "intuition": "push each followed user's newest tweet as (time, user, index). Pop the newest, add it to the feed, push the same user's previous tweet. Stop at 10.",
   "steps": ["Seed with the last tweet of each user in followees ∪ {user}.", "Pop → feed; push (user, index − 1) if any.", "Stop at 10 or when the heap is empty."],
   "note": "f = number of followees. Only getNewsFeed changes; the rest is as in approach 1.",
   "code": """func getNewsFeed(_ userId: Int) -> [Int] {
    var h = Heap<(Int, Int, Int)> { $0.0 > $1.0 }  // (time, u, i)
    for u in follows[userId, default: []].union([userId]) {
        if let list = tweets[u], let last = list.last {
            h.push((last.time, u, list.count - 1))
        }
    }
    var feed: [Int] = []
    while feed.count < 10, let t = h.pop() {
        let (u, i) = (t.1, t.2)
        feed.append(tweets[u]![i].id)
        if i > 0 { h.push((tweets[u]![i - 1].time, u, i - 1)) }
    }
    return feed
}"""},
 ],
 "dry": {"intro": "user 1 follows 2; tweets 1: [(1, t5)], 2: [(2, t6)] · approach 2",
  "headers": ["Heap (time, user, i)", "Pop", "Feed", "Push"],
  "rows": [["(2, 2, 0) (1, 1, 0)","(2, 2, 0)","[6]","none (i = 0)"],["(1, 1, 0)","(1, 1, 0)","[6, 5]","none"],["empty","","[6, 5] ✓",""]],
  "hit": 2},
 "side": [["Gather + sort", "O(T log T)", "O(T)", "Few tweets"],
          ["Heap merge", "O(f + 10 log f)", "O(f)", "Default answer"]],
 "trigger": "Top k newest across many per-user timelines → <b>k-way merge with a heap</b>, stop after k.",
 "edges": "Unfollow someone not followed · user with no tweets · fewer than 10 tweets in total.",
 "related": "#23 Merge k Sorted Lists · #373 Find K Pairs with Smallest Sums · #1797 Design Authentication Manager",
 "recall": "seed newest tweet per user; pop → feed, push that user's previous; stop at 10.",
}

FOOD = {
 "id": "design-food-rating-system", "lc": 2353, "title": "Design a Food Rating System", "diff": "Medium",
 "tags": ["Heap per group", "Lazy deletion", "Hash map"], "tech": "Push a fresh entry on every change; skip stale tops",
 "problem": ["Built from foods, cuisines and ratings. changeRating(food, newRating) updates a rating; highestRated(cuisine) returns the cuisine's highest-rated food, ties → the lexicographically smaller name.",
             "Each cuisine needs its maximum while ratings change. Keep a max-heap per cuisine and never edit it: on a change, push the new (rating, name). On a query, pop tops whose rating no longer matches the current one."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁴; up to 2 · 10⁴ calls; names are unique."],
 "example": "korean:   kimchi 9, bulgogi 7\njapanese: miso 12, sushi 8, ramen 14\ngreek:    moussaka 15\ntop(korean)   → kimchi\ntop(japanese) → ramen\nsushi = 16 → top(japanese) = sushi\nramen = 16 → top(japanese) = ramen",
 "example_note": "16 ties; \"ramen\" &lt; \"sushi\".",
 "approaches": [
  {"title": "Scan the cuisine's foods on each query", "time": "query O(k), change O(1)", "space": "O(n)",
   "intuition": "keep rating and cuisine per food, plus a list of foods per cuisine; a query scans the list.",
   "steps": ["change: rating[food] = new.", "query: the best (rating desc, name asc) in foodsIn[cuisine]."],
   "note": "k = foods in that cuisine.",
   "code": """class FoodRatings {
    private var rating: [String: Int] = [:]
    private var foodsIn: [String: [String]] = [:]
    init(_ foods: [String], _ cuisines: [String], _ ratings: [Int]) {
        for i in foods.indices {
            rating[foods[i]] = ratings[i]
            foodsIn[cuisines[i], default: []].append(foods[i])
        }
    }
    func changeRating(_ food: String, _ newRating: Int) {
        rating[food] = newRating
    }
    func highestRated(_ cuisine: String) -> String {
        foodsIn[cuisine]!.min { a, b in
            rating[a]! != rating[b]! ? rating[a]! > rating[b]! : a < b
        }!
    }
}"""},
  {"title": "Max-heap per cuisine with lazy deletion", "time": "O(log n) amortised", "space": "O(n + changes)",
   "intuition": "each change pushes a new (rating, name) and leaves the old entry behind. An entry is stale when its rating differs from rating[name]; queries pop stale tops first.",
   "steps": ["Order: rating desc, then name asc.", "change: rating[food] = new; push (new, food).", "query: pop while top's rating ≠ rating[name]; return top's name."],
   "note": "Every entry is popped at most once, so the cost is amortised.",
   "code": """class FoodRatings {
    private var rating: [String: Int] = [:]
    private var cuisineOf: [String: String] = [:]
    private var best: [String: Heap<(Int, String)>] = [:]
    init(_ foods: [String], _ cuisines: [String], _ ratings: [Int]) {
        for i in foods.indices {
            rating[foods[i]] = ratings[i]
            cuisineOf[foods[i]] = cuisines[i]
            push(foods[i])
        }
    }
    func changeRating(_ food: String, _ newRating: Int) {
        rating[food] = newRating
        push(food)  // the old entry is now stale
    }
    func highestRated(_ cuisine: String) -> String {
        while let t = best[cuisine]!.top, t.0 != rating[t.1] {
            best[cuisine]!.pop()  // stale
        }
        return best[cuisine]!.top!.1
    }
    private func push(_ food: String) {
        let c = cuisineOf[food]!
        if best[c] == nil {
            best[c] = Heap { a, b in a.0 != b.0 ? a.0 > b.0 : a.1 < b.1 }
        }
        best[c]!.push((rating[food]!, food))
    }
}"""},
 ],
 "dry": {"intro": "japanese only · approach 2 (plus one extra change at the end)",
  "headers": ["Call", "Heap (top first)", "Stale popped", "Returns"],
  "rows": [["init","ramen 14, miso 12, sushi 8","",""],["sushi = 16","sushi 16, ramen 14, …","","top → sushi"],["ramen = 16","ramen 16, sushi 16, ramen 14, …","","top → ramen"],["ramen = 5 (extra)","ramen 16, sushi 16, …","ramen 16","top → sushi ✓"]],
  "hit": 3},
 "side": [["Scan per query", "O(k) query", "O(n)", "Few foods per cuisine"],
          ["Heap + lazy delete", "O(log n) amortised", "O(n + changes)", "Default answer"]],
 "trigger": "Max per group under <b>updates</b> without a sorted set → push new versions, <b>validate on read</b>, discard stale.",
 "edges": "Rating changed back to an old value (stale entry looks valid, which is fine) · ties by name · one food per cuisine.",
 "related": "#1845 Seat Reservation Manager · #2034 Stock Price Fluctuation · #716 Max Stack",
 "recall": "change → push (new, name); query → pop while top's rating ≠ current; return top.",
}

RANGE_MODULE = {
 "id": "range-module", "lc": 715, "title": "Range Module", "diff": "Hard",
 "tags": ["Sorted intervals", "Binary search"], "tech": "Keep disjoint half-open intervals sorted; find the affected block",
 "problem": ["Track half-open ranges [left, right) of numbers. addRange adds a range, removeRange removes one, and queryRange(left, right) asks whether every number in [left, right) is tracked.",
             "The tracked set is a sorted list of disjoint intervals. Every operation touches one contiguous block of that list, which binary search can find. In other languages a TreeMap does this in O(log n); Swift has no sorted map, so the block is replaced in the array."],
 "bullets": ["1 ≤ left &lt; right ≤ 10⁹; up to 10⁴ calls."],
 "example": "addRange(10, 20)\nremoveRange(14, 16)\nqueryRange(10, 14) → true\nqueryRange(13, 15) → false\nqueryRange(16, 17) → true",
 "example_note": "Tracked after the remove: [10, 14) and [16, 20).",
 "approaches": [
  {"title": "Sorted interval list, linear passes", "time": "O(n) per call", "space": "O(n)",
   "intuition": "add is Insert Interval (touching ranges merge); remove keeps the left and right leftovers of each overlapping interval; query looks for one interval containing [left, right).",
   "steps": ["add: copy before, fold overlapping/touching into cur, copy after.", "remove: untouched → keep; else keep [lo, left) and [right, hi) if non-empty.", "query: any lo ≤ left and right ≤ hi."],
   "note": "Clear, and fast enough at 10⁴ calls.",
   "code": """class RangeModule {
    private var r: [[Int]] = []  // sorted, disjoint, not touching
    func addRange(_ left: Int, _ right: Int) {
        var out: [[Int]] = [], cur = [left, right], placed = false
        for iv in r {
            if iv[1] < cur[0] { out.append(iv) }  // before
            else if iv[0] > cur[1] {                // after
                if !placed { out.append(cur); placed = true }
                out.append(iv)
            } else {                                // merge
                cur = [min(cur[0], iv[0]), max(cur[1], iv[1])]
            }
        }
        if !placed { out.append(cur) }
        r = out
    }
    func queryRange(_ left: Int, _ right: Int) -> Bool {
        r.contains { $0[0] <= left && right <= $0[1] }
    }
    func removeRange(_ left: Int, _ right: Int) {
        var out: [[Int]] = []
        for iv in r {
            if iv[1] <= left || iv[0] >= right { out.append(iv); continue }
            if iv[0] < left { out.append([iv[0], left]) }    // left part
            if iv[1] > right { out.append([right, iv[1]]) }  // right part
        }
        r = out
    }
}"""},
  {"title": "Binary search the affected block + replaceSubrange", "time": "query O(log n), add/remove O(log n + shift)", "space": "O(n)",
   "intuition": "intervals that touch [left, right] are r[i..&lt;j] with i = first hi ≥ left and j = first lo &gt; right; replace them with one merged interval. For remove, use hi &gt; left and lo &lt; right and keep the two leftover pieces.",
   "steps": ["add: i, j; merged = [min(left, r[i].lo), max(right, r[j − 1].hi)]; replace i..&lt;j.", "query: last interval with lo ≤ left must have hi ≥ right.", "remove: i = first hi ≥ left + 1, j = first lo ≥ right; replace with leftovers."],
   "note": "The shift inside replaceSubrange is a fast memmove; a TreeMap would make it O(log n).",
   "code": """class RangeModule {
    private var r: [(lo: Int, hi: Int)] = []  // sorted, disjoint
    private func firstEnding(atLeast x: Int) -> Int {
        var lo = 0, hi = r.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if r[mid].hi < x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    private func firstStarting(after x: Int) -> Int {
        var lo = 0, hi = r.count
        while lo < hi {
            let mid = (lo + hi) / 2
            if r[mid].lo <= x { lo = mid + 1 } else { hi = mid }
        }
        return lo
    }
    func addRange(_ left: Int, _ right: Int) {
        let i = firstEnding(atLeast: left)
        let j = firstStarting(after: right)  // r[i..<j] touch it
        var lo = left, hi = right
        if i < j { lo = min(lo, r[i].lo); hi = max(hi, r[j - 1].hi) }
        r.replaceSubrange(i..<j, with: [(lo: lo, hi: hi)])
    }
    func queryRange(_ left: Int, _ right: Int) -> Bool {
        let i = firstStarting(after: left) - 1  // lo <= left
        return i >= 0 && r[i].hi >= right
    }
    func removeRange(_ left: Int, _ right: Int) {
        let i = firstEnding(atLeast: left + 1)  // hi > left
        let j = firstStarting(after: right - 1)  // lo < right
        guard i < j else { return }
        var pieces: [(lo: Int, hi: Int)] = []
        if r[i].lo < left { pieces.append((r[i].lo, left)) }
        if r[j - 1].hi > right { pieces.append((right, r[j - 1].hi)) }
        r.replaceSubrange(i..<j, with: pieces)
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "i, j", "r after", "Returns"],
  "rows": [["add(10, 20)","0, 0","[10, 20)",""],["remove(14, 16)","0, 1","[10, 14) [16, 20)",""],["query(10, 14)","i = 0","","14 ≥ 14 → true"],["query(13, 15)","i = 0","","14 &lt; 15 → false"],["query(16, 17)","i = 1","","20 ≥ 17 → true ✓"]],
  "hit": 4},
 "side": [["Linear passes", "O(n) per call", "O(n)", "Simplest"],
          ["Binary search + replace", "O(log n) query", "O(n)", "Default in Swift"]],
 "trigger": "Add/remove/query ranges over a huge number line → <b>sorted disjoint intervals</b>; find the affected block by binary search.",
 "edges": "Touching ranges merge on add · remove splits one interval in two · query across a gap.",
 "related": "#57 Insert Interval · #352 Data Stream as Disjoint Intervals · #729 My Calendar I",
 "recall": "add: replace r[first hi ≥ left ..&lt; first lo &gt; right] with the merge; query: last lo ≤ left covers right?",
}

AUTOCOMPLETE = {
 "id": "design-search-autocomplete", "lc": 642, "title": "Design Search Autocomplete System", "diff": "Hard",
 "tags": ["Trie", "Sorting", "Premium"], "tech": "Walk a trie as the user types; rank what's below the node",
 "problem": ["Built from past sentences and how often each was typed. input(c) appends c to the current query and returns the top 3 past sentences starting with it: most typed first, ties by ASCII order. input(\"#\") ends the sentence, records it once more, resets, and returns [].",
             "Keeping the trie node for what's been typed means each new character is one step down, and only sentences below that node are candidates. If the path breaks, nothing matches until \"#\"."],
 "bullets": ["Sentences use lowercase letters and spaces; up to 100 sentences of length ≤ 100; up to 5000 calls.", "LeetCode Premium problem."],
 "example": "\"i love you\" 5, \"island\" 3,\n\"iroman\" 2, \"i love leetcode\" 2\ninput(\"i\") → [\"i love you\",\n  \"island\", \"i love leetcode\"]\ninput(\" \") → [\"i love you\",\n  \"i love leetcode\"]\ninput(\"a\") → []\ninput(\"#\") → []  // saves \"i a\"",
 "example_note": "A trie keeps a child per next character; each node knows how many times its exact sentence was typed.",
 "approaches": [
  {"title": "Dictionary of sentences; filter and sort each time", "time": "O(N · L) per input", "space": "O(N · L)",
   "intuition": "on each character, filter all sentences by the current prefix and sort them by (count desc, text asc).",
   "steps": ["#: count[typed] += 1; reset; [].", "Else append c; filter hasPrefix; sort; prefix 3."],
   "note": "N sentences of length L, checked on every keystroke.",
   "code": """class AutocompleteSystem {
    private var count: [String: Int] = [:]
    private var typed = ""
    init(_ sentences: [String], _ times: [Int]) {
        for (s, t) in zip(sentences, times) { count[s, default: 0] += t }
    }
    func input(_ c: Character) -> [String] {
        if c == "#" {
            count[typed, default: 0] += 1; typed = ""
            return []
        }
        typed.append(c)
        return count.keys.filter { $0.hasPrefix(typed) }
            .sorted { a, b in
                count[a]! != count[b]! ? count[a]! > count[b]! : a < b
            }
            .prefix(3).map { $0 }
    }
}"""},
  {"title": "Trie with a cursor node", "time": "O(subtree) per input", "space": "O(N · L)",
   "intuition": "cur follows the typed prefix one child per character (nil once it breaks). Collect sentences in cur's subtree and rank them. \"#\" inserts the sentence and resets cur to the root.",
   "steps": ["cur = cur?.kids[c]; nil → [].", "DFS below cur collecting (sentence, count).", "Sort and take 3. On #: add(typed, 1)."],
   "note": "Caching the top 3 at each node makes queries O(1) at the cost of updating every node on insert.",
   "code": """final class TrieNode {
    var kids: [Character: TrieNode] = [:]
    var count = 0  // times this exact sentence was typed
}

class AutocompleteSystem {
    private let root = TrieNode()
    private var cur: TrieNode?  // node for the typed prefix
    private var typed = ""
    init(_ sentences: [String], _ times: [Int]) {
        for (s, t) in zip(sentences, times) { add(s, t) }
        cur = root
    }
    func input(_ c: Character) -> [String] {
        if c == "#" {
            add(typed, 1); typed = ""; cur = root
            return []
        }
        typed.append(c)
        cur = cur?.kids[c]
        guard let node = cur else { return [] }  // no match
        var found: [(String, Int)] = []
        collect(node, typed, &found)
        return found.sorted { $0.1 != $1.1 ? $0.1 > $1.1 : $0.0 < $1.0 }
            .prefix(3).map { $0.0 }
    }
    private func add(_ s: String, _ times: Int) {
        var node = root
        for ch in s {
            if node.kids[ch] == nil { node.kids[ch] = TrieNode() }
            node = node.kids[ch]!
        }
        node.count += times
    }
    private func collect(_ node: TrieNode, _ prefix: String,
                         _ out: inout [(String, Int)]) {
        if node.count > 0 { out.append((prefix, node.count)) }
        for (ch, kid) in node.kids {
            collect(kid, prefix + String(ch), &out)
        }
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Input", "cur", "Collected (count)", "Returns"],
  "rows": [["i","node \"i\"","i love you 5, island 3, iroman 2, i love leetcode 2","top 3"],["space","node \"i \"","i love you 5, i love leetcode 2","both"],["a","nil","","[]"],["#","root","adds \"i a\" with count 1","[] ✓"]],
  "hit": 3},
 "side": [["Filter + sort", "O(N · L)", "O(N · L)", "Few sentences"],
          ["Trie + cursor", "O(subtree)", "O(N · L)", "Default answer"]],
 "trigger": "Prefix suggestions while typing → <b>trie</b>; keep the current node instead of re-walking from the root.",
 "edges": "Prefix with no match until # · ties ranked by ASCII (space sorts before letters) · fewer than 3 matches.",
 "related": "#208 Implement Trie (Prefix Tree) · #1268 Search Suggestions System · #692 Top K Frequent Words",
 "recall": "cur = cur?.kids[c]; collect below cur; sort (count desc, text asc); # → insert and reset.",
}

FILE_SYSTEM = {
 "id": "design-in-memory-file-system", "lc": 588, "title": "Design In-Memory File System", "diff": "Hard",
 "tags": ["Trie of directories", "Hash map", "Premium"], "tech": "Each directory node maps names to subdirectories and files",
 "problem": ["ls(path) lists a directory's entries sorted, or [name] if path is a file. mkdir(path) creates directories along the path. addContentToFile(path, content) creates the file or appends to it. readContentFromFile(path) returns its content.",
             "A file system is a tree keyed by path components, a trie over names. Walking the components from the root finds any node; creating missing directories during the walk handles mkdir -p for free."],
 "bullets": ["Paths are absolute, start with \"/\", and are valid; up to 300 calls.", "LeetCode Premium problem."],
 "example": "ls(\"/\") → []\nmkdir(\"/a/b/c\")\naddContentToFile(\"/a/b/c/d\", \"hello\")\nls(\"/\") → [\"a\"]\nls(\"/a/b/c/d\") → [\"d\"]\nreadContentFromFile(\"/a/b/c/d\")\n→ \"hello\"",
 "example_note": "ls on a file returns just its name.",
 "approaches": [
  {"title": "Flat dictionary of full paths", "time": "ls O(total paths)", "space": "O(total path length)",
   "intuition": "store every directory path in a set and every file path in a dictionary. ls scans all paths for those under the prefix and takes the next component.",
   "steps": ["mkdir: insert every prefix of the path.", "add: mkdir the parent; append content.", "ls: file → [name]; else next components under prefix, sorted."],
   "note": "Easy to write; ls touches every stored path.",
   "code": """class FileSystem {
    private var dirs: Set<String> = ["/"]
    private var files: [String: String] = [:]
    func ls(_ path: String) -> [String] {
        if files[path] != nil {
            return [String(path.split(separator: "/").last!)]
        }
        let prefix = path == "/" ? "/" : path + "/"
        var names: Set<String> = []
        for p in dirs.union(files.keys)
        where p.hasPrefix(prefix) && p != prefix {
            let rest = p.dropFirst(prefix.count)
            names.insert(String(rest.split(separator: "/")[0]))
        }
        return names.sorted()
    }
    func mkdir(_ path: String) {
        var cur = ""
        for part in path.split(separator: "/") {
            cur += "/" + part; dirs.insert(cur)
        }
    }
    func addContentToFile(_ filePath: String, _ content: String) {
        mkdir(String(filePath[..<filePath.lastIndex(of: "/")!]))
        files[filePath, default: ""] += content
    }
    func readContentFromFile(_ filePath: String) -> String {
        files[filePath] ?? ""
    }
}"""},
  {"title": "Tree of directory nodes", "time": "O(depth) + sort for ls", "space": "O(total names)",
   "intuition": "Dir holds dirs: [name: Dir] and files: [name: content]. walk(components) goes down from the root, creating missing directories. The last component is looked up in its parent.",
   "steps": ["parts = path split by \"/\".", "ls: parent = walk(all but last); file → [name]; else sorted names of that dir.", "add / read: walk to the parent; use files[last]."],
   "note": "Every call touches only the path it names.",
   "code": """final class Dir {
    var dirs: [String: Dir] = [:]
    var files: [String: String] = [:]  // name → content
}

class FileSystem {
    private let root = Dir()
    func ls(_ path: String) -> [String] {
        let p = parts(path)
        guard let name = p.last else { return names(root) }
        let parent = walk(p.dropLast())
        if parent.files[name] != nil { return [name] }  // a file
        return names(parent.dirs[name]!)
    }
    func mkdir(_ path: String) { _ = walk(parts(path)[...]) }
    func addContentToFile(_ filePath: String, _ content: String) {
        let p = parts(filePath)
        walk(p.dropLast()).files[p.last!, default: ""] += content
    }
    func readContentFromFile(_ filePath: String) -> String {
        let p = parts(filePath)
        return walk(p.dropLast()).files[p.last!] ?? ""
    }
    private func parts(_ path: String) -> [String] {
        path.split(separator: "/").map(String.init)
    }
    private func walk(_ p: ArraySlice<String>) -> Dir {
        var d = root  // creates missing directories on the way
        for name in p {
            if d.dirs[name] == nil { d.dirs[name] = Dir() }
            d = d.dirs[name]!
        }
        return d
    }
    private func names(_ d: Dir) -> [String] {
        (Array(d.dirs.keys) + Array(d.files.keys)).sorted()
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "Walk", "Tree after", "Returns"],
  "rows": [["ls(\"/\")","root","/","[]"],["mkdir(/a/b/c)","a → b → c (created)","/a/b/c",""],["add(/a/b/c/d, hello)","a → b → c","c.files[d] = hello",""],["ls(\"/\")","root","","[a]"],["ls(/a/b/c/d)","a → b → c, d is a file","","[d]"],["read(/a/b/c/d)","a → b → c","","hello ✓"]],
  "hit": 5},
 "side": [["Flat paths", "O(all paths) ls", "O(path text)", "Few files"],
          ["Directory tree", "O(depth) + sort", "O(names)", "Default answer"]],
 "trigger": "Hierarchical paths → a <b>trie keyed by path components</b>; walk and create as you go.",
 "edges": "ls(\"/\") on an empty system · ls on a file · appending to an existing file · deep paths.",
 "related": "#208 Implement Trie (Prefix Tree) · #1166 Design File System · #71 Simplify Path",
 "recall": "split path; walk from root creating dirs; last component: file → [name], dir → sorted entries.",
}

CACHE = [LRU, LFU]
FREQ = [FREQ_STACK, MAX_STACK, ALL_ONE]
SYSTEMS = [TWITTER, FOOD, RANGE_MODULE, AUTOCOMPLETE, FILE_SYSTEM]
