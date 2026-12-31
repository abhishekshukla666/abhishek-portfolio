# Content for Topic 04 · Hash Tables (AlgoMaster AM-600).

TOPIC = {
    "num": "04",
    "name": "Hash Tables",
    "slug": "hashing",
    "lead": "Trade memory for speed: a Dictionary or Set answers \"have I seen this?\" and \"how many?\" in O(1) on average. Most problems here are one of four moves: count, remember the last index, group by a key, or check membership. When the keys are small integers or letters, a plain array beats a hash table.",
    "cheat_title": "Swift hashing toolkit",
    "cheat_mono": True,
    "cheat": {
        "headers": ["Swift", "What it does", "Cost"],
        "rows": [
            ["freq[x, default: 0] += 1", "Count occurrences without unwrapping", "O(1) avg"],
            ["seen.insert(x).inserted", "Add to a Set and learn if it was new", "O(1) avg"],
            ["Dictionary(grouping: xs) { key($0) }", "Group values by a computed key", "O(n)"],
            ["Dictionary(xs.map { ($0, 1) }, uniquingKeysWith: +)", "Build counts in one expression", "O(n)"],
            ["[Int](repeating: 0, count: 26)", "Counts for a fixed alphabet; no hashing", "O(1) per op"],
            ["struct Key: Hashable { … }", "Any struct of Hashable fields can be a key", "—"],
            ["a.intersection(b), a.subtracting(b)", "Set algebra", "O(min) / O(n)"],
            ["dict.reserveCapacity(n)", "Avoid rehashing while filling", "—"],
        ],
        "note": "<b>Hash table facts worth saying in an interview:</b> lookups are O(1) on <i>average</i>; many colliding keys make them O(n). Swift seeds its hash function randomly per run, so <code>hashValue</code> differs between launches and dictionary iteration order is unpredictable: never depend on either. Arrays, Strings, tuples-in-structs and Character are all Hashable; a <code>[Int]</code> of 26 counts is a valid key.",
    },
}


