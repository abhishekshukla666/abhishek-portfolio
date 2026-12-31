# Topic 22 · Data Structure Design, part A: rate limiting, key-value stores, randomized, history (8 problems).
# Tested in /home/claude/tests/ds_ports.py.

LOGGER = {
 "id": "logger-rate-limiter", "lc": 359, "title": "Logger Rate Limiter", "diff": "Easy",
 "tags": ["Hash map", "Design", "Premium"], "tech": "Remember when each message may print again",
 "problem": ["shouldPrintMessage(timestamp, message) returns true if the message hasn't printed in the last 10 seconds, and records it as printed. A message printed at t may print again at t + 10. Timestamps never decrease.",
             "All you need per message is the earliest time it's allowed again. A dictionary answers that in O(1). If memory matters, keep only the last 10 seconds of messages in a queue plus a set."],
 "bullets": ["0 ≤ timestamp ≤ 10⁹; up to 10⁴ calls.", "LeetCode Premium problem."],
 "example": "(1, \"foo\")  → true\n(2, \"bar\")  → true\n(3, \"foo\")  → false\n(8, \"bar\")  → false\n(10, \"foo\") → false\n(11, \"foo\") → true",
 "example_note": "\"foo\" printed at 1 is blocked until 11.",
 "approaches": [
  {"title": "Dictionary of next allowed time", "time": "O(1)", "space": "O(distinct messages)",
   "intuition": "nextOK[message] = last print time + 10. Print when the timestamp has reached it.",
   "steps": ["timestamp &lt; nextOK[message] → false.", "Else nextOK = timestamp + 10; true."],
   "note": "Memory grows with every distinct message ever seen.",
   "code": """class Logger {
    private var nextOK: [String: Int] = [:]  // earliest next print
    func shouldPrintMessage(_ timestamp: Int,
                            _ message: String) -> Bool {
        if let t = nextOK[message], timestamp < t { return false }
        nextOK[message] = timestamp + 10
        return true
    }
}"""},
  {"title": "Queue + set of the last 10 seconds", "time": "O(1) amortised", "space": "O(messages in 10 s)",
   "intuition": "only messages printed in the last 10 seconds can block anything. Drop older entries from the front of a queue (and from the set), then check the set.",
   "steps": ["Pop front while its time ≤ timestamp − 10; remove from the set.", "In the set → false.", "Else append, insert; true."],
   "note": "Bounded live memory; the head-index queue keeps old slots until you compact it.",
   "code": """class Logger {
    private var q: [(time: Int, msg: String)] = [], head = 0
    private var recent: Set<String> = []  // printed in last 10 s
    func shouldPrintMessage(_ timestamp: Int,
                            _ message: String) -> Bool {
        while head < q.count && q[head].time <= timestamp - 10 {
            recent.remove(q[head].msg); head += 1
        }
        guard !recent.contains(message) else { return false }
        q.append((timestamp, message)); recent.insert(message)
        return true
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 1",
  "headers": ["Call", "nextOK before", "Prints?", "nextOK after"],
  "rows": [["(1, foo)","","true","foo 11"],["(2, bar)","","true","bar 12"],["(3, foo)","11","false",""],["(8, bar)","12","false",""],["(10, foo)","11","false",""],["(11, foo)","11","true","foo 21 ✓"]],
  "hit": 5},
 "side": [["Dictionary", "O(1)", "O(all messages)", "Default answer"],
          ["Queue + set", "O(1) amortised", "O(last 10 s)", "Bounded memory"]],
 "trigger": "\"Allow once per T seconds per key\" → <b>key → next allowed time</b>; bound memory with a time-window queue.",
 "edges": "Exactly 10 s later is allowed · same timestamp, different messages · huge gaps.",
 "related": "#362 Design Hit Counter · #933 Number of Recent Calls · #1797 Design Authentication Manager",
 "recall": "if t &lt; nextOK[m] → false; else nextOK[m] = t + 10, true.",
}

HIT_COUNTER = {
 "id": "design-hit-counter", "lc": 362, "title": "Design Hit Counter", "diff": "Medium",
 "tags": ["Queue", "Ring buffer", "Premium"], "tech": "Count hits in (t − 300, t]",
 "problem": ["hit(timestamp) records a hit; getHits(timestamp) returns the hits in the past 300 seconds, that is, with time &gt; timestamp − 300. Timestamps never decrease; several hits can share one.",
             "A queue of timestamps lets old hits fall off the front. If hits arrive in huge bursts, 300 buckets indexed by t % 300 make memory constant: each bucket remembers which second it holds."],
 "bullets": ["1 ≤ timestamp ≤ 2 · 10⁹; up to 300 calls in the original.", "Follow-up: many hits per second.", "LeetCode Premium problem."],
 "example": "hit(1); hit(2); hit(3)\ngetHits(4)   → 3\nhit(300)\ngetHits(300) → 4\ngetHits(301) → 3",
 "example_note": "At 301 the hit at 1 has expired.",
 "approaches": [
  {"title": "Store every hit, count on demand", "time": "hit O(1), get O(n)", "space": "O(n)",
   "intuition": "append each timestamp; count those inside the window when asked.",
   "steps": ["hit: append.", "getHits: count t &gt; timestamp − 300."],
   "note": "Recounts the whole history every time.",
   "code": """class HitCounter {
    private var hits: [Int] = []
    func hit(_ timestamp: Int) { hits.append(timestamp) }
    func getHits(_ timestamp: Int) -> Int {
        hits.filter { $0 > timestamp - 300 }.count
    }
}"""},
  {"title": "Queue: drop expired hits from the front", "time": "O(1) amortised", "space": "O(hits in window)",
   "intuition": "timestamps arrive in order, so expired hits are always at the front.",
   "steps": ["hit: append.", "getHits: advance head while q[head] ≤ timestamp − 300.", "Return count − head."],
   "note": "Same idea as Number of Recent Calls.",
   "code": """class HitCounter {
    private var q: [Int] = [], head = 0
    func hit(_ timestamp: Int) { q.append(timestamp) }
    func getHits(_ timestamp: Int) -> Int {
        while head < q.count && q[head] <= timestamp - 300 {
            head += 1  // expired
        }
        return q.count - head
    }
}"""},
  {"title": "300 buckets", "time": "hit O(1), get O(300)", "space": "O(300)",
   "intuition": "bucket i = t % 300 stores (time, count). A bucket holding an older second is reset on the next hit; getHits sums buckets whose time is still inside the window.",
   "steps": ["hit: times[i] ≠ t → reset to (t, 0); count += 1.", "getHits: sum counts with timestamp − times[i] &lt; 300."],
   "note": "Constant memory however many hits arrive per second.",
   "code": """class HitCounter {
    private var times = [Int](repeating: 0, count: 300)
    private var hits = [Int](repeating: 0, count: 300)
    func hit(_ timestamp: Int) {
        let i = timestamp % 300
        if times[i] != timestamp {  // slot holds an old second
            times[i] = timestamp; hits[i] = 0
        }
        hits[i] += 1
    }
    func getHits(_ timestamp: Int) -> Int {
        (0..<300).filter { timestamp - times[$0] < 300 }
            .reduce(0) { $0 + hits[$1] }
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 3",
  "headers": ["Call", "Slot", "Slot holds", "Answer"],
  "rows": [["hit 1, 2, 3","1, 2, 3","(1,1) (2,1) (3,1)",""],["getHits(4)","","all within 300","3"],["hit(300)","0","(300, 1)",""],["getHits(300)","","4 slots","4"],["getHits(301)","","slot 1 is 300 old","3 ✓"]],
  "hit": 4},
 "side": [["Store all", "O(n) get", "O(n)", "Brute force"],
          ["Queue", "O(1) amortised", "O(window hits)", "Default answer"],
          ["300 buckets", "O(300) get", "O(300)", "Burst follow-up"]],
 "trigger": "Count events in a trailing time window → <b>queue</b>; fixed resolution and bursts → <b>ring of buckets</b> tagged with their time.",
 "edges": "Many hits at one timestamp · exactly 300 s old is expired · long silences.",
 "related": "#933 Number of Recent Calls · #359 Logger Rate Limiter · #346 Moving Average from Data Stream",
 "recall": "queue: drop ≤ t − 300 from the front; or bucket t % 300 with its time tag.",
}

TIME_MAP = {
 "id": "time-based-key-value-store", "lc": 981, "title": "Time Based Key-Value Store", "diff": "Medium",
 "tags": ["Hash map", "Binary search"], "tech": "Per-key history in time order; search the last ts ≤ query",
 "problem": ["set(key, value, timestamp) stores a value; get(key, timestamp) returns the value set at the largest timestamp_prev ≤ timestamp, or \"\" if none. Timestamps passed to set strictly increase.",
             "Each key keeps a list of (time, value) that's sorted for free, because times only increase. get is \"last entry with time ≤ t\", a binary search."],
 "bullets": ["1 ≤ timestamp ≤ 10⁷; up to 2 · 10⁵ calls."],
 "example": "set(\"foo\", \"bar\", 1)\nget(\"foo\", 1) → \"bar\"\nget(\"foo\", 3) → \"bar\"\nset(\"foo\", \"bar2\", 4)\nget(\"foo\", 4) → \"bar2\"\nget(\"foo\", 5) → \"bar2\"",
 "example_note": "get(\"foo\", 0) would return \"\".",
 "approaches": [
  {"title": "Scan the history backwards", "time": "set O(1), get O(n)", "space": "O(n)",
   "intuition": "walk the key's list from the newest entry until one is at or before t.",
   "steps": ["set: append (t, v).", "get: last entry with time ≤ t, else \"\"."],
   "note": "Slow when a key has a long history.",
   "code": """class TimeMap {
    private var m: [String: [(time: Int, value: String)]] = [:]
    func set(_ key: String, _ value: String, _ timestamp: Int) {
        m[key, default: []].append((timestamp, value))
    }
    func get(_ key: String, _ timestamp: Int) -> String {
        m[key]?.last { $0.time <= timestamp }?.value ?? ""
    }
}"""},
  {"title": "Binary search the history", "time": "set O(1), get O(log n)", "space": "O(n)",
   "intuition": "find the first entry with time &gt; t; the answer is the one before it.",
   "steps": ["lo = first index with time &gt; t.", "lo == 0 → \"\"; else history[lo − 1].value."],
   "note": "Upper-bound search, the same as bisect_right.",
   "code": """class TimeMap {
    private var m: [String: [(time: Int, value: String)]] = [:]
    func set(_ key: String, _ value: String, _ timestamp: Int) {
        m[key, default: []].append((timestamp, value))
    }
    func get(_ key: String, _ timestamp: Int) -> String {
        guard let h = m[key] else { return "" }
        var lo = 0, hi = h.count  // first entry with time > t
        while lo < hi {
            let mid = (lo + hi) / 2
            if h[mid].time <= timestamp { lo = mid + 1 } else { hi = mid }
        }
        return lo == 0 ? "" : h[lo - 1].value
    }
}"""},
 ],
 "dry": {"intro": "get(\"foo\", 3), history [(1, bar), (4, bar2)] · approach 2",
  "headers": ["lo", "hi", "mid", "h[mid].time ≤ 3?", "Move"],
  "rows": [["0","2","1","4, no","hi = 1"],["0","1","0","1, yes","lo = 1"],["1","1","","","h[0] = \"bar\" ✓"]],
  "hit": 2},
 "side": [["Backward scan", "O(n) get", "O(n)", "Few versions"],
          ["Binary search", "O(log n) get", "O(n)", "Default answer"]],
 "trigger": "\"Value as of time t\" with increasing writes → per-key <b>append-only history + upper-bound binary search</b>.",
 "edges": "Query before the first set → \"\" · unknown key · query exactly at a set time.",
 "related": "#1146 Snapshot Array · #2034 Stock Price Fluctuation · #704 Binary Search",
 "recall": "append (t, v); get = upper bound on time, return the entry before it.",
}

SNAPSHOT = {
 "id": "snapshot-array", "lc": 1146, "title": "Snapshot Array", "diff": "Medium",
 "tags": ["Binary search", "Versioning"], "tech": "Store changes per index, not copies of the array",
 "problem": ["An array of length n starts as zeros. set(index, val) writes; snap() takes a snapshot and returns its id (0, 1, 2, …); get(index, snap_id) returns the value at index when that snapshot was taken.",
             "Copying the whole array on each snap wastes memory when few cells change. Instead, each index keeps a list of (snap id, value) changes; a lookup is \"the last change made at or before snap_id\"."],
 "bullets": ["1 ≤ n ≤ 5 · 10⁴; up to 5 · 10⁴ calls in total."],
 "example": "SnapshotArray(3)\nset(0, 5)\nsnap()    → 0\nset(0, 6)\nget(0, 0) → 5",
 "example_note": "The later set(0, 6) belongs to snapshot 1.",
 "approaches": [
  {"title": "Copy the array on every snap", "time": "snap O(n), get O(1)", "space": "O(n · snaps)",
   "intuition": "keep the live array; snap appends a full copy.",
   "steps": ["set writes into cur.", "snap: snaps.append(cur); return the index.", "get: snaps[id][index]."],
   "note": "Up to 5 · 10⁴ × 5 · 10⁴ cells in the worst case.",
   "code": """class SnapshotArray {
    private var cur: [Int], snaps: [[Int]] = []
    init(_ length: Int) {
        cur = [Int](repeating: 0, count: length)
    }
    func set(_ index: Int, _ val: Int) { cur[index] = val }
    func snap() -> Int { snaps.append(cur); return snaps.count - 1 }
    func get(_ index: Int, _ snap_id: Int) -> Int {
        snaps[snap_id][index]
    }
}"""},
  {"title": "Per-index change history + binary search", "time": "set/snap O(1), get O(log k)", "space": "O(n + sets)",
   "intuition": "history[i] lists (snap, value), starting with (0, 0). A set in the current snap overwrites the last entry if it's from this snap; otherwise it appends. get finds the last entry with snap ≤ snap_id.",
   "steps": ["set: last.snap == snapId → overwrite, else append.", "snap: snapId += 1; return old id.", "get: upper bound on snap, take the entry before."],
   "note": "k = number of changes to that index.",
   "code": """class SnapshotArray {
    private var history: [[(snap: Int, val: Int)]]
    private var snapId = 0
    init(_ length: Int) {
        history = Array(repeating: [(snap: 0, val: 0)], count: length)
    }
    func set(_ index: Int, _ val: Int) {
        if history[index].last!.snap == snapId {  // same snap
            history[index][history[index].count - 1].val = val
        } else {
            history[index].append((snapId, val))
        }
    }
    func snap() -> Int { snapId += 1; return snapId - 1 }
    func get(_ index: Int, _ snap_id: Int) -> Int {
        let h = history[index]
        var lo = 0, hi = h.count  // first entry with snap > id
        while lo < hi {
            let mid = (lo + hi) / 2
            if h[mid].snap <= snap_id { lo = mid + 1 } else { hi = mid }
        }
        return h[lo - 1].val  // (0, 0) guarantees lo ≥ 1
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (history[0])",
  "headers": ["Call", "snapId", "history[0]", "Returns"],
  "rows": [["init","0","(0, 0)",""],["set(0, 5)","0","(0, 5) overwrite",""],["snap()","1","(0, 5)","0"],["set(0, 6)","1","(0, 5) (1, 6)",""],["get(0, 0)","1","last snap ≤ 0 → (0, 5)","5 ✓"]],
  "hit": 4},
 "side": [["Copy on snap", "O(n) snap", "O(n · snaps)", "Tiny arrays"],
          ["Change history", "O(log k) get", "O(n + sets)", "Default answer"]],
 "trigger": "Versioned values where few things change per version → store <b>changes with version ids</b>, binary-search by version.",
 "edges": "get before any set → 0 · several sets in one snap · snap with no changes.",
 "related": "#981 Time Based Key-Value Store · #1157 Online Majority Element In Subarray · #2034 Stock Price Fluctuation",
 "recall": "history[i] = [(snap, val)]; overwrite within the same snap; get = upper bound − 1.",
}

CODEC = {
 "id": "encode-decode-strings", "lc": 271, "title": "Encode and Decode Strings", "diff": "Medium",
 "tags": ["String design", "Length prefix", "Premium"], "tech": "Write each length before its string",
 "problem": ["Encode a list of strings into one string and decode it back to the same list. The strings can contain any of the 256 ASCII characters, including whatever delimiter you might pick.",
             "A plain delimiter breaks as soon as a string contains it. Either escape the delimiter, or write each string's length first so the decoder knows exactly how many characters to take, whatever they are."],
 "bullets": ["0 ≤ strs.length ≤ 200; each string up to 200 characters.", "LeetCode Premium problem; no Foundation needed."],
 "example": "[\"lint\", \"code\", \"love\", \"you\"]\n→ \"4#lint4#code4#love4#you\"\n[\"lint\", \"co#de\"]\n→ \"4#lint5#co#de\"",
 "example_note": "The # inside \"co#de\" is fine: the decoder already knows to take 5.",
 "approaches": [
  {"title": "Escape the delimiter", "time": "O(total length)", "space": "O(total length)",
   "intuition": "write every / as //, and end each string with /;. While decoding, // means a literal slash and /; means \"string over\".",
   "steps": ["Encode: double each /; append /;.", "Decode: / then ; → finish; / then / → add /; else add the character."],
   "note": "Works, but the escaping rules are easy to get subtly wrong.",
   "code": """func encode(_ strs: [String]) -> String {
    var out = ""
    for s in strs {
        for c in s { out += c == "/" ? "//" : String(c) }
        out += "/;"  // end of one string
    }
    return out
}

func decode(_ s: String) -> [String] {
    let c = Array(s)
    var out: [String] = [], cur = "", i = 0
    while i < c.count {
        if c[i] == "/" {
            if c[i + 1] == ";" { out.append(cur); cur = "" }
            else { cur.append("/") }  // escaped slash
            i += 2
        } else {
            cur.append(c[i]); i += 1
        }
    }
    return out
}"""},
  {"title": "Length prefix: \"len#string\"", "time": "O(total length)", "space": "O(total length)",
   "intuition": "write the byte count, a #, then the string. The decoder reads digits up to the first #, then takes exactly that many bytes, so # or digits inside the string don't matter.",
   "steps": ["Encode: \"\\(count)#\\(s)\" for each s.", "Decode: digits until #; len = Int(digits).", "Take len bytes; i = j + 1 + len."],
   "note": "The standard answer; it's how many wire formats frame messages.",
   "code": """func encode(_ strs: [String]) -> String {
    strs.map { "\\($0.utf8.count)#\\($0)" }.joined()
}

func decode(_ s: String) -> [String] {
    let b = Array(s.utf8)
    var out: [String] = [], i = 0
    while i < b.count {
        var j = i
        while b[j] != UInt8(ascii: "#") { j += 1 }  // read length
        let len = Int(String(decoding: b[i..<j], as: UTF8.self))!
        let start = j + 1
        out.append(String(decoding: b[start..<start + len],
                          as: UTF8.self))
        i = start + len
    }
    return out
}""",
   "why": "<b>Swift note:</b> working on <code>utf8</code> bytes keeps every index O(1). <code>String.count</code> counts Characters, which can differ from the byte length, so the length written must be <code>utf8.count</code>."},
 ],
 "dry": {"intro": "decode \"4#lint5#co#de\" · approach 2",
  "headers": ["i", "Digits", "len", "Take", "Next i"],
  "rows": [["0","4","4","lint","6"],["6","5","5","co#de","13 = end ✓"]],
  "hit": 1, "mono": [3]},
 "side": [["Escaping", "O(n)", "O(n)", "Delimiter-based formats"],
          ["Length prefix", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Pack arbitrary strings into one → <b>length-prefix framing</b> (or escaping); never a bare delimiter.",
 "edges": "Empty list · empty strings · strings containing # or digits · non-ASCII characters (use byte length).",
 "related": "#535 Encode and Decode TinyURL · #297 Serialize and Deserialize Binary Tree · #443 String Compression",
 "recall": "encode \"len#s\"; decode: read digits to #, take len bytes, repeat.",
}

RANDOMIZED_SET = {
 "id": "insert-delete-getrandom", "lc": 380, "title": "Insert Delete GetRandom O(1)", "diff": "Medium",
 "tags": ["Array + hash map", "Swap with last"], "tech": "Array for random picks, map for positions, delete by swapping in the last",
 "problem": ["Design a set with insert(val), remove(val) and getRandom(), each in average O(1). getRandom returns every current element with equal probability.",
             "An array gives a uniform random pick in O(1) but slow removal. A map from value to its array index finds it instantly; to remove without shifting, move the last element into the hole and drop the end."],
 "bullets": ["Up to 2 · 10⁵ calls; getRandom only when the set is non-empty."],
 "example": "insert(1) → true\nremove(2) → false\ninsert(2) → true\ngetRandom() → 1 or 2\nremove(1) → true\ninsert(2) → false\ngetRandom() → 2",
 "example_note": "After remove(1) the array holds just [2].",
 "approaches": [
  {"title": "Set + randomElement()", "time": "insert/remove O(1), random O(n)", "space": "O(n)",
   "intuition": "a Set does insert and remove in O(1), but it can't jump to a random element: randomElement() walks to a random index.",
   "steps": ["insert: set.insert(val).inserted.", "remove: set.remove(val) != nil.", "getRandom: set.randomElement()!."],
   "note": "Set indices aren't random access, so the random pick is O(n).",
   "code": """class RandomizedSet {
    private var s: Set<Int> = []
    func insert(_ val: Int) -> Bool { s.insert(val).inserted }
    func remove(_ val: Int) -> Bool { s.remove(val) != nil }
    func getRandom() -> Int { s.randomElement()! }  // O(n) walk
}"""},
  {"title": "Array + value → index map, swap-remove", "time": "O(1) average", "space": "O(n)",
   "intuition": "vals holds the elements; pos[v] is v's index. To remove v, copy the last value into v's slot, update its index, and pop the end.",
   "steps": ["insert: pos[val] = count; append.", "remove: i = pos[val]; vals[i] = last; pos[last] = i; removeLast; pos[val] = nil.", "getRandom: vals.randomElement()."],
   "note": "Order of updates matters when val is itself the last element: clearing pos[val] last keeps it correct.",
   "code": """class RandomizedSet {
    private var vals: [Int] = []
    private var pos: [Int: Int] = [:]  // value → index in vals
    func insert(_ val: Int) -> Bool {
        guard pos[val] == nil else { return false }
        pos[val] = vals.count
        vals.append(val)
        return true
    }
    func remove(_ val: Int) -> Bool {
        guard let i = pos[val] else { return false }
        let last = vals.last!
        vals[i] = last; pos[last] = i  // fill the hole
        vals.removeLast(); pos[val] = nil
        return true
    }
    func getRandom() -> Int { vals.randomElement()! }  // O(1)
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "vals", "pos", "Returns"],
  "rows": [["insert(1)","[1]","1→0","true"],["remove(2)","[1]","1→0","false"],["insert(2)","[1, 2]","1→0, 2→1","true"],["remove(1)","[2]","2→0","true (2 moved to 0)"],["insert(2)","[2]","2→0","false"],["getRandom","[2]","","2 ✓"]],
  "hit": 5},
 "side": [["Set", "O(n) random", "O(n)", "No random needed"],
          ["Array + map", "O(1)", "O(n)", "Default answer"]],
 "trigger": "O(1) delete <b>and</b> O(1) random/indexed access → array + value-to-index map, <b>swap with the last</b> on delete.",
 "edges": "Remove the last element itself · insert a duplicate · remove a missing value.",
 "related": "#381 Insert Delete GetRandom O(1) - Duplicates allowed · #710 Random Pick with Blacklist · #146 LRU Cache",
 "recall": "vals + pos; remove: vals[i] = last, pos[last] = i, pop, pos[val] = nil.",
}

BROWSER = {
 "id": "design-browser-history", "lc": 1472, "title": "Design Browser History", "diff": "Medium",
 "tags": ["Array + pointer", "Two stacks"], "tech": "A cursor into the visited list; visiting cuts off the forward part",
 "problem": ["Start on homepage. visit(url) goes to url and clears the forward history. back(steps) and forward(steps) move up to steps pages and return the current URL.",
             "Picture the history as one line of pages with a cursor. Back and forward just move the cursor (clamped to the ends). Visiting writes after the cursor and moves the end of the line to the cursor."],
 "bullets": ["Up to 5000 calls; 1 ≤ steps ≤ 100."],
 "example": "home \"lc\"; visit g, fb, yt\nback(1) → \"fb\"\nback(1) → \"g\"\nforward(1) → \"fb\"\nvisit(\"in\")\nforward(2) → \"in\"\nback(2) → \"g\"\nback(7) → \"lc\"",
 "example_note": "visit(\"in\") throws away \"yt\".",
 "approaches": [
  {"title": "Two stacks", "time": "O(steps) per move", "space": "O(n)",
   "intuition": "past holds pages up to the current one (current on top); future holds pages you went back from. Moving shifts pages between the stacks.",
   "steps": ["visit: push to past; clear future.", "back: move up to steps pages past → future (keep 1).", "forward: move up to steps future → past."],
   "note": "Natural, but each move costs O(steps).",
   "code": """class BrowserHistory {
    private var past: [String], future: [String] = []
    init(_ homepage: String) { past = [homepage] }  // top = now
    func visit(_ url: String) {
        past.append(url); future.removeAll()
    }
    func back(_ steps: Int) -> String {
        for _ in 0..<steps where past.count > 1 {
            future.append(past.removeLast())
        }
        return past.last!
    }
    func forward(_ steps: Int) -> String {
        for _ in 0..<steps where !future.isEmpty {
            past.append(future.removeLast())
        }
        return past.last!
    }
}"""},
  {"title": "One array, a cursor and a last index", "time": "O(1)", "space": "O(n)",
   "intuition": "pages[0…last] is the reachable history and cur is where you are. Back/forward clamp cur; visit writes at cur + 1 (reusing the slot) and sets last = cur.",
   "steps": ["visit: cur += 1; overwrite or append; last = cur.", "back: cur = max(0, cur − steps).", "forward: cur = min(last, cur + steps)."],
   "note": "Slots past last hold stale pages that are simply never read.",
   "code": """class BrowserHistory {
    private var pages: [String], cur = 0, last = 0
    init(_ homepage: String) { pages = [homepage] }
    func visit(_ url: String) {
        cur += 1
        if cur == pages.count { pages.append(url) }
        else { pages[cur] = url }  // reuse a stale slot
        last = cur  // forward history is gone
    }
    func back(_ steps: Int) -> String {
        cur = max(0, cur - steps); return pages[cur]
    }
    func forward(_ steps: Int) -> String {
        cur = min(last, cur + steps); return pages[cur]
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["Call", "pages", "cur", "last", "Returns"],
  "rows": [["visit ×3","lc g fb yt","3","3",""],["back(1), back(1)","lc g fb yt","1","3","fb, g"],["forward(1)","lc g fb yt","2","3","fb"],["visit(in)","lc g fb in","3","3",""],["forward(2)","","3","3","in"],["back(2), back(7)","","1 → 0","3","g, lc ✓"]],
  "hit": 5},
 "side": [["Two stacks", "O(steps)", "O(n)", "Easy to explain"],
          ["Array + cursor", "O(1)", "O(n)", "Default answer"]],
 "trigger": "Undo/redo or back/forward with \"new action clears redo\" → <b>array + cursor + end marker</b> (or two stacks).",
 "edges": "back past the homepage · forward past the end · visit after going back.",
 "related": "#2296 Design a Text Editor · #155 Min Stack · #1172 Dinner Plate Stacks",
 "recall": "visit: cur += 1, write, last = cur; back/forward: clamp cur to [0, last].",
}

TEXT_EDITOR = {
 "id": "design-text-editor", "lc": 2296, "title": "Design a Text Editor", "diff": "Hard",
 "tags": ["Two stacks", "Cursor"], "tech": "Characters left of the cursor on one stack, right of it on another",
 "problem": ["A text editor with a cursor. addText(text) types at the cursor; deleteText(k) deletes up to k characters to the left and returns how many; cursorLeft(k) / cursorRight(k) move up to k and return the last min(10, len) characters left of the cursor.",
             "Every operation happens at the cursor. Split the text there into two stacks: left holds the characters before the cursor (top = just left of it), right holds those after it, reversed. Moving the cursor pops from one and pushes onto the other."],
 "bullets": ["Up to 2 · 10⁴ calls; total characters typed ≤ 2 · 10⁴ … k ≤ 40.", "Follow-up: each call in O(k)."],
 "example": "addText(\"leetcode\")\ndeleteText(4)  → 4\naddText(\"practice\")\ncursorRight(3) → \"etpractice\"\ncursorLeft(8)  → \"leet\"\ndeleteText(10) → 4\ncursorLeft(2)  → \"\"\ncursorRight(6) → \"practi\"",
 "example_note": "cursorRight(3) can't move: nothing is to the right.",
 "approaches": [
  {"title": "One array and a cursor index", "time": "O(n) per edit", "space": "O(n)",
   "intuition": "keep the text as [Character] and an index. Inserting or deleting in the middle shifts everything after the cursor.",
   "steps": ["add: insert(contentsOf:at: cur); cur += count.", "delete: removeSubrange(cur − d ..&lt; cur).", "move: clamp cur; return text[max(0, cur − 10) ..&lt; cur]."],
   "note": "Fine for short texts; the shifting is the cost.",
   "code": """class TextEditor {
    private var text: [Character] = [], cur = 0
    func addText(_ s: String) {
        text.insert(contentsOf: s, at: cur); cur += s.count
    }
    func deleteText(_ k: Int) -> Int {
        let d = min(k, cur)
        text.removeSubrange(cur - d..<cur); cur -= d
        return d
    }
    func cursorLeft(_ k: Int) -> String {
        cur = max(0, cur - k); return tail()
    }
    func cursorRight(_ k: Int) -> String {
        cur = min(text.count, cur + k); return tail()
    }
    private func tail() -> String {
        String(text[max(0, cur - 10)..<cur])
    }
}"""},
  {"title": "Two stacks around the cursor", "time": "O(k) per call", "space": "O(n)",
   "intuition": "typing pushes onto left; deleting pops from left; moving left pops left and pushes right (and vice versa). The answer is the last 10 of left.",
   "steps": ["add: left += text.", "delete: d = min(k, left.count); removeLast(d).", "left/right: move min(k, count) characters across; return left.suffix(10)."],
   "note": "Nothing after the cursor ever shifts.",
   "code": """class TextEditor {
    private var left: [Character] = []   // before the cursor
    private var right: [Character] = []  // after it, reversed
    func addText(_ s: String) { left += s }
    func deleteText(_ k: Int) -> Int {
        let d = min(k, left.count)
        left.removeLast(d)
        return d
    }
    func cursorLeft(_ k: Int) -> String {
        for _ in 0..<min(k, left.count) {
            right.append(left.removeLast())
        }
        return String(left.suffix(10))
    }
    func cursorRight(_ k: Int) -> String {
        for _ in 0..<min(k, right.count) {
            left.append(right.removeLast())
        }
        return String(left.suffix(10))
    }
}"""},
 ],
 "dry": {"intro": "the example · approach 2 (right shown in text order)",
  "headers": ["Call", "left", "right", "Returns"],
  "rows": [["add(leetcode)","leetcode","",""],["delete(4)","leet","","4"],["add(practice)","leetpractice","",""],["right(3)","leetpractice","","etpractice"],["left(8)","leet","practice","leet"],["delete(10)","","practice","4"],["left(2), right(6)","practi","ce","\"\", practi ✓"]],
  "hit": 6, "mono": [1, 2]},
 "side": [["Array + index", "O(n) per edit", "O(n)", "Short texts"],
          ["Two stacks", "O(k) per call", "O(n)", "Default answer"]],
 "trigger": "Edits always at a cursor → <b>two stacks</b> (gap buffer): before and after the cursor.",
 "edges": "Delete more than exists · move past either end · fewer than 10 characters on the left.",
 "related": "#1472 Design Browser History · #1598 Crawler Log Folder · #844 Backspace String Compare",
 "recall": "left/right stacks; type → left; delete → pop left; move → shift between; return left.suffix(10).",
}

RATE = [LOGGER, HIT_COUNTER]
KV = [TIME_MAP, SNAPSHOT, CODEC]
RANDOM = [RANDOMIZED_SET]
HISTORY = [BROWSER, TEXT_EDITOR]
