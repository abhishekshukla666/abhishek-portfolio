# Topic 22 · Data Structure Design (AlgoMaster AM-600, sub-topic layout). 18 problems.
import ds_a, ds_b

TOPIC = {
    "num": "22",
    "name": "Data Structure Design",
    "slug": "dsdesign",
    "lead": "Design problems ask for a class whose operations each hit a time target. Write down every operation with its required cost, then pick one structure per job and link them: a <b>hash map</b> for lookup, a <b>doubly linked list</b> for O(1) reordering, an <b>array</b> for random access, a <b>heap</b> for \"best so far\", <b>binary search</b> over append-only history for \"as of time t\". When two structures hold the same items, delete lazily with ids instead of searching. <code>Heap&lt;T&gt;</code> is the struct from topic 19; linked-list nodes use <code>weak var prev</code> to avoid reference cycles.",
    "subtopics": [
        {"name": "Rate Limiting and Counters",
         "spot": "\"once per T seconds\", \"hits in the last T seconds\".",
         "move": "store the next allowed time per key, or a queue of timestamps whose expired front is dropped.",
         "template": """var q: [Int] = [], head = 0
func record(_ t: Int) { q.append(t) }
func count(at t: Int) -> Int {
    while head < q.count,
          q[head] <= t - window {
        head += 1  // expired
    }
    return q.count - head
}""",
         "ids": [p["id"] for p in ds_a.RATE]},
        {"name": "Key-Value Stores",
         "spot": "values that change over time and are read \"as of\" a version, or data that must survive a round trip.",
         "move": "append (version, value) per key, then binary-search the last version ≤ the query; frame strings with their length.",
         "template": """// last entry with time <= t
var lo = 0, hi = h.count
while lo < hi {
    let mid = (lo + hi) / 2
    if h[mid].time <= t { lo = mid + 1 }
    else { hi = mid }
}
let ans = lo == 0 ? nil : h[lo - 1]""",
         "ids": [p["id"] for p in ds_a.KV]},
        {"name": "Randomized Design",
         "spot": "O(1) insert and delete plus a uniformly random element.",
         "move": "array for the elements, map from value to index, delete by moving the last element into the hole.",
         "template": """let i = pos[val]!, last = vals.last!
vals[i] = last; pos[last] = i
vals.removeLast(); pos[val] = nil
vals.randomElement()  // O(1)""",
         "ids": [p["id"] for p in ds_a.RANDOM]},
        {"name": "History and Navigation",
         "spot": "back/forward, undo/redo, or edits at a cursor.",
         "move": "an array with a cursor and an end marker, or two stacks split at the cursor.",
         "template": """var left: [Character] = []   // before
var right: [Character] = []  // after, reversed
// move the cursor left by one:
right.append(left.removeLast())
// type at the cursor:
left.append(c)""",
         "ids": [p["id"] for p in ds_a.HISTORY]},
        {"name": "Cache Design",
         "spot": "fixed capacity with eviction by recency (LRU) or by use count (LFU), all O(1).",
         "move": "hash map from key to a node in a doubly linked list; move nodes to the front on use and evict from the back.",
         "template": """// sentinels: head.next = newest
func unlink(_ n: Node) {
    n.prev?.next = n.next
    n.next?.prev = n.prev
}
func pushFront(_ n: Node) {
    n.next = head.next; n.prev = head
    head.next?.prev = n; head.next = n
}""",
         "ids": [p["id"] for p in ds_b.CACHE]},
        {"name": "Frequency Structures",
         "spot": "pop or report by count, with ties broken by recency, under ±1 updates.",
         "move": "group items by count (a stack or bucket per count), or keep two structures and delete lazily by id.",
         "template": """// f-th copy of val goes on stack f
let f = freq[val, default: 0] + 1
freq[val] = f
if f == group.count { group.append([]) }
group[f].append(val)
// pop: group.last!.removeLast()""",
         "ids": [p["id"] for p in ds_b.FREQ]},
        {"name": "Complex System Design",
         "spot": "several entities with relationships (users, foods, files, ranges) and a query that ranks or aggregates them.",
         "move": "a dictionary per relationship, plus a heap, trie or sorted array for the ranking query; validate lazily on read.",
         "template": """// lazy heap: push new versions,
// skip stale tops when reading
while let t = h.top,
      t.version != current[t.key] {
    h.pop()
}
let best = h.top""",
         "ids": [p["id"] for p in ds_b.SYSTEMS]},
    ],
}

PROBLEMS = ds_a.RATE + ds_a.KV + ds_a.RANDOM + ds_a.HISTORY + ds_b.CACHE + ds_b.FREQ + ds_b.SYSTEMS