PROBLEMS = [
# ───────────────────────── Design HashMap
{
 "id": "design-hashmap", "lc": 706, "title": "Design HashMap", "diff": "Easy",
 "tags": ["Design", "Chaining"], "tech": "Buckets with chaining",
 "problem": ["Build a hash map without the built-in Dictionary: <code>put(key, value)</code>, <code>get(key)</code> returning −1 when absent, and <code>remove(key)</code>.",
             "Like a cloakroom with numbered hooks: the ticket number picks the hook, and several coats can share a hook if you check the ticket on each one."],
 "bullets": ["0 ≤ key, value ≤ 10⁶.", "At most 10⁴ calls in total."],
 "example": "put(1, 1); put(2, 2)\nget(1)    → 1\nget(3)    → -1\nput(2, 1) // update\nget(2)    → 1\nremove(2)\nget(2)    → -1",
 "example_note": "put on an existing key replaces its value.",
 "approaches": [
  {"tier": "Direct address", "title": "One slot per possible key", "time": "O(1)", "space": "O(10⁶)",
   "intuition": "keys are at most 10⁶, so use an array with one slot per key; −1 means empty.",
   "steps": ["<code>table[key] = value</code>.", "Read or reset the slot."],
   "note": "Fast, but allocates a million slots for at most 10⁴ keys.",
   "code": """class MyHashMap {
    private var table = [Int](repeating: -1, count: 1_000_001)
    init() {}
    func put(_ key: Int, _ value: Int) { table[key] = value }
    func get(_ key: Int) -> Int { table[key] }
    func remove(_ key: Int) { table[key] = -1 }
}"""},
  {"tier": "Better", "title": "Fixed buckets with chaining", "time": "O(n / b) avg", "space": "O(n + b)",
   "intuition": "<code>key % 1009</code> picks one of 1009 buckets; each bucket is a short list of (key, value) pairs. Colliding keys share a bucket.",
   "steps": ["Bucket = <code>key % size</code>.", "put: update the pair if present, else append.", "get / remove: scan that one bucket."],
   "note": "A prime bucket count spreads keys evenly.",
   "code": """class MyHashMap {
    private static let size = 1009  // prime
    private var buckets = [[(key: Int, value: Int)]](
        repeating: [], count: MyHashMap.size)

    init() {}

    func put(_ key: Int, _ value: Int) {
        let b = key % Self.size
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b][i].value = value
        } else {
            buckets[b].append((key, value))
        }
    }

    func get(_ key: Int) -> Int {
        let b = key % Self.size
        return buckets[b].first { $0.key == key }?.value ?? -1
    }

    func remove(_ key: Int) {
        buckets[key % Self.size].removeAll { $0.key == key }
    }
}"""},
  {"tier": "Optimal", "title": "Chaining that grows (load factor)", "time": "O(1) avg", "space": "O(n)",
   "intuition": "keep the average bucket short by doubling the bucket count when entries exceed 0.75 × buckets, then rehash everything. This is how real hash tables stay O(1).",
   "steps": ["Hash with <code>key.hashValue</code>, reduced as an unsigned value.", "After an insert, load &gt; 0.75 → double and rehash.", "Each resize is O(n), but they happen rarely: amortised O(1)."],
   "note": "Works for any number of keys.",
   "code": """class MyHashMap {
    typealias Entry = (key: Int, value: Int)
    private var buckets = [[Entry]](repeating: [], count: 8)
    private var count = 0

    init() {}

    private func slot(_ key: Int, _ n: Int) -> Int {
        Int(UInt(bitPattern: key.hashValue) % UInt(n))
    }

    func put(_ key: Int, _ value: Int) {
        let b = slot(key, buckets.count)
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b][i].value = value
            return
        }
        buckets[b].append((key, value))
        count += 1
        if count * 4 > buckets.count * 3 { grow() }  // > 0.75
    }

    func get(_ key: Int) -> Int {
        let b = slot(key, buckets.count)
        return buckets[b].first { $0.key == key }?.value ?? -1
    }

    func remove(_ key: Int) {
        let b = slot(key, buckets.count)
        if let i = buckets[b].firstIndex(where: { $0.key == key }) {
            buckets[b].remove(at: i)
            count -= 1
        }
    }

    private func grow() {
        let old = buckets
        buckets = [[Entry]](repeating: [], count: old.count * 2)
        for (k, v) in old.joined() {
            buckets[slot(k, buckets.count)].append((k, v))
        }
    }
}""",
   "why": "<b>Why <code>UInt(bitPattern:)</code>?</b> <code>hashValue</code> can be negative, and <code>abs(Int.min)</code> traps. Reinterpreting the bits as unsigned keeps the modulo safe. <b>Alternative design:</b> open addressing (linear probing) stores entries in one array and needs tombstones for deletes."},
 ],
 "dry": {"intro": "approach 2 with 1009 buckets · the example calls, plus one collision",
  "headers": ["Call", "Bucket", "Bucket after", "Returns"],
  "rows": [["put(1, 1)","1","[(1, 1)]","—"],["put(2, 2)","2","[(2, 2)]","—"],["put(1010, 5)","1010 % 1009 = 1","[(1, 1), (1010, 5)]","—"],
           ["get(1)","1","scan finds key 1","1"],["get(3)","3","[] (empty)","−1"],["put(2, 1)","2","[(2, 1)] (updated)","—"],
           ["remove(2)","2","[]","—"],["get(2)","2","[]","−1 ✓"]],
  "hit": 7, "mono": [0, 1, 2, 3], "note": "Keys 1 and 1010 collide in bucket 1; the chain keeps both."},
 "side": [["Direct address", "O(1)", "O(10⁶)", "Tiny fixed key range"],
          ["Fixed buckets", "O(n / b) avg", "O(n + b)", "Known, small n"],
          ["Growing buckets", "O(1) amortised", "O(n)", "General answer"]],
 "trigger": "\"Implement a hash map / set\" → hash to a bucket, <b>chain</b> collisions, <b>resize</b> when the load factor passes ~0.75.",
 "edges": "put on an existing key updates it · remove of a missing key does nothing · negative hash values · many keys in one bucket (worst case O(n)).",
 "related": "#705 Design HashSet · #146 LRU Cache · #380 Insert Delete GetRandom O(1)",
 "recall": "Bucket = hash % capacity; each bucket a list of (key, value). Update in place or append. Double and rehash past load 0.75. O(1) amortised.",
},
# ───────────────────────── Contains Duplicate
{
 "id": "contains-duplicate", "lc": 217, "title": "Contains Duplicate", "diff": "Easy",
 "tags": ["Set", "Early exit"], "tech": "Set insert, stop on repeat",
 "problem": ["Return <code>true</code> if any value appears <b>at least twice</b>.",
             "Like a guest list at the door: the moment someone gives a name that's already ticked, you know there's a duplicate."],
 "bullets": ["1 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹."],
 "example": "Input:  [1, 2, 3, 1]\nOutput: true\n\nInput:  [1, 2, 3, 4]\nOutput: false",
 "example_note": "1 appears twice in the first case.",
 "approaches": [
  {"title": "Compare every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "check every i &lt; j for equal values.",
   "steps": ["Two loops; equal → true."],
   "note": "5 × 10⁹ comparisons at the limit.",
   "code": """func containsDuplicate(_ nums: [Int]) -> Bool {
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] == nums[j] {
            return true
        }
    }
    return false
}"""},
  {"title": "Sort, then check neighbours", "time": "O(n log n)", "space": "O(n)",
   "intuition": "after sorting, equal values are next to each other.",
   "steps": ["Sort.", "Any <code>a[i] == a[i - 1]</code> → true."],
   "note": "No hashing; the copy and sort dominate.",
   "code": """func containsDuplicate(_ nums: [Int]) -> Bool {
    let a = nums.sorted()
    for i in a.indices.dropFirst() where a[i] == a[i - 1] {
        return true
    }
    return false
}"""},
  {"title": "Set with early exit", "time": "O(n)", "space": "O(n)",
   "intuition": "insert each value; <code>insert</code> tells you whether it was already there, so you can stop at the first repeat.",
   "steps": ["<code>seen.insert(x).inserted == false</code> → true."],
   "note": "Stops as soon as the answer is known.",
   "code": """func containsDuplicate(_ nums: [Int]) -> Bool {
    var seen = Set<Int>()
    seen.reserveCapacity(nums.count)
    for x in nums where !seen.insert(x).inserted {
        return true
    }
    return false
}""",
   "why": "<b>Swift one-liner:</b> <code>Set(nums).count != nums.count</code> is correct and short, but always hashes the whole array. The loop returns at the first duplicate."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 1]</code> · approach 3",
  "headers": ["x", "Already in seen?", "seen after"],
  "rows": [["1","no","{1}"],["2","no","{1, 2}"],["3","no","{1, 2, 3}"],["1","yes → true ✓","—"]],
  "hit": 3, "mono": [2], "note": "Four steps; on [1, 1, …] it would stop after two."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer only"],
          ["Sort + neighbours", "O(n log n)", "O(n)", "No hashing allowed"],
          ["Set, early exit", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"Has this been seen before?\" → a <b>Set</b>; use the result of <code>insert</code> to exit early.",
 "edges": "One element → false · all equal → true at index 1 · large negative and positive values.",
 "related": "#219 Contains Duplicate II · #220 Contains Duplicate III · #287 Find the Duplicate Number",
 "recall": "for x: if !seen.insert(x).inserted return true. O(n) time, O(n) space.",
},
# ───────────────────────── Word Pattern
{
 "id": "word-pattern", "lc": 290, "title": "Word Pattern", "diff": "Easy",
 "tags": ["Bijection", "Two maps"], "tech": "Two-way mapping",
 "problem": ["Does <code>s</code> follow <code>pattern</code>? Each letter must map to exactly one word, and each word to exactly one letter (a <b>bijection</b>).",
             "Like a codebook: \"a\" always means \"dog\", and \"dog\" is only ever written as \"a\"."],
 "bullets": ["1 ≤ |pattern| ≤ 300; 1 ≤ |s| ≤ 3000.", "Words are separated by single spaces."],
 "example": "pattern = \"abba\"\ns = \"dog cat cat dog\" → true\ns = \"dog cat cat fish\" → false\n\npattern = \"aaaa\"\ns = \"dog cat cat dog\" → false",
 "example_note": "\"aaaa\" fails because a can't mean both dog and cat.",
 "approaches": [
  {"title": "Check every pair of positions", "time": "O(n²)", "space": "O(n)",
   "intuition": "positions i and j must agree: equal letters exactly when the words are equal.",
   "steps": ["Counts differ → false.", "For every i, j: <code>(p[i] == p[j]) != (w[i] == w[j])</code> → false."],
   "note": "No maps, but quadratic.",
   "code": """func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    for i in p.indices {
        for j in p.indices where (p[i] == p[j]) != (w[i] == w[j]) {
            return false
        }
    }
    return true
}"""},
  {"title": "Two dictionaries", "time": "O(n)", "space": "O(n)",
   "intuition": "one map from letter to word, one from word to letter. A clash in either direction breaks the bijection.",
   "steps": ["Letter already mapped to another word → false.", "Word already mapped to another letter → false.", "Record both directions."],
   "note": "The standard answer.",
   "code": """func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    var p2w: [Character: Substring] = [:]
    var w2p: [Substring: Character] = [:]
    for (c, word) in zip(p, w) {
        if let m = p2w[c], m != word { return false }
        if let m = w2p[word], m != c { return false }
        p2w[c] = word
        w2p[word] = c
    }
    return true
}"""},
  {"title": "Compare first-seen positions", "time": "O(n)", "space": "O(n)",
   "intuition": "a bijection means each letter and its word were first seen at the <b>same</b> position. Store first positions and compare them.",
   "steps": ["<code>a = firstP[c] ?? i</code>, <code>b = firstW[w] ?? i</code>.", "a ≠ b → false.", "Remember first positions."],
   "note": "One comparison per position; generalises to many sequences.",
   "code": """func wordPattern(_ pattern: String, _ s: String) -> Bool {
    let p = Array(pattern), w = s.split(separator: " ")
    guard p.count == w.count else { return false }
    var firstP: [Character: Int] = [:]
    var firstW: [Substring: Int] = [:]
    for i in p.indices {
        let a = firstP[p[i]] ?? i, b = firstW[w[i]] ?? i
        if a != b { return false }
        firstP[p[i]] = a
        firstW[w[i]] = b
    }
    return true
}""",
   "why": "<b>Swift detail:</b> <code>split</code> returns <code>Substring</code>s that share the original string's storage. Using them as keys avoids copying every word into a new String."},
 ],
 "dry": {"intro": "pattern = <code>\"abba\"</code>, s = <code>\"dog cat cat dog\"</code> · approach 2",
  "headers": ["i", "Letter", "Word", "Check", "Maps after"],
  "rows": [["0","a","dog","both new","a→dog, dog→a"],["1","b","cat","both new","+ b→cat, cat→b"],["2","b","cat","b→cat ✓, cat→b ✓","unchanged"],["3","a","dog","a→dog ✓, dog→a ✓","→ true ✓"]],
  "hit": 3, "mono": [9], "note": "With \"dog cat cat fish\", step 3 finds a→dog but sees fish: false."},
 "side": [["Every pair", "O(n²)", "O(n)", "Opening answer"],
          ["Two dictionaries", "O(n)", "O(n)", "Default answer"],
          ["First-seen positions", "O(n)", "O(n)", "Same idea, one check"]],
 "trigger": "\"One-to-one mapping\" between two sequences → check <b>both directions</b> (two maps), or compare first-seen positions.",
 "edges": "Different counts → false · one direction OK but not the other (\"abba\" vs \"dog dog dog dog\") · single letter and single word.",
 "related": "#205 Isomorphic Strings · #291 Word Pattern II · #890 Find and Replace Pattern",
 "recall": "Lengths equal; map letter→word and word→letter; any mismatch → false. O(n).",
},
# ───────────────────────── First Unique Character
{
 "id": "first-unique-character", "lc": 387, "title": "First Unique Character in a String", "diff": "Easy",
 "tags": ["Counting", "Two passes"], "tech": "Count, then scan",
 "problem": ["Return the index of the <b>first character that appears only once</b>, or −1 if there's none.",
             "Like a class photo: find the first student in the row whose name nobody else shares."],
 "bullets": ["1 ≤ n ≤ 10⁵; lowercase letters."],
 "example": "Input:  \"leetcode\"     → 0\nInput:  \"loveleetcode\" → 2\nInput:  \"aabb\"         → -1",
 "example_note": "In \"loveleetcode\", l and o repeat; v at index 2 doesn't.",
 "approaches": [
  {"title": "Count each character by scanning", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each index, check whether the same character appears anywhere else.",
   "steps": ["For each i: does any j ≠ i hold the same character?", "No → return i."],
   "note": "Quadratic.",
   "code": """func firstUniqChar(_ s: String) -> Int {
    let a = Array(s.utf8)
    for i in a.indices {
        let repeated = a.indices.contains { $0 != i && a[$0] == a[i] }
        if !repeated { return i }
    }
    return -1
}"""},
  {"title": "Dictionary counts, then scan", "time": "O(n)", "space": "O(k)",
   "intuition": "count every character first; then the first character with count 1 is the answer.",
   "steps": ["Count.", "Scan in order; count 1 → return its index."],
   "note": "Works for any characters.",
   "code": """func firstUniqChar(_ s: String) -> Int {
    var freq: [Character: Int] = [:]
    for ch in s { freq[ch, default: 0] += 1 }
    for (i, ch) in s.enumerated() where freq[ch] == 1 {
        return i
    }
    return -1
}"""},
  {"title": "26 counters, then scan", "time": "O(n)", "space": "O(1)",
   "intuition": "lowercase only, so a fixed array of 26 counts replaces the dictionary.",
   "steps": ["<code>count[byte - 97] += 1</code>.", "First index with count 1."],
   "note": "No hashing at all.",
   "code": """func firstUniqChar(_ s: String) -> Int {
    let a = Array(s.utf8)
    var count = [Int](repeating: 0, count: 26)
    for c in a { count[Int(c) - 97] += 1 }
    for i in a.indices where count[Int(a[i]) - 97] == 1 {
        return i
    }
    return -1
}""",
   "why": "<b>Why <code>enumerated()</code> works in version 2:</b> it counts Characters, which matches LeetCode's index for ASCII input. For general Unicode text, \"index\" would need to mean a String.Index, not an integer."},
 ],
 "dry": {"intro": "s = <code>\"loveleetcode\"</code> · approach 3",
  "headers": ["Character", "Count"],
  "rows": [["l","2"],["o","2"],["v","1 → first with count 1, at index 2 ✓"],["e","4"],["t, c, d","1 each (later)"]],
  "hit": 2, "note": "The second pass stops at index 2."},
 "side": [["Scan for each index", "O(n²)", "O(n)", "Opening answer"],
          ["Dictionary counts", "O(n)", "O(k)", "Any alphabet"],
          ["26 counters", "O(n)", "O(1)", "Default for lowercase"]],
 "trigger": "\"First element that is unique\" → <b>count first</b>, then scan in the original order.",
 "edges": "All characters repeat → −1 · single character → 0 · the unique character is last.",
 "related": "#383 Ransom Note · #242 Valid Anagram · #451 Sort Characters by Frequency",
 "recall": "Count all characters; return the first index whose count is 1. O(n), O(1) with 26 counters.",
},
# ───────────────────────── Find All Numbers Disappeared
{
 "id": "numbers-disappeared", "lc": 448, "title": "Find All Numbers Disappeared in an Array", "diff": "Easy",
 "tags": ["Index as hash", "Sign marking"], "tech": "Mark seen by negating",
 "problem": ["<code>nums</code> has n values in <code>1…n</code>; some appear twice, so others are missing. Return all the <b>missing</b> values.",
             "Like checking hotel rooms 1 to n: each guest puts a sticker on their own room's door, and the doors without stickers belong to nobody."],
 "bullets": ["1 ≤ n ≤ 10⁵; 1 ≤ nums[i] ≤ n.", "Follow-up: no extra space (the output doesn't count)."],
 "example": "Input:  [4, 3, 2, 7, 8, 2, 3, 1]\nOutput: [5, 6]\n\nInput:  [1, 1]\nOutput: [2]",
 "example_note": "2 and 3 appear twice; 5 and 6 never do.",
 "approaches": [
  {"title": "Search for each value", "time": "O(n²)", "space": "O(1)",
   "intuition": "for every v in 1…n, check whether the array contains it.",
   "steps": ["<code>!nums.contains(v)</code> → missing."],
   "note": "n searches of n elements.",
   "code": """func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    (1...nums.count).filter { !nums.contains($0) }
}"""},
  {"title": "Set of present values", "time": "O(n)", "space": "O(n)",
   "intuition": "put every value in a Set, then list 1…n not in it.",
   "steps": ["<code>present = Set(nums)</code>.", "Filter 1…n."],
   "note": "Breaks the no-extra-space follow-up.",
   "code": """func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    let present = Set(nums)
    return (1...nums.count).filter { !present.contains($0) }
}"""},
  {"title": "Mark by negating the home index", "time": "O(n)", "space": "O(1) extra",
   "intuition": "value v's home is index v − 1. Make the number there negative to record \"v was seen\". Indices still positive at the end were never visited.",
   "steps": ["<code>home = abs(a[i]) - 1</code>; negate <code>a[home]</code> if positive.", "Indices with a positive value → missing <code>i + 1</code>."],
   "note": "<code>abs</code> because the value may already have been negated.",
   "code": """func findDisappearedNumbers(_ nums: [Int]) -> [Int] {
    var a = nums  // LeetCode passes nums by value
    for i in a.indices {
        let home = abs(a[i]) - 1
        if a[home] > 0 { a[home] = -a[home] }  // mark seen
    }
    return a.indices.filter { a[$0] > 0 }.map { $0 + 1 }
}""",
   "why": "<b>Why this is a hash table:</b> the array itself is the table, with the index as the key and the sign bit as the \"seen\" flag. Cyclic sort (Sorting notes) solves the same problem by swapping values home instead."},
 ],
 "dry": {"intro": "nums = <code>[4, 3, 2, 7, 8, 2, 3, 1]</code> · approach 3",
  "headers": ["i", "|a[i]|", "Home index", "Array after"],
  "rows": [["0","4","3","[4, 3, 2, -7, 8, 2, 3, 1]"],["1","3","2","[4, 3, -2, -7, 8, 2, 3, 1]"],["2","2","1","[4, -3, -2, -7, 8, 2, 3, 1]"],
           ["3","7","6","[4, -3, -2, -7, 8, 2, -3, 1]"],["4","8","7","[4, -3, -2, -7, 8, 2, -3, -1]"],["5, 6","2, 3","1, 2","already negative"],
           ["7","1","0","[-4, -3, -2, -7, 8, 2, -3, -1]"],["scan","—","4, 5 positive","→ [5, 6] ✓"]],
  "hit": 7, "mono": [3], "note": "Indices 4 and 5 were never marked, so 5 and 6 are missing."},
 "side": [["Search each value", "O(n²)", "O(1)", "Opening answer"],
          ["Set", "O(n)", "O(n)", "Simplest linear"],
          ["Sign marking", "O(n)", "O(1) extra", "The follow-up answer"]],
 "trigger": "Values in <b>1…n</b> and O(1) extra space → use the <b>array as its own hash table</b>: negate (or swap) at index value − 1.",
 "edges": "Read with <code>abs</code> (values may be negated already) · no missing values → [] · duplicates don't double-negate (check &gt; 0 first).",
 "related": "#442 Find All Duplicates in an Array · #41 First Missing Positive · #268 Missing Number · #645 Set Mismatch",
 "recall": "For each value v: negate a[|v| − 1] if positive. Indices still positive → i + 1 is missing. O(n), O(1).",
},
# ───────────────────────── Maximum Number of Balloons
{
 "id": "max-balloons", "lc": 1189, "title": "Maximum Number of Balloons", "diff": "Easy",
 "tags": ["Counting", "Bottleneck"], "tech": "Count, divide, take the min",
 "problem": ["Each character of <code>text</code> can be used once. How many copies of the word <b>\"balloon\"</b> can you form?",
             "Like baking with a recipe: the ingredient you run out of first decides how many batches you can make."],
 "bullets": ["1 ≤ |text| ≤ 10⁴; lowercase letters.", "\"balloon\" needs b, a, n once and l, o twice."],
 "example": "Input:  \"nlaebolko\"         → 1\nInput:  \"loonbalxballpoon\"  → 2\nInput:  \"leetcode\"          → 0",
 "example_note": "The second text has b×2, a×2, l×4, o×4, n×2.",
 "approaches": [
  {"title": "Build words until stuck", "time": "O(n · w)", "space": "O(n)",
   "intuition": "repeatedly remove the letters of \"balloon\" from a pool; count complete words.",
   "steps": ["For each letter of the word: find and remove it.", "Missing → return the count so far."],
   "note": "Each removal scans the pool.",
   "code": """func maxNumberOfBalloons(_ text: String) -> Int {
    var pool = Array(text)
    var made = 0
    while true {
        for ch in "balloon" {
            guard let i = pool.firstIndex(of: ch) else {
                return made
            }
            pool.remove(at: i)
        }
        made += 1
    }
}"""},
  {"title": "Count letters, divide by need", "time": "O(n)", "space": "O(1)",
   "intuition": "count the five letters; l and o are needed twice, so halve them. The smallest result is the answer.",
   "steps": ["Count with a dictionary.", "<code>min(b, a, l / 2, o / 2, n)</code>."],
   "note": "Clear and linear.",
   "code": """func maxNumberOfBalloons(_ text: String) -> Int {
    var c: [Character: Int] = [:]
    for ch in text { c[ch, default: 0] += 1 }
    return min(c["b", default: 0], c["a", default: 0],
               c["l", default: 0] / 2, c["o", default: 0] / 2,
               c["n", default: 0])
}"""},
  {"title": "Generalise: any target word", "time": "O(n + m)", "space": "O(1)",
   "intuition": "count the text and the target word with 26 counters each; the answer is the minimum of <code>have / need</code> over the target's letters.",
   "steps": ["Count text and word.", "For each needed letter: <code>have / need</code>.", "Take the minimum."],
   "note": "The same code answers \"how many copies of any word\" (#2287).",
   "code": """func maxNumberOfBalloons(_ text: String) -> Int {
    maxCopies(of: "balloon", from: text)
}

func maxCopies(of word: String, from text: String) -> Int {
    var have = [Int](repeating: 0, count: 26)
    var need = [Int](repeating: 0, count: 26)
    for c in text.utf8 { have[Int(c) - 97] += 1 }
    for c in word.utf8 { need[Int(c) - 97] += 1 }
    var best = Int.max
    for i in 0..<26 where need[i] > 0 {
        best = min(best, have[i] / need[i])
    }
    return best
}""",
   "why": "<b>Bottleneck thinking:</b> the answer is the minimum ratio of available to required across ingredients. It shows up again in recipe, resource-allocation and \"rearrange characters\" problems."},
 ],
 "dry": {"intro": "text = <code>\"loonbalxballpoon\"</code>",
  "headers": ["Letter", "Have", "Needed per word", "Words possible"],
  "rows": [["b","2","1","2"],["a","2","1","2"],["l","4","2","2"],["o","4","2","2"],["n","2","1","2 → min = 2 ✓"]],
  "hit": 4, "note": "Every letter allows exactly 2 words here; the x and p don't matter."},
 "side": [["Build until stuck", "O(n · w)", "O(n)", "Simulates the story"],
          ["Count + min", "O(n)", "O(1)", "Default answer"],
          ["Any target word", "O(n + m)", "O(1)", "Reusable"]],
 "trigger": "\"How many times can you form X from Y\" → count both, answer = <b>min over letters of have / need</b>.",
 "edges": "A needed letter missing entirely → 0 · l and o need integer division by 2 · extra letters don't matter.",
 "related": "#2287 Rearrange Characters to Make Target String · #383 Ransom Note · #1160 Find Words That Can Be Formed by Characters",
 "recall": "Count letters; answer = min(b, a, l / 2, o / 2, n). In general min(have / need). O(n).",
},
# ───────────────────────── Number of Good Pairs
{
 "id": "good-pairs", "lc": 1512, "title": "Number of Good Pairs", "diff": "Easy",
 "tags": ["Counting", "Pairs so far"], "tech": "Add the count seen so far",
 "problem": ["Count pairs <code>(i, j)</code> with <b>i &lt; j</b> and <code>nums[i] == nums[j]</code>.",
             "Like handshakes at a party: each new guest shakes hands with everyone already there who has the same name."],
 "bullets": ["1 ≤ n ≤ 100; 1 ≤ nums[i] ≤ 100."],
 "example": "Input:  [1, 2, 3, 1, 1, 3]\nOutput: 4\n\nInput:  [1, 1, 1, 1]\nOutput: 6",
 "example_note": "Pairs (0,3), (0,4), (3,4) for the 1s and (2,5) for the 3s.",
 "approaches": [
  {"title": "Check every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "count all i &lt; j with equal values.",
   "steps": ["Two loops; equal → count."],
   "note": "Fine for n ≤ 100, but quadratic.",
   "code": """func numIdenticalPairs(_ nums: [Int]) -> Int {
    var pairs = 0
    for i in nums.indices {
        for j in (i + 1)..<nums.count where nums[i] == nums[j] {
            pairs += 1
        }
    }
    return pairs
}"""},
  {"title": "Count, then c(c − 1)/2", "time": "O(n)", "space": "O(k)",
   "intuition": "a value appearing c times forms c choose 2 = c(c − 1)/2 pairs.",
   "steps": ["Count each value.", "Sum <code>c * (c - 1) / 2</code>."],
   "note": "Two passes.",
   "code": """func numIdenticalPairs(_ nums: [Int]) -> Int {
    var freq: [Int: Int] = [:]
    for x in nums { freq[x, default: 0] += 1 }
    return freq.values.reduce(0) { $0 + $1 * ($1 - 1) / 2 }
}"""},
  {"title": "Add the count seen so far", "time": "O(n)", "space": "O(k)",
   "intuition": "when x arrives, it pairs with every earlier x. Add the current count, then increment it.",
   "steps": ["<code>pairs += count[x]</code>.", "<code>count[x] += 1</code>."],
   "note": "One pass; the same idea as \"subarrays ending here\".",
   "code": """func numIdenticalPairs(_ nums: [Int]) -> Int {
    var count = [Int](repeating: 0, count: 101)  // values ≤ 100
    var pairs = 0
    for x in nums {
        pairs += count[x]  // pairs with every earlier x
        count[x] += 1
    }
    return pairs
}""",
   "why": "<b>Why it's the same total:</b> the kth copy of a value adds k − 1 pairs, and 0 + 1 + … + (c − 1) = c(c − 1)/2. The running version generalises to \"pairs with difference k\" or \"pairs summing to k\" by looking up a different key."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 1, 1, 3]</code> · approach 3",
  "headers": ["x", "count[x] before", "pairs"],
  "rows": [["1","0","0"],["2","0","0"],["3","0","0"],["1","1","1"],["1","2","3"],["3","1","4 ✓"]],
  "hit": 5, "note": "The third 1 pairs with both earlier 1s."},
 "side": [["Every pair", "O(n²)", "O(1)", "Opening answer"],
          ["c(c − 1)/2", "O(n)", "O(k)", "Shows the maths"],
          ["Running count", "O(n)", "O(k)", "Default answer"]],
 "trigger": "\"Count pairs i &lt; j with a property\" → for each j, <b>add how many earlier elements match</b> (a running count).",
 "edges": "No repeats → 0 · all equal → n(n − 1)/2 · values up to 100 fit a fixed array.",
 "related": "#1 Two Sum · #2006 Count Number of Pairs With Absolute Difference K · #1010 Pairs of Songs With Total Durations Divisible by 60",
 "recall": "pairs += count[x]; count[x] += 1. Each new copy pairs with every earlier copy. O(n).",
},
# ───────────────────────── Isomorphic Strings
{
 "id": "isomorphic-strings", "lc": 205, "title": "Isomorphic Strings", "diff": "Easy",
 "tags": ["Bijection", "Last-seen index"], "tech": "Same last-seen positions",
 "problem": ["Can the characters of <code>s</code> be replaced to get <code>t</code>, so that each character maps to exactly one character and no two characters map to the same one?",
             "Like a substitution cipher: once p becomes t, every p must become t, and nothing else may become t."],
 "bullets": ["1 ≤ n ≤ 5 × 10⁴; |s| = |t|.", "Any ASCII characters."],
 "example": "s = \"egg\",   t = \"add\"   → true\ns = \"foo\",   t = \"bar\"   → false\ns = \"paper\", t = \"title\" → true",
 "example_note": "\"foo\" fails: o would have to map to both a and r.",
 "approaches": [
  {"title": "Check every pair of positions", "time": "O(n²)", "space": "O(n)",
   "intuition": "positions i and j must agree: equal in s exactly when equal in t.",
   "steps": ["For every i, j: <code>(s[i] == s[j]) != (t[i] == t[j])</code> → false."],
   "note": "Quadratic.",
   "code": """func isIsomorphic(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    for i in a.indices {
        for j in a.indices where (a[i] == a[j]) != (b[i] == b[j]) {
            return false
        }
    }
    return true
}"""},
  {"title": "Two dictionaries", "time": "O(n)", "space": "O(k)",
   "intuition": "map s→t and t→s; a clash in either direction means it's not a bijection.",
   "steps": ["Existing s→t mapping differs → false.", "Existing t→s mapping differs → false.", "Record both."],
   "note": "Exactly Word Pattern with characters.",
   "code": """func isIsomorphic(_ s: String, _ t: String) -> Bool {
    var s2t: [Character: Character] = [:]
    var t2s: [Character: Character] = [:]
    for (x, y) in zip(s, t) {
        if let m = s2t[x], m != y { return false }
        if let m = t2s[y], m != x { return false }
        s2t[x] = y
        t2s[y] = x
    }
    return true
}"""},
  {"title": "Last-seen index arrays", "time": "O(n)", "space": "O(1)",
   "intuition": "two arrays of 256 store where each byte was last seen in s and in t. A bijection means s[i] and t[i] were always last seen at the same position.",
   "steps": ["<code>lastS[s[i]] != lastT[t[i]]</code> → false.", "Set both to i."],
   "note": "Fixed-size arrays instead of hashing.",
   "code": """func isIsomorphic(_ s: String, _ t: String) -> Bool {
    let a = Array(s.utf8), b = Array(t.utf8)
    var lastS = [Int](repeating: -1, count: 256)
    var lastT = [Int](repeating: -1, count: 256)
    for i in a.indices {
        let x = Int(a[i]), y = Int(b[i])
        if lastS[x] != lastT[y] { return false }
        lastS[x] = i
        lastT[y] = i
    }
    return true
}""",
   "why": "<b>Why last-seen works:</b> if x always pairs with y, they appear at exactly the same positions, so their last positions always match. Any break in the pairing shows up as different last positions at that step."},
 ],
 "dry": {"intro": "s = <code>\"paper\"</code>, t = <code>\"title\"</code> · approach 3",
  "headers": ["i", "s[i]", "t[i]", "lastS[s[i]]", "lastT[t[i]]", "Match?"],
  "rows": [["0","p","t","−1","−1","yes"],["1","a","i","−1","−1","yes"],["2","p","t","0","0","yes"],["3","e","l","−1","−1","yes"],["4","r","e","−1","−1","yes → true ✓"]],
  "hit": 4, "note": "p and t were both last seen at index 0 when they meet again at index 2."},
 "side": [["Every pair", "O(n²)", "O(n)", "Opening answer"],
          ["Two dictionaries", "O(n)", "O(k)", "Any character set"],
          ["Last-seen arrays", "O(n)", "O(1)", "Default for ASCII"]],
 "trigger": "\"Consistent one-to-one character mapping\" → check both directions, or compare <b>last-seen positions</b>.",
 "edges": "Two characters mapping to one (\"ab\" → \"aa\") · a character mapping to itself is allowed · |s| = 1 → true.",
 "related": "#290 Word Pattern · #890 Find and Replace Pattern · #249 Group Shifted Strings",
 "recall": "For each i: lastS[s[i]] must equal lastT[t[i]]; then set both to i. O(n), O(1) with 256-slot arrays.",
},
# ───────────────────────── Ransom Note
{
 "id": "ransom-note", "lc": 383, "title": "Ransom Note", "diff": "Easy",
 "tags": ["Counting", "Have vs need"], "tech": "Count magazine, spend on note",
 "problem": ["Can <code>ransomNote</code> be built from the letters of <code>magazine</code>, using each magazine letter at most once?",
             "Like cutting letters out of a magazine: each cut-out can only be glued down once."],
 "bullets": ["1 ≤ lengths ≤ 10⁵; lowercase letters."],
 "example": "note = \"a\",  magazine = \"b\"   → false\nnote = \"aa\", magazine = \"ab\"  → false\nnote = \"aa\", magazine = \"aab\" → true",
 "example_note": "Two a's are needed; \"ab\" has only one.",
 "approaches": [
  {"title": "Cross off letters one by one", "time": "O(m · n)", "space": "O(n)",
   "intuition": "for each note letter, find and remove a matching letter from the magazine.",
   "steps": ["Find the letter in the pool; missing → false.", "Remove it."],
   "note": "Each search and removal is O(n).",
   "code": """func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    var pool = Array(magazine)
    for ch in ransomNote {
        guard let i = pool.firstIndex(of: ch) else { return false }
        pool.remove(at: i)
    }
    return true
}"""},
  {"title": "Dictionary of counts", "time": "O(m + n)", "space": "O(k)",
   "intuition": "count the magazine, then spend those counts on the note. A count going below zero means a missing letter.",
   "steps": ["Count magazine letters.", "For each note letter: decrement; below 0 → false."],
   "note": "Works for any alphabet.",
   "code": """func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    var have: [Character: Int] = [:]
    for ch in magazine { have[ch, default: 0] += 1 }
    for ch in ransomNote {
        have[ch, default: 0] -= 1
        if have[ch]! < 0 { return false }
    }
    return true
}"""},
  {"title": "26 counters with an early length check", "time": "O(m + n)", "space": "O(1)",
   "intuition": "a longer note can never fit. Otherwise, the same counting with a fixed array.",
   "steps": ["Note longer than magazine → false.", "Count magazine bytes.", "Spend on the note; negative → false."],
   "note": "No hashing.",
   "code": """func canConstruct(_ ransomNote: String, _ magazine: String) -> Bool {
    guard ransomNote.utf8.count <= magazine.utf8.count else {
        return false
    }
    var have = [Int](repeating: 0, count: 26)
    for c in magazine.utf8 { have[Int(c) - 97] += 1 }
    for c in ransomNote.utf8 {
        have[Int(c) - 97] -= 1
        if have[Int(c) - 97] < 0 { return false }
    }
    return true
}""",
   "why": "<b>Swift detail:</b> <code>utf8.count</code> is O(1) for native strings, while <code>count</code> walks the whole string to count Characters. That makes the early length check essentially free."},
 ],
 "dry": {"intro": "note = <code>\"aa\"</code>, magazine = <code>\"aab\"</code> · approach 3",
  "headers": ["Step", "Letter", "have[a]", "have[b]"],
  "rows": [["count magazine","—","2","1"],["note[0]","a","1","1"],["note[1]","a","0","1 → never negative → true ✓"]],
  "hit": 2, "note": "With magazine \"ab\", have[a] would reach −1 at the second a."},
 "side": [["Cross off letters", "O(m · n)", "O(n)", "Simulates the story"],
          ["Dictionary", "O(m + n)", "O(k)", "Any alphabet"],
          ["26 counters", "O(m + n)", "O(1)", "Default answer"]],
 "trigger": "\"Can A be built from the pieces of B\" → count B, <b>spend the counts</b> on A, fail on a negative.",
 "edges": "Note longer than magazine → false straight away · a letter missing from the magazine · repeated letters in the note.",
 "related": "#242 Valid Anagram · #1189 Maximum Number of Balloons · #2287 Rearrange Characters to Make Target String",
 "recall": "Count magazine letters; for each note letter decrement; any negative → false. O(m + n), O(1).",
},
# ───────────────────────── Contains Duplicate II
{
 "id": "contains-duplicate-ii", "lc": 219, "title": "Contains Duplicate II", "diff": "Easy",
 "tags": ["Last index", "Sliding window"], "tech": "Last index or window Set",
 "problem": ["Return <code>true</code> if two <b>equal</b> values sit at most <b>k</b> positions apart: <code>nums[i] == nums[j]</code> and <code>|i − j| ≤ k</code>.",
             "Like spotting the same car twice within k minutes on a traffic camera."],
 "bullets": ["1 ≤ n ≤ 10⁵; 0 ≤ k ≤ 10⁵."],
 "example": "nums = [1, 2, 3, 1], k = 3       → true\nnums = [1, 0, 1, 1], k = 1       → true\nnums = [1, 2, 3, 1, 2, 3], k = 2 → false",
 "example_note": "In the last case, equal values are always 3 apart.",
 "approaches": [
  {"title": "Check the next k values", "time": "O(n · k)", "space": "O(1)",
   "intuition": "for each i, compare with the following k elements.",
   "steps": ["For j in i + 1 … i + k: equal → true."],
   "note": "Up to 10¹⁰ comparisons when k is large.",
   "code": """func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    for i in nums.indices {
        let end = min(nums.count, i + k + 1)
        for j in (i + 1)..<max(i + 1, end) where nums[j] == nums[i] {
            return true
        }
    }
    return false
}"""},
  {"title": "Remember the last index of each value", "time": "O(n)", "space": "O(n)",
   "intuition": "only the most recent previous occurrence matters: it's the closest one.",
   "steps": ["<code>last[x]</code> exists and <code>i - last[x] &lt;= k</code> → true.", "<code>last[x] = i</code>."],
   "note": "One pass; the map can grow to n entries.",
   "code": """func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    var last: [Int: Int] = [:]
    for (i, x) in nums.enumerated() {
        if let j = last[x], i - j <= k { return true }
        last[x] = i
    }
    return false
}"""},
  {"title": "Sliding window Set of size k", "time": "O(n)", "space": "O(k)",
   "intuition": "keep only the last k values in a Set. A value already in the window is a duplicate within k.",
   "steps": ["x in window → true.", "Insert x.", "Window larger than k → remove <code>nums[i - k]</code>."],
   "note": "Memory bounded by k instead of n.",
   "code": """func containsNearbyDuplicate(_ nums: [Int], _ k: Int) -> Bool {
    var window = Set<Int>()
    for (i, x) in nums.enumerated() {
        if !window.insert(x).inserted { return true }
        if window.count > k { window.remove(nums[i - k]) }
    }
    return false
}""",
   "why": "<b>Why the window removal is right:</b> after inserting index i, the window must hold indices i − k + 1 … i. When it reaches k + 1 values, index i − k is the one falling out. With k = 0 the window empties every step, so the answer is always false."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 1]</code>, k = 3 · approach 2",
  "headers": ["i", "x", "last[x]", "i − last[x]", "Result"],
  "rows": [["0","1","—","—","last[1] = 0"],["1","2","—","—","last[2] = 1"],["2","3","—","—","last[3] = 2"],["3","1","0","3 ≤ 3","true ✓"]],
  "hit": 3, "mono": [4], "note": "The two 1s are exactly k apart, which counts."},
 "side": [["Next k values", "O(n · k)", "O(1)", "Small k"],
          ["Last index map", "O(n)", "O(n)", "Simplest linear"],
          ["Window Set", "O(n)", "O(k)", "Memory bounded by k"]],
 "trigger": "\"Duplicate within distance k\" → a <b>sliding window</b> of the last k values, or the last index of each value.",
 "edges": "k = 0 → always false · k ≥ n → same as Contains Duplicate · |i − j| exactly k counts.",
 "related": "#217 Contains Duplicate · #220 Contains Duplicate III · #3 Longest Substring Without Repeating Characters",
 "recall": "Window Set of the last k values: already inside → true; insert; trim nums[i − k] when it grows past k. O(n), O(k).",
},
# ───────────────────────── Intersection of Two Arrays II
{
 "id": "intersection-ii", "lc": 350, "title": "Intersection of Two Arrays II", "diff": "Easy",
 "tags": ["Counting", "Two pointers"], "tech": "Count the smaller array",
 "problem": ["Return the intersection of two arrays, <b>keeping multiplicity</b>: a value appears as many times as it appears in both. Any order.",
             "Like matching socks from two drawers: you get as many pairs of a colour as the drawer with fewer of that colour allows."],
 "bullets": ["1 ≤ lengths ≤ 1000; 0 ≤ values ≤ 1000.", "Follow-ups: sorted input? one array much smaller? one too big for memory?"],
 "example": "nums1 = [1, 2, 2, 1], nums2 = [2, 2]\n→ [2, 2]\n\nnums1 = [4, 9, 5], nums2 = [9, 4, 9, 8, 4]\n→ [4, 9] (any order)",
 "example_note": "2 appears twice in both, so twice in the answer.",
 "approaches": [
  {"title": "Find and remove in the other array", "time": "O(m · n)", "space": "O(n)",
   "intuition": "for each value of nums1, find a matching value in a copy of nums2 and remove it so it can't be reused.",
   "steps": ["Found in the pool → add to the result, remove from the pool."],
   "note": "Each search and removal is linear.",
   "code": """func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    var pool = nums2
    var result: [Int] = []
    for x in nums1 {
        if let i = pool.firstIndex(of: x) {
            result.append(x)
            pool.remove(at: i)
        }
    }
    return result
}"""},
  {"title": "Sort both, two pointers", "time": "O(m log m + n log n)", "space": "O(m + n)",
   "intuition": "walk two sorted arrays together: advance the smaller side, and take the value when both are equal.",
   "steps": ["Sort both.", "a &lt; b → i += 1; a &gt; b → j += 1; equal → take, advance both."],
   "note": "The answer to \"what if the arrays are already sorted?\": O(m + n), O(1).",
   "code": """func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    let a = nums1.sorted(), b = nums2.sorted()
    var i = 0, j = 0
    var result: [Int] = []
    while i < a.count && j < b.count {
        if a[i] < b[j] { i += 1 }
        else if a[i] > b[j] { j += 1 }
        else { result.append(a[i]); i += 1; j += 1 }
    }
    return result
}"""},
  {"title": "Count the smaller array", "time": "O(m + n)", "space": "O(min(m, n))",
   "intuition": "count the smaller array in a dictionary, then walk the larger one and spend those counts.",
   "steps": ["Count the smaller array.", "For each x of the other: count &gt; 0 → take it, decrement."],
   "note": "Memory depends only on the smaller array.",
   "code": """func intersect(_ nums1: [Int], _ nums2: [Int]) -> [Int] {
    let (small, large) = nums1.count <= nums2.count
        ? (nums1, nums2) : (nums2, nums1)
    var count: [Int: Int] = [:]
    for x in small { count[x, default: 0] += 1 }
    var result: [Int] = []
    for x in large where count[x, default: 0] > 0 {
        result.append(x)
        count[x]! -= 1
    }
    return result
}""",
   "why": "<b>Follow-up, the big array on disk:</b> count the array that fits in memory, then stream the other one in chunks through the same loop. If neither fits, sort both externally and use two pointers."},
 ],
 "dry": {"intro": "nums1 = <code>[1, 2, 2, 1]</code>, nums2 = <code>[2, 2]</code> · approach 3 (count the smaller: {2: 2})",
  "headers": ["x (from nums1)", "count[x] before", "Taken?", "result"],
  "rows": [["1","0","no","[]"],["2","2","yes","[2]"],["2","1","yes","[2, 2]"],["1","0","no","[2, 2] ✓"]],
  "hit": 3, "note": "Each 2 in the smaller array is used once."},
 "side": [["Find and remove", "O(m · n)", "O(n)", "Opening answer"],
          ["Sort + two pointers", "O(m log m + n log n)", "O(m + n)", "Input already sorted"],
          ["Count the smaller", "O(m + n)", "O(min)", "Default answer"]],
 "trigger": "Intersection <b>with counts</b> → count one side, spend on the other. Sorted input → two pointers.",
 "edges": "No common values → [] · one array a subset of the other · many repeats of one value.",
 "related": "#349 Intersection of Two Arrays · #1002 Find Common Characters · #2215 Find the Difference of Two Arrays",
 "recall": "Count the smaller array; for each x in the larger, if count[x] > 0 take it and decrement. O(m + n).",
},
# ───────────────────────── Group Anagrams
{
 "id": "group-anagrams", "lc": 49, "title": "Group Anagrams", "diff": "Medium",
 "tags": ["Group by key", "Canonical form"], "tech": "Group by a canonical key",
 "problem": ["Group the strings that are <b>anagrams</b> of each other. Return the groups in any order.",
             "Like sorting Scrabble racks: two racks with the same tiles belong together, however the tiles are arranged."],
 "bullets": ["1 ≤ n ≤ 10⁴; 0 ≤ |s| ≤ 100; lowercase letters."],
 "example": "Input:  [\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]\nOutput: [[\"bat\"], [\"nat\",\"tan\"],\n         [\"ate\",\"eat\",\"tea\"]]",
 "example_note": "Group order and order inside a group don't matter.",
 "approaches": [
  {"title": "Compare with each existing group", "time": "O(n² · k)", "space": "O(n · k)",
   "intuition": "for each string, find an existing group whose first member is an anagram of it; otherwise start a new group.",
   "steps": ["Compare with each group's first string (count letters).", "Match → append; else new group."],
   "note": "Many groups means many comparisons.",
   "code": """func groupAnagrams(_ strs: [String]) -> [[String]] {
    var groups: [[String]] = []
    for s in strs {
        let sig = counts(s)
        if let g = groups.firstIndex(where: { counts($0[0]) == sig }) {
            groups[g].append(s)
        } else {
            groups.append([s])
        }
    }
    return groups
}

private func counts(_ s: String) -> [Int] {
    var c = [Int](repeating: 0, count: 26)
    for b in s.utf8 { c[Int(b) - 97] += 1 }
    return c
}"""},
  {"title": "Key = sorted letters", "time": "O(n · k log k)", "space": "O(n · k)",
   "intuition": "anagrams have identical sorted letters, so the sorted string is a canonical key.",
   "steps": ["Key = <code>String(s.sorted())</code>.", "<code>Dictionary(grouping:by:)</code>."],
   "note": "Short and very common.",
   "code": """func groupAnagrams(_ strs: [String]) -> [[String]] {
    Array(Dictionary(grouping: strs) { String($0.sorted()) }
        .values)
}"""},
  {"title": "Key = 26 letter counts", "time": "O(n · k)", "space": "O(n · k)",
   "intuition": "use the letter counts themselves as the key. A <code>[Int]</code> is Hashable in Swift, so no sorting is needed.",
   "steps": ["Key = counts of a…z.", "Append to <code>groups[key, default: []]</code>."],
   "note": "Linear in the total length.",
   "code": """func groupAnagrams(_ strs: [String]) -> [[String]] {
    var groups: [[Int]: [String]] = [:]
    for s in strs {
        var key = [Int](repeating: 0, count: 26)
        for b in s.utf8 { key[Int(b) - 97] += 1 }
        groups[key, default: []].append(s)
    }
    return Array(groups.values)
}""",
   "why": "<b>Which key?</b> Sorting costs k log k per string but makes a compact key; counting is O(k) but every key is 26 integers to hash. For short strings they're close; for long strings counting wins."},
 ],
 "dry": {"intro": "the example · approach 2",
  "headers": ["String", "Key (sorted)", "Group"],
  "rows": [["eat","aet","1"],["tea","aet","1"],["tan","ant","2"],["ate","aet","1"],["nat","ant","2"],["bat","abt","3 → 3 groups ✓"]],
  "hit": 5, "note": "Strings with the same key land in the same group."},
 "side": [["Compare with groups", "O(n² · k)", "O(n · k)", "Opening answer"],
          ["Sorted key", "O(n · k log k)", "O(n · k)", "Short and common"],
          ["Count key", "O(n · k)", "O(n · k)", "Default for long strings"]],
 "trigger": "\"Group items that are equivalent\" → compute a <b>canonical key</b> for each and group by it.",
 "edges": "Empty strings group together · one string → one group · keys must capture counts, not just the set of letters (\"aab\" vs \"abb\").",
 "related": "#242 Valid Anagram · #249 Group Shifted Strings · #438 Find All Anagrams in a String",
 "recall": "Key = sorted letters (or 26 counts as [Int]); group with Dictionary(grouping:by:). O(n · k log k) or O(n · k).",
},
# ───────────────────────── Encode and Decode TinyURL
{
 "id": "tinyurl", "lc": 535, "title": "Encode and Decode TinyURL", "diff": "Medium",
 "tags": ["Design", "Two maps"], "tech": "Code ↔ URL maps",
 "problem": ["Design <code>encode(longUrl)</code> returning a short URL, and <code>decode(shortUrl)</code> returning the original. Any scheme works, as long as decode reverses encode.",
             "Like a coat-check ticket: hand in something long, get a short number back, and trade the number for it later."],
 "bullets": ["1 ≤ |url| ≤ 10⁴.", "A design question: discuss trade-offs (predictability, collisions, repeats)."],
 "example": "encode(\"https://leetcode.com/problems/design-tinyurl\")\n→ \"http://tinyurl.com/4e9iAk\"\ndecode(\"http://tinyurl.com/4e9iAk\")\n→ \"https://leetcode.com/problems/design-tinyurl\"",
 "example_note": "The code itself is your choice.",
 "approaches": [
  {"tier": "Simple", "title": "Counter in base 62", "time": "O(1)", "space": "O(n)",
   "intuition": "give each new URL the next integer, written in base 62 (0–9, a–z, A–Z) to keep it short. Store code → URL.",
   "steps": ["<code>next += 1</code>; encode it in base 62.", "Store <code>codeToURL[code] = url</code>."],
   "note": "Short and collision-free, but codes are predictable and easy to enumerate.",
   "code": """class Codec {
    private let alphabet = Array(
        "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    private var codeToURL: [String: String] = [:]
    private var next = 0

    func encode(_ longUrl: String) -> String {
        next += 1
        var n = next, code = ""
        while n > 0 {
            code.append(alphabet[n % 62])
            n /= 62
        }
        codeToURL[code] = longUrl
        return "http://tinyurl.com/" + code
    }

    func decode(_ shortUrl: String) -> String {
        let code = String(shortUrl.split(separator: "/").last!)
        return codeToURL[code] ?? ""
    }
}"""},
  {"tier": "Optimal", "title": "Random code, retry on clash, reuse repeats", "time": "O(1) expected", "space": "O(n)",
   "intuition": "pick 6 random base-62 characters (62⁶ ≈ 5.7 × 10¹⁰ codes), retry in the rare case it's taken, and keep a URL → code map so the same URL always gets the same code.",
   "steps": ["URL seen before → return its code.", "Random 6-character code; retry while taken.", "Store both directions."],
   "note": "Unpredictable, fixed length, no duplicates for repeated URLs.",
   "code": """class Codec {
    private let alphabet = Array(
        "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    private var codeToURL: [String: String] = [:]
    private var urlToCode: [String: String] = [:]
    private let base = "http://tinyurl.com/"

    func encode(_ longUrl: String) -> String {
        if let code = urlToCode[longUrl] { return base + code }
        var code: String
        repeat {
            code = String((0..<6).map { _ in alphabet.randomElement()! })
        } while codeToURL[code] != nil  // retry on a clash
        codeToURL[code] = longUrl
        urlToCode[longUrl] = code
        return base + code
    }

    func decode(_ shortUrl: String) -> String {
        codeToURL[String(shortUrl.dropFirst(base.count))] ?? ""
    }
}""",
   "why": "<b>Don't use <code>hashValue</code> as the code:</b> Swift seeds hashing randomly per launch, so the same URL would get a different code after a restart. For a real service, store the maps in a database and use a stable hash or a distributed ID generator."},
 ],
 "dry": {"intro": "approach 1 (counter)",
  "headers": ["Call", "Counter", "Code", "Stored"],
  "rows": [["encode(A)","1","\"1\"","1 → A"],["encode(B)","2","\"2\"","2 → B"],["encode(A) again","3","\"3\"","3 → A (a second code)"],["decode(\".../2\")","—","\"2\"","→ B ✓"]],
  "hit": 3, "mono": [2, 3], "note": "Approach 2's URL → code map would return \"1\" again for the repeated A."},
 "side": [["Counter, base 62", "O(1)", "O(n)", "Simplest; predictable codes"],
          ["Random + dedupe", "O(1) expected", "O(n)", "Default design answer"]],
 "trigger": "\"Map long keys to short IDs and back\" → <b>two maps</b> (ID → value, value → ID) plus an ID scheme: counter, random or stable hash.",
 "edges": "The same URL encoded twice · code collisions (retry) · persistence across restarts (don't rely on hashValue) · decode of an unknown code.",
 "related": "#271 Encode and Decode Strings · #706 Design HashMap · #1166 Design File System",
 "recall": "codeToURL for decode, urlToCode for repeats. Codes: base-62 counter (predictable) or 6 random chars with retry (default).",
},
# ───────────────────────── Reorganize String
{
 "id": "reorganize-string", "lc": 767, "title": "Reorganize String", "diff": "Medium",
 "tags": ["Counting", "Greedy"], "tech": "Fill even slots first",
 "problem": ["Rearrange <code>s</code> so that <b>no two adjacent characters are equal</b>. Return any valid result, or <code>\"\"</code> if it's impossible.",
             "Like seating guests so nobody sits next to someone wearing the same colour: seat the biggest group first, in every other chair."],
 "bullets": ["1 ≤ n ≤ 500; lowercase letters.", "Possible exactly when the most frequent letter appears at most ⌈n / 2⌉ times."],
 "example": "Input:  \"aab\"  → \"aba\"\nInput:  \"aaab\" → \"\"",
 "example_note": "Three a's can't be separated by one b.",
 "approaches": [
  {"tier": "Greedy", "title": "Most frequent letter that isn't the last one", "time": "O(26 · n)", "space": "O(1)",
   "intuition": "at each step, place the letter with the highest remaining count that differs from the previous letter. Using up the biggest group early is what keeps the rest placeable.",
   "steps": ["Scan 26 counts for the largest, skipping the last letter.", "None available → \"\".", "Place it, decrement."],
   "note": "The same choice a max-heap makes, with a 26-slot scan instead.",
   "code": """func reorganizeString(_ s: String) -> String {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var out: [UInt8] = []
    var last = -1
    for _ in 0..<s.utf8.count {
        var best = -1
        for c in 0..<26 where c != last && count[c] > 0 {
            if best == -1 || count[c] > count[best] { best = c }
        }
        if best == -1 { return "" }  // only the last letter left
        out.append(UInt8(97 + best))
        count[best] -= 1
        last = best
    }
    return String(decoding: out, as: UTF8.self)
}"""},
  {"tier": "Optimal", "title": "Fill even indices first", "time": "O(n)", "space": "O(n)",
   "intuition": "if the most frequent letter fits in the even slots (0, 2, 4, …), place it there first. Then pour every other letter into the remaining even slots and then the odd ones. Equal letters always land two apart.",
   "steps": ["Most frequent count &gt; (n + 1) / 2 → \"\".", "Place it at 0, 2, 4, ….", "Continue with the others; past the end, wrap to index 1."],
   "note": "Linear and easy to prove.",
   "code": """func reorganizeString(_ s: String) -> String {
    let n = s.utf8.count
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    let top = count.indices.max { count[$0] < count[$1] }!
    guard count[top] <= (n + 1) / 2 else { return "" }
    var out = [UInt8](repeating: 0, count: n)
    var i = 0
    func place(_ c: Int) {
        while count[c] > 0 {
            if i >= n { i = 1 }  // evens full → odd slots
            out[i] = UInt8(97 + c)
            count[c] -= 1
            i += 2
        }
    }
    place(top)  // the biggest group goes first
    for c in 0..<26 { place(c) }
    return String(decoding: out, as: UTF8.self)
}""",
   "why": "<b>Why the top letter must go first:</b> it needs every other slot. Placing it first in the evens guarantees its copies are never adjacent; every later letter fills a run of slots two apart, and it can only wrap from evens to odds once."},
 ],
 "dry": {"intro": "s = <code>\"aab\"</code>, n = 3 · approach 2",
  "headers": ["Step", "Letter", "Slots filled", "out"],
  "rows": [["check","a × 2 ≤ (3 + 1) / 2 = 2","—","—"],["place top","a","0, 2","a _ a"],["place others","b","i = 4 ≥ 3 → wrap to 1","a b a ✓"]],
  "hit": 2, "mono": [3], "note": "With \"aaab\", the check fails: 3 > 2."},
 "side": [["Greedy, 26-slot scan", "O(26 · n)", "O(1)", "Same as the heap answer"],
          ["Even indices first", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"No two equal neighbours\" → feasible iff max count ≤ ⌈n / 2⌉; place the <b>most frequent first</b>, every other slot.",
 "edges": "Impossible input → \"\" · a single letter → itself · all letters different · ties for the most frequent letter.",
 "related": "#621 Task Scheduler · #358 Rearrange String k Distance Apart · #1054 Distant Barcodes",
 "recall": "If max count > (n + 1) / 2 → \"\". Put the top letter at 0, 2, 4…, then the rest, wrapping to 1. O(n).",
},
# ───────────────────────── Longest Consecutive Sequence
{
 "id": "longest-consecutive", "lc": 128, "title": "Longest Consecutive Sequence", "diff": "Medium",
 "tags": ["Set", "Sequence starts"], "tech": "Start only at sequence starts",
 "problem": ["Return the length of the longest run of <b>consecutive integers</b> (x, x + 1, x + 2, …) found anywhere in the unsorted array, in <b>O(n)</b> time.",
             "Like a jumbled pile of numbered tiles: count each run only from its first tile, the one with no tile just below it."],
 "bullets": ["0 ≤ n ≤ 10⁵; −10⁹ ≤ nums[i] ≤ 10⁹.", "Must run in O(n)."],
 "example": "Input:  [100, 4, 200, 1, 3, 2]\nOutput: 4\n\nInput:  [0,3,7,2,5,8,4,6,0,1]\nOutput: 9",
 "example_note": "1, 2, 3, 4 is the longest run in the first case.",
 "approaches": [
  {"title": "Count up from every value", "time": "O(n²)", "space": "O(n)",
   "intuition": "from each value, walk x + 1, x + 2, … while they're in a Set.",
   "steps": ["Put values in a Set.", "From each x, extend upward and record the length."],
   "note": "A long run is re-walked from every one of its members.",
   "code": """func longestConsecutive(_ nums: [Int]) -> Int {
    let set = Set(nums)
    var best = 0
    for x in nums {
        var y = x
        while set.contains(y + 1) { y += 1 }
        best = max(best, y - x + 1)
    }
    return best
}"""},
  {"title": "Sort, then count runs", "time": "O(n log n)", "space": "O(n)",
   "intuition": "after sorting (and skipping duplicates), consecutive values sit next to each other.",
   "steps": ["Sort the distinct values.", "<code>a[i] == a[i - 1] + 1</code> → run += 1; else run = 1."],
   "note": "Simple, but breaks the O(n) requirement.",
   "code": """func longestConsecutive(_ nums: [Int]) -> Int {
    let a = Set(nums).sorted()
    guard !a.isEmpty else { return 0 }
    var best = 1, run = 1
    for i in a.indices.dropFirst() {
        run = a[i] == a[i - 1] + 1 ? run + 1 : 1
        best = max(best, run)
    }
    return best
}"""},
  {"title": "Walk only from sequence starts", "time": "O(n)", "space": "O(n)",
   "intuition": "x starts a run only if x − 1 is absent. Walking up only from starts means every value is visited at most twice in total.",
   "steps": ["Set of values.", "Skip x when <code>x - 1</code> is in the set.", "From each start, walk up and record the length."],
   "note": "Iterate the Set, not the array, so duplicate starts aren't walked twice.",
   "code": """func longestConsecutive(_ nums: [Int]) -> Int {
    let set = Set(nums)
    var best = 0
    for x in set where !set.contains(x - 1) {  // a run starts
        var y = x
        while set.contains(y + 1) { y += 1 }
        best = max(best, y - x + 1)
    }
    return best
}""",
   "why": "<b>Why O(n)?</b> The inner while loop only runs from starts, and each run is walked once from its start. Across all starts, the walks cover each value once: n steps in total, plus n Set checks."},
 ],
 "dry": {"intro": "nums = <code>[100, 4, 200, 1, 3, 2]</code> · approach 3",
  "headers": ["x", "x − 1 in set?", "Action", "Run length"],
  "rows": [["100","no","start: 100","1"],["4","yes (3)","skip","—"],["200","no","start: 200","1"],["1","no","start: 1 → 2 → 3 → 4","4"],["3, 2","yes","skip","best = 4 ✓"]],
  "hit": 4, "note": "Only 1, 100 and 200 start a walk; 2, 3, 4 are visited once, inside 1's walk."},
 "side": [["Count up from every value", "O(n²)", "O(n)", "Opening answer"],
          ["Sort", "O(n log n)", "O(n)", "If O(n) isn't required"],
          ["Starts only", "O(n)", "O(n)", "Default answer"]],
 "trigger": "\"Longest run of consecutive values, unsorted, O(n)\" → a <b>Set</b>, and walk only from values whose predecessor is missing.",
 "edges": "Empty array → 0 · duplicates · negative values · all values equal → 1.",
 "related": "#298 Binary Tree Longest Consecutive Sequence · #674 Longest Continuous Increasing Subsequence · #2501 Longest Square Streak",
 "recall": "Set of values; for x with x − 1 absent, walk x + 1, x + 2… and take the longest. O(n).",
},
# ───────────────────────── Split Array into Consecutive Subsequences
{
 "id": "split-consecutive", "lc": 659, "title": "Split Array into Consecutive Subsequences", "diff": "Medium",
 "tags": ["Greedy", "Counts + tails"], "tech": "Extend a tail, else start a triple",
 "problem": ["<code>nums</code> is sorted. Can you split it into subsequences where each one is <b>consecutive</b> (x, x + 1, …) and has <b>length ≥ 3</b>?",
             "Like laying dominoes into chains: each new tile should extend a chain that's waiting for it before you start a new chain."],
 "bullets": ["1 ≤ n ≤ 10⁴; sorted non-decreasing.", "−1000 ≤ nums[i] ≤ 1000."],
 "example": "[1, 2, 3, 3, 4, 5]       → true\n  (1,2,3) (3,4,5)\n[1, 2, 3, 3, 4, 4, 5, 5] → true\n[1, 2, 3, 4, 4, 5]       → false",
 "example_note": "In the last case, the second 4 starts a run 4, 5 that can't reach length 3.",
 "approaches": [
  {"tier": "Greedy", "title": "Extend the shortest run ending at x − 1", "time": "O(n · k)", "space": "O(n)",
   "intuition": "keep a list of open runs (end value, length). Each x extends the <b>shortest</b> run ending at x − 1, because short runs are the ones in danger. Otherwise x starts a new run.",
   "steps": ["Find the shortest run ending at x − 1.", "Found → extend it; else start (x, 1).", "At the end, every run must have length ≥ 3."],
   "note": "k = number of open runs; a heap per end value makes this O(n log n).",
   "code": """func isPossible(_ nums: [Int]) -> Bool {
    var runs: [(end: Int, length: Int)] = []
    for x in nums {
        var best = -1
        for (i, r) in runs.enumerated() where r.end == x - 1 {
            if best == -1 || r.length < runs[best].length {
                best = i
            }
        }
        if best == -1 {
            runs.append((x, 1))
        } else {
            runs[best] = (x, runs[best].length + 1)
        }
    }
    return runs.allSatisfy { $0.length >= 3 }
}"""},
  {"tier": "Optimal", "title": "Counts + tails", "time": "O(n)", "space": "O(n)",
   "intuition": "<code>count</code> = values not yet used; <code>tails[v]</code> = runs (already length ≥ 3) ending at v. For each unused x: extend a run ending at x − 1 if one exists; otherwise start x, x + 1, x + 2 right away; if neither works, fail.",
   "steps": ["Skip x if already used.", "<code>tails[x - 1] &gt; 0</code> → move that tail to x.", "Else take x + 1 and x + 2 now → tail at x + 2; else false."],
   "note": "Starting a run grabs three values at once, so no run is ever left short.",
   "code": """func isPossible(_ nums: [Int]) -> Bool {
    var count: [Int: Int] = [:], tails: [Int: Int] = [:]
    for x in nums { count[x, default: 0] += 1 }
    for x in nums where count[x, default: 0] > 0 {
        count[x]! -= 1
        if tails[x - 1, default: 0] > 0 {  // extend a run
            tails[x - 1]! -= 1
            tails[x, default: 0] += 1
        } else if count[x + 1, default: 0] > 0,
                  count[x + 2, default: 0] > 0 {  // new triple
            count[x + 1]! -= 1
            count[x + 2]! -= 1
            tails[x + 2, default: 0] += 1
        } else {
            return false
        }
    }
    return true
}""",
   "why": "<b>Why extend before starting?</b> Extending never hurts: x was going to be needed by some run, and a run that already has length ≥ 3 stays valid. Starting a new run when an extension was possible can strand values later, as in [1, 2, 3, 4, 4, 5]."},
 ],
 "dry": {"intro": "nums = <code>[1, 2, 3, 3, 4, 5]</code> · approach 2",
  "headers": ["x", "Action", "tails after"],
  "rows": [["1","no tail at 0 → take 2, 3 now: run 1-2-3","{3: 1}"],["2","already used → skip","{3: 1}"],["3","no tail at 2 → take 4, 5: run 3-4-5","{3: 1, 5: 1}"],["3, 4, 5","already used → skip","→ true ✓"]],
  "hit": 3, "mono": [2], "note": "The first 3 and the second 3 end up in different runs."},
 "side": [["Shortest run greedy", "O(n · k)", "O(n)", "Explains the greedy"],
          ["Counts + tails", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Split into runs of length ≥ k → greedily <b>extend an existing run</b> first; otherwise <b>start a full-length run</b> immediately.",
 "edges": "A run that would end at length 2 → false · duplicates needing parallel runs · negative values · a single long run.",
 "related": "#846 Hand of Straights · #1296 Divide Array in Sets of K Consecutive Numbers · #128 Longest Consecutive Sequence",
 "recall": "count = unused, tails = runs ending at v. For unused x: extend tails[x − 1]; else take x + 1, x + 2 as a new triple; else false. O(n).",
},
# ───────────────────────── Number of Matching Subsequences
{
 "id": "matching-subsequences", "lc": 792, "title": "Number of Matching Subsequences", "diff": "Medium",
 "tags": ["Buckets", "Next needed letter"], "tech": "Words wait for their next letter",
 "problem": ["How many words in <code>words</code> are <b>subsequences</b> of <code>s</code>?",
             "Like passengers waiting at bus stops named after letters: as the bus (s) passes each stop, the passengers waiting there move on to their next stop."],
 "bullets": ["1 ≤ |s| ≤ 5 × 10⁴; 1 ≤ words.count ≤ 5000; 1 ≤ |word| ≤ 50.", "Lowercase letters."],
 "example": "s = \"abcde\"\nwords = [\"a\", \"bb\", \"acd\", \"ace\"]\nOutput: 3",
 "example_note": "\"bb\" needs two b's; s has one.",
 "approaches": [
  {"title": "Check each word with two pointers", "time": "O(W · |s|)", "space": "O(1)",
   "intuition": "run Is Subsequence for every word.",
   "steps": ["For each word: scan s, advancing on matches.", "Matched the whole word → count."],
   "note": "Up to 5000 × 50,000 = 2.5 × 10⁸ steps.",
   "code": """func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    let t = Array(s.utf8)
    var total = 0
    for w in words {
        let a = Array(w.utf8)
        var i = 0
        for c in t where i < a.count && c == a[i] { i += 1 }
        if i == a.count { total += 1 }
    }
    return total
}"""},
  {"title": "Position lists + binary search", "time": "O(|s| + Σ|w| log |s|)", "space": "O(|s|)",
   "intuition": "store where each letter appears in s. For each word, jump to the next position after the previous match with a binary search.",
   "steps": ["<code>pos[c]</code> = sorted positions of c.", "For each letter: first position &gt; prev.", "None → not a subsequence."],
   "note": "Cost depends on the words' lengths, not |s|.",
   "code": """func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    var pos = [[Int]](repeating: [], count: 26)
    for (j, c) in s.utf8.enumerated() { pos[Int(c) - 97].append(j) }
    var total = 0
    outer: for w in words {
        var prev = -1
        for c in w.utf8 {
            let list = pos[Int(c) - 97]
            var lo = 0, hi = list.count  // first > prev
            while lo < hi {
                let mid = (lo + hi) / 2
                if list[mid] <= prev { lo = mid + 1 } else { hi = mid }
            }
            if lo == list.count { continue outer }
            prev = list[lo]
        }
        total += 1
    }
    return total
}"""},
  {"title": "Buckets by next needed letter", "time": "O(|s| + Σ|w|)", "space": "O(W)",
   "intuition": "put each word in the bucket of the letter it needs next. Scan s once: for each letter, every word waiting in that bucket advances and moves to its next bucket, or finishes.",
   "steps": ["Bucket each word by its first letter.", "For each c in s: take that bucket, advance each word.", "Finished → count; else re-bucket."],
   "note": "Each word letter is handled exactly once.",
   "code": """func numMatchingSubseq(_ s: String, _ words: [String]) -> Int {
    let ws = words.map { Array($0.utf8) }
    // waiting[c] = (word index, next position needed)
    var waiting = [[(w: Int, i: Int)]](repeating: [], count: 26)
    for (k, w) in ws.enumerated() { waiting[Int(w[0]) - 97].append((k, 0)) }
    var total = 0
    for c in s.utf8 {
        let ready = waiting[Int(c) - 97]
        waiting[Int(c) - 97] = []
        for (k, i) in ready {
            let next = i + 1
            if next == ws[k].count {
                total += 1
            } else {
                waiting[Int(ws[k][next]) - 97].append((k, next))
            }
        }
    }
    return total
}""",
   "why": "<b>Staff-level extra:</b> duplicate words are common in the tests. Count each distinct word once with a dictionary and add its multiplicity, which can cut the work dramatically."},
 ],
 "dry": {"intro": "s = <code>\"abcde\"</code>, words = [a, bb, acd, ace] · approach 3",
  "headers": ["c", "Words in bucket c", "Result", "Done"],
  "rows": [["start","a: a, acd, ace · b: bb","—","0"],["a","a, acd, ace","a done; acd, ace → wait c","1"],["b","bb","bb → wait b again","1"],["c","acd, ace","acd → wait d; ace → wait e","1"],["d","acd","done","2"],["e","ace","done","3 ✓"]],
  "hit": 5, "mono": [9], "note": "bb is still waiting for a second b when s ends."},
 "side": [["Each word separately", "O(W · |s|)", "O(1)", "Few words"],
          ["Positions + binary search", "O(|s| + Σ|w| log |s|)", "O(|s|)", "Long s, short words"],
          ["Waiting buckets", "O(|s| + Σ|w|)", "O(W)", "Default answer"]],
 "trigger": "Many patterns against one text → process the text <b>once</b>, moving each pattern along as its next letter appears (buckets).",
 "edges": "Duplicate words · words longer than s · letters absent from s · a word equal to s.",
 "related": "#392 Is Subsequence · #524 Longest Word in Dictionary through Deleting · #1055 Shortest Way to Form String",
 "recall": "Bucket words by the next letter they need; scan s once, advancing everything in that letter's bucket. O(|s| + total word length).",
},
# ───────────────────────── Number of Good Ways to Split a String
{
 "id": "good-splits", "lc": 1525, "title": "Number of Good Ways to Split a String", "diff": "Medium",
 "tags": ["Prefix / suffix", "Distinct counts"], "tech": "Distinct counts left vs right",
 "problem": ["Split <code>s</code> into a non-empty left and right part. The split is <b>good</b> if both parts have the same number of <b>distinct</b> letters. How many good splits are there?",
             "Like dividing a bag of sweets into two piles so that both piles have the same number of flavours."],
 "bullets": ["1 ≤ n ≤ 10⁵; lowercase letters."],
 "example": "Input:  \"aacaba\" → 2\nInput:  \"abcd\"   → 1",
 "example_note": "\"aac | aba\" and \"aaca | ba\" both have 2 distinct letters on each side.",
 "approaches": [
  {"title": "Count distinct letters for every split", "time": "O(n²)", "space": "O(n)",
   "intuition": "for each split point, build Sets of both sides and compare their sizes.",
   "steps": ["For each i: <code>Set(left).count == Set(right).count</code>."],
   "note": "Rebuilds both Sets every time.",
   "code": """func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8)
    var good = 0
    for i in 1..<max(a.count, 1) {
        if Set(a[..<i]).count == Set(a[i...]).count { good += 1 }
    }
    return good
}"""},
  {"title": "Prefix and suffix distinct arrays", "time": "O(n)", "space": "O(n)",
   "intuition": "precompute distinct counts for every prefix (left to right) and every suffix (right to left); compare at each split.",
   "steps": ["<code>left[i]</code> = distinct in a[0…i].", "<code>right[i]</code> = distinct in a[i…].", "Count <code>left[i - 1] == right[i]</code>."],
   "note": "Two extra arrays of size n.",
   "code": """func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8), n = a.count
    var left = [Int](repeating: 0, count: n)
    var right = [Int](repeating: 0, count: n)
    var seen = Set<UInt8>()
    for i in 0..<n { seen.insert(a[i]); left[i] = seen.count }
    seen.removeAll()
    for i in stride(from: n - 1, through: 0, by: -1) {
        seen.insert(a[i]); right[i] = seen.count
    }
    var good = 0
    for i in 1..<max(n, 1) where left[i - 1] == right[i] { good += 1 }
    return good
}"""},
  {"title": "Move letters from right to left", "time": "O(n)", "space": "O(1)",
   "intuition": "start with every letter counted on the right. Move letters one at a time to the left, updating both distinct counts as you go.",
   "steps": ["Count all letters on the right; <code>distinctRight</code>.", "Move a letter: new on the left → distinctLeft += 1.", "Its right count hits 0 → distinctRight −= 1; compare."],
   "note": "Two 26-slot arrays, one pass.",
   "code": """func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8)
    var right = [Int](repeating: 0, count: 26)
    var left = [Bool](repeating: false, count: 26)
    for c in a { right[Int(c) - 97] += 1 }
    var dRight = right.filter { $0 > 0 }.count, dLeft = 0
    var good = 0
    for c in a.dropLast() {
        let k = Int(c) - 97
        if !left[k] { left[k] = true; dLeft += 1 }
        right[k] -= 1
        if right[k] == 0 { dRight -= 1 }
        if dLeft == dRight { good += 1 }
    }
    return good
}""",
   "why": "<b>Swift trap:</b> <code>1..&lt;a.count</code> crashes when a.count is 0 (an invalid range); versions 1 and 2 guard with <code>max(n, 1)</code>. Version 3 sidesteps it with <code>dropLast()</code>."},
 ],
 "dry": {"intro": "s = <code>\"aacaba\"</code>",
  "headers": ["Split", "Left", "Right", "Distinct left", "Distinct right", "Good?"],
  "rows": [["1","a","acaba","1","3","no"],["2","aa","caba","1","3","no"],["3","aac","aba","2","2","yes"],["4","aaca","ba","2","2","yes"],["5","aacab","a","3","1","no → 2 ✓"]],
  "hit": 4, "note": "Distinct left only grows and distinct right only shrinks."},
 "side": [["Rebuild Sets", "O(n²)", "O(n)", "Opening answer"],
          ["Prefix + suffix arrays", "O(n)", "O(n)", "Clear"],
          ["Move right → left", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Compare a property of <b>prefix vs suffix</b> at every split → precompute both, or keep running counts while moving items from one side to the other.",
 "edges": "n = 1 → 0 splits · all letters equal → every split is good · all distinct → only the middle split can be good.",
 "related": "#2559 Count Vowel Strings in Ranges · #1422 Maximum Score After Splitting a String · #2270 Number of Ways to Split Array",
 "recall": "Count everything on the right; move letters left one by one, updating distinct counts on both sides; count equal splits. O(n).",
},
# ───────────────────────── Group Shifted Strings
{
 "id": "group-shifted", "lc": 249, "title": "Group Shifted Strings", "diff": "Medium",
 "tags": ["Group by key", "Normalise"], "tech": "Shift so it starts with 'a'",
 "problem": ["Shifting a string moves every letter forward by the same amount (z wraps to a). Group the strings that can be shifted into each other.",
             "Like a melody played in different keys: the notes change, but the gaps between them stay the same."],
 "bullets": ["1 ≤ n ≤ 200; 1 ≤ |s| ≤ 50; lowercase.", "LeetCode Premium."],
 "example": "Input:  [\"abc\",\"bcd\",\"acef\",\"xyz\",\n         \"az\",\"ba\",\"a\",\"z\"]\nOutput: [[\"acef\"], [\"a\",\"z\"],\n         [\"abc\",\"bcd\",\"xyz\"], [\"az\",\"ba\"]]",
 "example_note": "\"az\" and \"ba\" both have a gap of 25 (mod 26).",
 "approaches": [
  {"title": "Compare with each existing group", "time": "O(n² · k)", "space": "O(n · k)",
   "intuition": "two strings are shifts of each other if they have the same length and every letter differs by the same amount mod 26.",
   "steps": ["For each string, test against each group's first member.", "Match → append; else start a group."],
   "note": "Quadratic in the number of strings.",
   "code": """func groupStrings(_ strings: [String]) -> [[String]] {
    var groups: [[String]] = []
    for s in strings {
        if let g = groups.firstIndex(where: { isShift($0[0], s) }) {
            groups[g].append(s)
        } else {
            groups.append([s])
        }
    }
    return groups
}

private func isShift(_ a: String, _ b: String) -> Bool {
    let x = Array(a.utf8), y = Array(b.utf8)
    guard x.count == y.count else { return false }
    let d = (Int(y[0]) - Int(x[0]) + 26) % 26
    return zip(x, y).allSatisfy {
        (Int($1) - Int($0) + 26) % 26 == d
    }
}"""},
  {"title": "Key = string shifted to start at 'a'", "time": "O(n · k)", "space": "O(n · k)",
   "intuition": "shift every string so its first letter becomes 'a'. All strings in one group produce the same normalised string.",
   "steps": ["Offset = first letter − 'a'.", "Shift every letter back by the offset (mod 26).", "Group by the result."],
   "note": "Readable keys: \"bcd\" → \"abc\".",
   "code": """func groupStrings(_ strings: [String]) -> [[String]] {
    Array(Dictionary(grouping: strings) { s -> String in
        let a = Array(s.utf8), shift = Int(a[0]) - 97
        let key = a.map { UInt8((Int($0) - 97 - shift + 26) % 26 + 97) }
        return String(decoding: key, as: UTF8.self)
    }.values)
}"""},
  {"title": "Key = gaps between neighbours", "time": "O(n · k)", "space": "O(n · k)",
   "intuition": "use the list of gaps between consecutive letters (mod 26) as the key; shifting doesn't change gaps. A <code>[Int]</code> is Hashable.",
   "steps": ["Key = <code>(a[i] - a[i - 1] + 26) % 26</code> for each i.", "Group by the key."],
   "note": "No string building; length is implied by the gap count.",
   "code": """func groupStrings(_ strings: [String]) -> [[String]] {
    var groups: [[Int]: [String]] = [:]
    for s in strings {
        let a = Array(s.utf8)
        let key = a.indices.dropFirst().map {
            (Int(a[$0]) - Int(a[$0 - 1]) + 26) % 26
        }
        groups[key, default: []].append(s)
    }
    return Array(groups.values)
}""",
   "why": "<b>Why + 26 before % 26?</b> In Swift, <code>%</code> keeps the sign of the left side: (−1) % 26 is −1, not 25. Adding 26 first keeps the result in 0…25."},
 ],
 "dry": {"intro": "approach 2 keys for the example",
  "headers": ["String", "Shift", "Normalised key"],
  "rows": [["abc","0","abc"],["bcd","1","abc"],["xyz","23","abc"],["az","0","az"],["ba","1","az"],["a, z","0, 25","a"],["acef","0","acef → 4 groups ✓"]],
  "hit": 6, "mono": [2], "note": "Single letters always group together."},
 "side": [["Compare with groups", "O(n² · k)", "O(n · k)", "Opening answer"],
          ["Normalised string key", "O(n · k)", "O(n · k)", "Readable keys"],
          ["Gap list key", "O(n · k)", "O(n · k)", "Default answer"]],
 "trigger": "\"Same up to a shift / transformation\" → map each item to a <b>canonical form</b> the transformation doesn't change.",
 "edges": "Wrap-around (\"az\" and \"ba\") · single-letter strings · different lengths never match · Swift's negative <code>%</code>.",
 "related": "#49 Group Anagrams · #205 Isomorphic Strings · #1153 String Transforms Into Another String",
 "recall": "Key = gaps between neighbours mod 26 (or shift to start at 'a'); group by key. O(n · k).",
},
# ───────────────────────── Minimum Deletions to Make Character Frequencies Unique
{
 "id": "unique-frequencies", "lc": 1647, "title": "Minimum Deletions to Make Character Frequencies Unique", "diff": "Medium",
 "tags": ["Counting", "Greedy"], "tech": "Lower clashing counts",
 "problem": ["Delete characters so that no two <b>different letters</b> have the same frequency. Return the <b>minimum</b> number of deletions. (A letter with frequency 0 doesn't count.)",
             "Like a race where nobody may finish tied: anyone tied must drop to the next free place below, and dropping to zero means leaving the race."],
 "bullets": ["1 ≤ n ≤ 10⁵; lowercase letters."],
 "example": "Input:  \"aab\"      → 0\nInput:  \"aaabbbcc\" → 2\nInput:  \"ceabaacb\" → 2",
 "example_note": "\"aaabbbcc\": a = 3, b = 3, c = 2 → lower b to 2 and c to 1 (2 deletions).",
 "approaches": [
  {"tier": "Greedy", "title": "Lower each count until it's unused", "time": "O(n + 26²)", "space": "O(1)",
   "intuition": "go through the letter counts; while a count is already taken, delete one more (lower it). Record the final count as taken.",
   "steps": ["Count letters.", "While <code>f &gt; 0</code> and f is taken: f −= 1, deletions += 1.", "Mark f as taken."],
   "note": "At most 26 counts, each lowered at most n times in total.",
   "code": """func minDeletions(_ s: String) -> Int {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var used = Set<Int>(), deletions = 0
    for var f in count where f > 0 {
        while f > 0 && used.contains(f) {
            f -= 1
            deletions += 1
        }
        used.insert(f)
    }
    return deletions
}"""},
  {"tier": "Optimal", "title": "Sort counts, cap at previous − 1", "time": "O(n + 26 log 26)", "space": "O(1)",
   "intuition": "sort the counts from high to low. Each count may be at most one less than the previous kept count (and not below 0). The difference is what you delete.",
   "steps": ["Sort counts descending.", "<code>allowed = max(0, min(f, cap))</code>.", "deletions += f − allowed; <code>cap = allowed - 1</code>."],
   "note": "No Set; each count is handled once.",
   "code": """func minDeletions(_ s: String) -> Int {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var cap = Int.max, deletions = 0
    for f in count.sorted(by: >) where f > 0 {
        let allowed = max(0, min(f, cap))
        deletions += f - allowed
        cap = allowed - 1  // next letter must be lower
    }
    return deletions
}""",
   "why": "<b>Why is greedy optimal?</b> Lowering a count to the highest free value deletes as little as possible for that letter, and leaves every lower value available for the letters after it. Processing big counts first means you never lower a big count when a small one could have moved instead."},
 ],
 "dry": {"intro": "s = <code>\"aaabbbcc\"</code> · approach 2 (sorted counts: 3, 3, 2)",
  "headers": ["f", "cap", "allowed", "Deleted", "Total"],
  "rows": [["3","∞","3","0","0"],["3","2","2","1","1"],["2","1","1","1","2 ✓"]],
  "hit": 2, "note": "Final frequencies 3, 2, 1 are all different."},
 "side": [["Lower until unused", "O(n + 26²)", "O(1)", "Easy to reason about"],
          ["Sort + cap", "O(n)", "O(1)", "Default answer"]],
 "trigger": "\"Make all counts distinct with minimum removals\" → sort counts high to low and <b>cap each at the previous − 1</b>.",
 "edges": "Counts already unique → 0 · many letters with count 1 → all but one go to 0 · a letter lowered to 0 disappears and doesn't clash.",
 "related": "#1846 Maximum Element After Decreasing and Rearranging · #945 Minimum Increment to Make Array Unique · #451 Sort Characters by Frequency",
 "recall": "Sort counts descending; allowed = max(0, min(f, cap)); delete f − allowed; cap = allowed − 1. O(n).",
},
]
