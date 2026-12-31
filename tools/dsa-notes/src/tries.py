# Topic 18 · Tries (AlgoMaster AM-600, sub-topic layout). 14 problems.
# Logic tested in /home/claude/tests/trie_ports.py (Python ports vs brute force).

IMPLEMENT_TRIE = {
 "id": "implement-trie", "lc": 208, "title": "Implement Trie (Prefix Tree)", "diff": "Medium",
 "tags": ["Trie", "Design"], "tech": "One node per prefix, an end flag per word",
 "problem": ["Build a <code>Trie</code> with <code>insert(word)</code>, <code>search(word)</code> (was this exact word inserted?) and <code>startsWith(prefix)</code> (was any word with this prefix inserted?).",
             "A trie stores words letter by letter down a tree, so words that share a prefix share the path. Every node is one prefix. A flag on the node says whether a whole word ends there. Both queries walk at most L nodes, however many words are stored."],
 "bullets": ["1 ≤ word.length, prefix.length ≤ 2000; lowercase letters.", "At most 3 · 10⁴ calls in total."],
 "example": "insert(\"apple\")\nsearch(\"apple\") → true\nsearch(\"app\") → false\nstartsWith(\"app\") → true\ninsert(\"app\")\nsearch(\"app\") → true",
 "example_note": "\"app\" is a prefix of \"apple\" but only counts as a word once it is inserted.",
 "approaches": [
  {"title": "A set of words", "time": "insert / search O(L), startsWith O(n · L)", "space": "O(total chars)",
   "intuition": "a <code>Set</code> answers exact search directly. For a prefix there is no shortcut: check every stored word.",
   "steps": ["insert: add to the set.", "search: <code>contains</code>.", "startsWith: any stored word that <code>hasPrefix</code>."],
   "note": "Fine for exact lookups; the prefix query is what a trie fixes.",
   "code": """class Trie {
    private var words = Set<String>()

    func insert(_ word: String) { words.insert(word) }

    func search(_ word: String) -> Bool { words.contains(word) }

    func startsWith(_ prefix: String) -> Bool {
        words.contains { $0.hasPrefix(prefix) }
    }
}"""},
  {"title": "Trie with dictionary children", "time": "O(L) per call", "space": "O(total chars)",
   "intuition": "each node maps a character to the next node. Walking a word either finds every letter or stops at the first missing one.",
   "steps": ["insert: walk, creating missing nodes; mark the last node <code>isEnd</code>.",
             "<code>find(s)</code>: walk; return nil at the first missing letter.",
             "search: the node exists <b>and</b> isEnd. startsWith: the node exists."],
   "note": "Works for any alphabet. Dictionary lookups cost more than array indexing.",
   "code": """class Trie {
    private final class Node {
        var next: [Character: Node] = [:]
        var isEnd = false
    }
    private let root = Node()

    func insert(_ word: String) {
        var node = root
        for c in word {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
        }
        node.isEnd = true
    }

    private func find(_ s: String) -> Node? {
        var node = root
        for c in s {
            guard let nxt = node.next[c] else { return nil }
            node = nxt
        }
        return node
    }

    func search(_ word: String) -> Bool {
        find(word)?.isEnd == true
    }

    func startsWith(_ prefix: String) -> Bool {
        find(prefix) != nil
    }
}"""},
  {"title": "Trie with 26-slot arrays", "time": "O(L) per call", "space": "O(26 · nodes)",
   "intuition": "the same tree, but children live in a fixed array indexed by <code>letter − 'a'</code>. Reading UTF-8 bytes avoids Character work.",
   "steps": ["Index = byte − 97.", "insert, find, search and startsWith exactly as before."],
   "note": "The usual choice for lowercase-only input: no hashing per step.",
   "why": "<b>Why a class, not a struct?</b> Nodes are shared and mutated through references while walking. With a struct, <code>node = node.next[i]!</code> would copy the subtree.",
   "code": """class Trie {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()

    func insert(_ word: String) {
        var node = root
        for b in word.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }

    private func find(_ s: String) -> Node? {
        var node = root
        for b in s.utf8 {
            guard let nxt = node.next[Int(b) - 97] else {
                return nil
            }
            node = nxt
        }
        return node
    }

    func search(_ word: String) -> Bool {
        find(word)?.isEnd == true
    }

    func startsWith(_ prefix: String) -> Bool {
        find(prefix) != nil
    }
}"""},
 ],
 "dry": {"intro": "the example calls · approach 3", "headers": ["Call", "Walk", "Result"],
         "rows": [["insert apple", "root→a→p→p→l→e, mark e", "—"],
                  ["search app", "reach a→p→p, isEnd false", "false"],
                  ["startsWith app", "reach a→p→p", "true"],
                  ["insert app", "path exists, mark second p", "—"],
                  ["search app", "reach a→p→p, isEnd true", "true ✓"]], "hit": 4, "mono": True,
         "note": "Inserting \"app\" creates no node; it only sets a flag on the path \"apple\" already made."},
 "side": [["Set", "startsWith O(n·L)", "O(chars)", "Exact lookups only"],
          ["Dictionary trie", "O(L)", "O(chars)", "Large or unknown alphabet"],
          ["Array trie", "O(L)", "O(26·nodes)", "Default answer"]],
 "trigger": "Many queries about <b>prefixes</b> of a fixed word list, or words that share beginnings → a trie, one node per prefix.",
 "edges": "search on a prefix that exists but was never inserted → false · startsWith(\"\") → true once anything exists · inserting the same word twice is harmless.",
 "related": "#211 Design Add and Search Words Data Structure · #1268 Search Suggestions System · #648 Replace Words · #212 Word Search II",
 "recall": "Node = 26 children + isEnd. insert walks and creates; search = find(word)?.isEnd; startsWith = find(prefix) != nil.",
}

ADD_SEARCH = {
 "id": "add-and-search-words", "lc": 211, "title": "Design Add and Search Words Data Structure", "diff": "Medium",
 "tags": ["Trie", "DFS"], "tech": "Branch into every child on '.'",
 "problem": ["Support <code>addWord(word)</code> and <code>search(pattern)</code>, where the pattern may contain <code>'.'</code> to match any single letter.",
             "Without dots this is trie search. A dot means \"any child\", so the walk becomes a DFS: at a dot try all children, at a letter follow one. With at most two dots per query, the branching stays small."],
 "bullets": ["1 ≤ word.length ≤ 25; lowercase letters, and '.' in searches.", "At most 2 dots per search; at most 10⁴ calls."],
 "example": "addWord(\"bad\"), addWord(\"dad\"), addWord(\"mad\")\nsearch(\"pad\") → false\nsearch(\"bad\") → true\nsearch(\".ad\") → true\nsearch(\"b..\") → true",
 "example_note": "\".ad\" matches bad, dad and mad; one match is enough.",
 "approaches": [
  {"title": "Compare with every stored word", "time": "O(n · L) per search", "space": "O(total chars)",
   "intuition": "a word matches if it has the same length and agrees with the pattern at every non-dot position.",
   "steps": ["Store words as byte arrays.", "search: any word with equal length where each pair is equal or the pattern has '.'."],
   "note": "Every search touches every word.",
   "code": """class WordDictionary {
    private var words: [[UInt8]] = []

    func addWord(_ word: String) {
        words.append(Array(word.utf8))
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8), dot = UInt8(ascii: ".")
        return words.contains { w in
            w.count == p.count &&
                zip(w, p).allSatisfy { $1 == dot || $0 == $1 }
        }
    }
}"""},
  {"title": "Bucket words by length", "time": "O(k · L) per search, k = words of that length", "space": "O(total chars)",
   "intuition": "only words of the pattern's length can match, so group them by length first.",
   "steps": ["<code>byLength[count]</code> holds the words of that length.", "search: compare only inside the matching bucket."],
   "note": "A cheap filter that helps when lengths vary a lot.",
   "code": """class WordDictionary {
    private var byLength: [Int: [[UInt8]]] = [:]

    func addWord(_ word: String) {
        let w = Array(word.utf8)
        byLength[w.count, default: []].append(w)
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8), dot = UInt8(ascii: ".")
        return (byLength[p.count] ?? []).contains { w in
            zip(w, p).allSatisfy { $1 == dot || $0 == $1 }
        }
    }
}"""},
  {"title": "Trie + DFS on dots", "time": "O(L) per search without dots; O(26² · L) with two", "space": "O(26 · nodes)",
   "intuition": "letters follow one child; a dot tries every child. Shared prefixes are checked once, not once per word.",
   "steps": ["addWord: normal trie insert.", "dfs(node, k): at the end return isEnd.",
             "Letter: follow that child or fail. Dot: true if any child's dfs(k + 1) is true."],
   "note": "<code>contains</code> stops at the first child that matches.",
   "code": """class WordDictionary {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()

    func addWord(_ word: String) {
        var node = root
        for b in word.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }

    func search(_ word: String) -> Bool {
        let p = Array(word.utf8)
        func dfs(_ node: Node, _ k: Int) -> Bool {
            if k == p.count { return node.isEnd }
            if p[k] == UInt8(ascii: ".") {      // any child
                return node.next.contains {
                    $0.map { dfs($0, k + 1) } ?? false
                }
            }
            guard let nxt = node.next[Int(p[k]) - 97] else {
                return false
            }
            return dfs(nxt, k + 1)
        }
        return dfs(root, 0)
    }
}"""},
 ],
 "dry": {"intro": "trie holds bad, dad, mad · search \"b..\" · approach 3", "headers": ["k", "Pattern char", "Nodes tried", "Survive"],
         "rows": [["0", "b", "root → b", "b"], ["1", ".", "children of b: a", "ba"], ["2", ".", "children of ba: d", "bad"], ["3", "end", "bad.isEnd", "true ✓"]], "hit": 3, "mono": True},
 "side": [["Compare all", "O(n·L)", "O(chars)", "Very few words"],
          ["By length", "O(k·L)", "O(chars)", "Lengths vary"],
          ["Trie + DFS", "O(L) to O(26²·L)", "O(26·nodes)", "Default answer"]],
 "trigger": "Pattern search with a <b>wildcard for one letter</b> over a growing word set → trie, and branch into all children only at the wildcard.",
 "edges": "Pattern of only dots → any word of that length · pattern longer than every word → false · a prefix that exists but isn't a word → false.",
 "related": "#208 Implement Trie (Prefix Tree) · #212 Word Search II · #10 Regular Expression Matching",
 "recall": "dfs(node, k): end → isEnd; '.' → any child dfs(k + 1); letter → that child or false.",
}

SEARCH_SUGGESTIONS = {
 "id": "search-suggestions-system", "lc": 1268, "title": "Search Suggestions System", "diff": "Medium",
 "tags": ["Trie", "Sorting", "Binary search"], "tech": "Sorted list + moving lower bound",
 "problem": ["After each character typed of <code>searchWord</code>, suggest up to three products that start with the typed prefix, the lexicographically smallest ones. Return the list of suggestions per character.",
             "Sort the products once. All products with a given prefix then sit in one contiguous block, starting at the prefix's lower bound. The first three in the block are the answer. As the prefix grows, the block only moves right."],
 "bullets": ["1 ≤ products.length ≤ 1000; total length ≤ 2 · 10⁴.", "1 ≤ searchWord.length ≤ 1000; lowercase letters."],
 "example": "products = [mobile, mouse, moneypot, monitor, mousepad]\nsearchWord = \"mouse\"\n→ [[mobile, moneypot, monitor], [mobile, moneypot, monitor],\n   [mouse, mousepad], [mouse, mousepad], [mouse, mousepad]]",
 "example_note": "Sorted: mobile, moneypot, monitor, mouse, mousepad. \"mou\" starts at index 3.",
 "approaches": [
  {"title": "Filter the sorted list per prefix", "time": "O(n log n + L · n · L)", "space": "O(n)",
   "intuition": "for every prefix, scan all sorted products, keep those with the prefix, and take the first three.",
   "steps": ["Sort products.", "For each prefix: filter by <code>hasPrefix</code>, take <code>prefix(3)</code>."],
   "note": "Simple; repeats the whole scan for every character.",
   "code": """func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    let sorted = products.sorted()
    var out: [[String]] = [], prefix = ""
    for c in searchWord {
        prefix.append(c)
        let hits = sorted.filter { $0.hasPrefix(prefix) }
        out.append(Array(hits.prefix(3)))
    }
    return out
}"""},
  {"title": "Trie that keeps three suggestions per node", "time": "O(n log n + total chars)", "space": "O(total chars)",
   "intuition": "insert products in sorted order. The first three that pass through a node are exactly that prefix's suggestions, so store them on the node.",
   "steps": ["Sort, then insert each product; on every node passed, append it if the node has fewer than 3.",
             "Walk <code>searchWord</code>; each step's node holds the answer (empty once the path is gone)."],
   "note": "Answers each character in O(1) after building.",
   "code": """func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var top: [String] = []          // first three, sorted
    }
    let root = Node()
    for p in products.sorted() {
        var node = root
        for b in p.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
            if node.top.count < 3 { node.top.append(p) }
        }
    }
    var out: [[String]] = [], node: Node? = root
    for b in searchWord.utf8 {
        node = node?.next[Int(b) - 97]
        out.append(node?.top ?? [])
    }
    return out
}"""},
  {"title": "Sort + binary search, lower bound moves right", "time": "O(n log n + L · log n)", "space": "O(1) beyond the sort",
   "intuition": "the block for a prefix starts at its lower bound. A longer prefix sorts later, so the next search can start from the previous lower bound.",
   "steps": ["Sort.", "For each prefix: binary-search the first index with <code>a[i] ≥ prefix</code>, starting lo where it was.",
             "Take up to three from there that still have the prefix."],
   "note": "No extra structure, and the least memory.",
   "why": "<b>Why can lo carry over?</b> If p is a prefix of q, then p ≤ q, so everything before p's lower bound is also smaller than q.",
   "code": """func suggestedProducts(_ products: [String],
                       _ searchWord: String) -> [[String]] {
    let a = products.sorted()
    var out: [[String]] = [], prefix = "", lo = 0
    for c in searchWord {
        prefix.append(c)
        var hi = a.count                // first a[i] >= prefix
        while lo < hi {
            let mid = (lo + hi) / 2
            if a[mid] < prefix { lo = mid + 1 } else { hi = mid }
        }
        let block = a[lo..<min(lo + 3, a.count)]
        out.append(block.filter { $0.hasPrefix(prefix) })
    }
    return out
}"""},
 ],
 "dry": {"intro": "sorted = [mobile, moneypot, monitor, mouse, mousepad] · approach 3", "headers": ["Prefix", "Lower bound", "Next three", "Kept"],
         "rows": [["m", "0", "mobile, moneypot, monitor", "all 3"], ["mo", "0", "mobile, moneypot, monitor", "all 3"],
                  ["mou", "3", "mouse, mousepad", "both"], ["mous", "3", "mouse, mousepad", "both"], ["mouse", "3", "mouse, mousepad", "both ✓"]], "hit": 4},
 "side": [["Filter per prefix", "O(L·n·L)", "O(n)", "Tiny input"],
          ["Trie, top 3 per node", "O(chars)", "O(chars)", "Many searches on one list"],
          ["Sort + lower bound", "O(n log n + L log n)", "O(1)", "Default answer"]],
 "trigger": "\"Top k <b>smallest</b> words with this prefix, for every prefix typed\" → sort once; a prefix's matches form one block.",
 "edges": "No product with the first letter → every list empty · duplicate products are fine · fewer than three matches → return what there is.",
 "related": "#208 Implement Trie (Prefix Tree) · #642 Design Search Autocomplete System · #35 Search Insert Position",
 "recall": "Sort; for each prefix, lower bound (lo carries over) and take the next three that still match.",
}

LONGEST_WORD = {
 "id": "longest-word-in-dictionary", "lc": 720, "title": "Longest Word in Dictionary", "diff": "Medium",
 "tags": ["Trie", "Sorting", "Hash set"], "tech": "Grow words one letter at a time",
 "problem": ["Find the longest word in <code>words</code> that can be built one letter at a time, where every prefix along the way is also in <code>words</code>. On a tie, return the lexicographically smallest. Return \"\" if none.",
             "\"world\" counts only if w, wo, wor and worl are all words. In a trie, that means every node on the path is a word end. So the answer is the deepest node reachable through word ends only."],
 "bullets": ["1 ≤ words.length ≤ 1000; 1 ≤ words[i].length ≤ 30; lowercase."],
 "example": "[\"w\", \"wo\", \"wor\", \"worl\", \"world\"] → \"world\"\n[\"a\", \"banana\", \"app\", \"appl\", \"ap\", \"apply\", \"apple\"] → \"apple\"",
 "example_note": "apple and apply both qualify; apple is smaller.",
 "approaches": [
  {"title": "Sort + set of buildable words", "time": "O(n log n · L)", "space": "O(n · L)", "tier": "Sort + set",
   "intuition": "after sorting, a word's one-shorter prefix comes before it. A word is buildable if that prefix is already in the buildable set.",
   "steps": ["<code>built = [\"\"]</code>.", "For w in sorted order: if <code>w.dropLast()</code> is built, add w.",
             "Keep the longest; sorted order makes the first of each length the smallest."],
   "note": "Compact, and easy to get right.",
   "code": """func longestWord(_ words: [String]) -> String {
    var built: Set<String> = [""], best = ""
    for w in words.sorted()
    where built.contains(String(w.dropLast())) {
        built.insert(w)
        if w.count > best.count { best = w }  // first wins ties
    }
    return best
}"""},
  {"title": "Trie, DFS through word ends only", "time": "O(total chars)", "space": "O(26 · nodes)", "tier": "Optimal",
   "intuition": "put every word in a trie and store the word on its end node. A DFS that only enters children which end a word visits exactly the buildable words, in alphabetical order.",
   "steps": ["Insert all words; <code>node.word = w</code> at the end.",
             "DFS from root into children whose <code>word</code> is set.", "Keep the first longest seen (a to z order breaks ties)."],
   "note": "No sorting needed: child order is alphabetical.",
   "code": """func longestWord(_ words: [String]) -> String {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var word: String? = nil
    }
    let root = Node()
    for w in words {
        var node = root
        for b in w.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.word = w
    }
    var best = ""
    func dfs(_ node: Node) {            // only through word ends
        for child in node.next {
            guard let c = child, let w = c.word else { continue }
            if w.count > best.count { best = w }
            dfs(c)
        }
    }
    dfs(root)
    return best
}"""},
 ],
 "dry": {"intro": "[a, banana, app, appl, ap, apply, apple] · approach 1, sorted", "headers": ["w", "Prefix built?", "built adds", "best"],
         "rows": [["a", "\"\" yes", "a", "a"], ["ap", "a yes", "ap", "ap"], ["app", "ap yes", "app", "app"], ["appl", "app yes", "appl", "appl"],
                  ["apple", "appl yes", "apple", "apple"], ["apply", "appl yes", "apply", "apple (tie)"], ["banana", "banan no", "—", "apple ✓"]], "hit": 6},
 "side": [["Sort + set", "O(n log n·L)", "O(n·L)", "Shortest code"],
          ["Trie DFS", "O(chars)", "O(26·nodes)", "Default answer"]],
 "trigger": "A word is valid only if <b>all its prefixes</b> are valid → trie walk that may only pass through word ends (or sort so prefixes come first).",
 "edges": "No one-letter word → \"\" · several longest → smallest · duplicates don't matter.",
 "related": "#208 Implement Trie (Prefix Tree) · #1858 Longest Word With All Prefixes · #524 Longest Word in Dictionary through Deleting",
 "recall": "Sorted: keep w if dropLast(w) is built. Trie: DFS only into children that end a word; first longest wins.",
}

REPLACE_WORDS = {
 "id": "replace-words", "lc": 648, "title": "Replace Words", "diff": "Medium",
 "tags": ["Trie", "Strings"], "tech": "Stop at the first word end on the path",
 "problem": ["Given dictionary roots and a sentence, replace every word that starts with a root by the <b>shortest</b> such root. Words with no root stay as they are.",
             "Walk each word down a trie of roots. The first node marked as a root end is the shortest root. If the path breaks first, the word has no root."],
 "bullets": ["1 ≤ dictionary.length ≤ 1000; roots of length ≤ 100.", "Sentence up to 10⁶ characters, words separated by single spaces."],
 "example": "dictionary = [cat, bat, rat]\nsentence = \"the cattle was rattled by the battery\"\n→ \"the cat was rat by the bat\"",
 "example_note": "\"cattle\" → cat, \"rattled\" → rat, \"battery\" → bat.",
 "approaches": [
  {"title": "Set of roots, try every prefix", "time": "O(words · L²)", "space": "O(dictionary)",
   "intuition": "for each word, try prefixes of length 1, 2, … and return the first that is a root.",
   "steps": ["<code>roots = Set(dictionary)</code>.", "For k = 1…len: if <code>prefix(k)</code> is a root, use it.", "Otherwise keep the word."],
   "note": "Building each prefix string costs O(k), hence L² per word.",
   "code": """func replaceWords(_ dictionary: [String],
                  _ sentence: String) -> String {
    let roots = Set(dictionary)
    let words = sentence.split(separator: " ").map { w in
        for k in 1...w.count {
            let p = String(w.prefix(k))
            if roots.contains(p) { return p }
        }
        return String(w)
    }
    return words.joined(separator: " ")
}"""},
  {"title": "Trie of roots", "time": "O(total chars)", "space": "O(26 · nodes)",
   "intuition": "one walk per word. The first <code>isEnd</code> node met is the shortest root; a missing child means no root.",
   "steps": ["Insert all roots.", "For each word: walk, counting letters; at the first isEnd return the prefix of that length.",
             "If the walk stops, keep the word."],
   "note": "Each letter is looked at once, at most.",
   "code": """func replaceWords(_ dictionary: [String],
                  _ sentence: String) -> String {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    let root = Node()
    for r in dictionary {
        var node = root
        for b in r.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
        node.isEnd = true
    }
    func shortestRoot(_ w: Substring) -> Substring {
        var node = root, len = 0
        for b in w.utf8 {
            guard let nxt = node.next[Int(b) - 97] else { break }
            node = nxt; len += 1
            if node.isEnd { return w.prefix(len) }
        }
        return w
    }
    return sentence.split(separator: " ")
        .map { String(shortestRoot($0)) }
        .joined(separator: " ")
}"""},
 ],
 "dry": {"intro": "roots cat, bat, rat · word \"cattle\" · approach 2", "headers": ["Letter", "Node", "isEnd?", "Action"],
         "rows": [["c", "c", "no", "go on"], ["a", "ca", "no", "go on"], ["t", "cat", "yes", "return \"cat\" ✓"]], "hit": 2, "mono": True,
         "note": "\"the\": t has no child h in this trie, so \"the\" stays."},
 "side": [["Set of roots", "O(words·L²)", "O(dict)", "Short words"],
          ["Trie", "O(chars)", "O(26·nodes)", "Default answer"]],
 "trigger": "Find the <b>shortest dictionary prefix</b> of each word → walk a trie and stop at the first word end.",
 "edges": "A root that is itself a prefix of another root → the shorter one wins automatically · word shorter than any root → unchanged.",
 "related": "#208 Implement Trie (Prefix Tree) · #1233 Remove Sub-Folders from the Filesystem · #720 Longest Word in Dictionary",
 "recall": "Trie of roots; walk each word, return at the first isEnd, keep the word if the path breaks.",
}

REMOVE_SUBFOLDERS = {
 "id": "remove-sub-folders", "lc": 1233, "title": "Remove Sub-Folders from the Filesystem", "diff": "Medium",
 "tags": ["Trie", "Sorting", "Strings"], "tech": "Sorted order puts parents first",
 "problem": ["Given folder paths like <code>\"/a/b\"</code>, remove every folder that is inside another folder in the list. Return the rest in any order.",
             "\"/a/b\" is inside \"/a\", but \"/ab\" is not: the parent must be followed by <code>/</code>. After sorting, a parent comes right before its whole subtree, so one pass comparing with the last kept folder is enough."],
 "bullets": ["1 ≤ folder.length ≤ 4 · 10⁴; each path ≤ 100 chars of lowercase letters and '/'.", "Paths are unique and start with '/'."],
 "example": "[\"/a\", \"/a/b\", \"/c/d\", \"/c/d/e\", \"/c/f\"] → [\"/a\", \"/c/d\", \"/c/f\"]\n[\"/a/b/c\", \"/a/b/ca\", \"/a/b/d\"] → all three",
 "example_note": "\"/a/b/ca\" is not inside \"/a/b/c\".",
 "approaches": [
  {"title": "Set, check every parent", "time": "O(n · L²)", "space": "O(n · L)", "tier": "Brute force",
   "intuition": "a folder is a sub-folder if one of its parent paths (cut at a '/') is in the list.",
   "steps": ["<code>all = Set(folder)</code>.", "For each '/' after position 0: is the part before it in the set?", "Keep folders where no parent is."],
   "note": "Each cut builds a new string, hence the extra L.",
   "code": """func removeSubfolders(_ folder: [String]) -> [String] {
    let all = Set(folder)
    return folder.filter { f in
        let s = Array(f)
        for i in 1..<s.count where s[i] == "/" {
            if all.contains(String(s[..<i])) { return false }
        }
        return true
    }
}"""},
  {"title": "Trie of path parts", "time": "O(total chars)", "space": "O(total chars)", "tier": "Trie",
   "intuition": "each node is a folder name. A folder is removed if a node on its path, before its own, marks the end of another folder.",
   "steps": ["Insert each path split on '/'; mark the last node.", "For each folder: walk its parts except the last; any marked node → remove."],
   "note": "Shows the tree structure directly.",
   "code": """func removeSubfolders(_ folder: [String]) -> [String] {
    final class Node {
        var next: [Substring: Node] = [:]
        var isEnd = false
    }
    let root = Node()
    for f in folder {
        var node = root
        for part in f.split(separator: "/") {
            if node.next[part] == nil { node.next[part] = Node() }
            node = node.next[part]!
        }
        node.isEnd = true
    }
    return folder.filter { f in
        var node = root
        for part in f.split(separator: "/").dropLast() {
            node = node.next[part]!
            if node.isEnd { return false }   // a parent exists
        }
        return true
    }
}"""},
  {"title": "Sort, compare with the last kept", "time": "O(n log n · L)", "space": "O(1) beyond the output", "tier": "Optimal",
   "intuition": "sorted, a folder's sub-folders follow it directly. Skip anything that starts with the last kept folder + \"/\".",
   "steps": ["Sort.", "If <code>f.hasPrefix(last + \"/\")</code>, skip.", "Otherwise keep f; it becomes the new last."],
   "note": "The trailing \"/\" is what keeps \"/ab\" from looking like a child of \"/a\".",
   "why": "<b>Why is one comparison enough?</b> '/' sorts before every letter, so \"/a/…\" paths come right after \"/a\" and before \"/ab\". The subtree is one block.",
   "code": """func removeSubfolders(_ folder: [String]) -> [String] {
    var out: [String] = []
    for f in folder.sorted() {
        if let last = out.last, f.hasPrefix(last + "/") {
            continue                    // inside the last kept
        }
        out.append(f)
    }
    return out
}"""},
 ],
 "dry": {"intro": "[/a, /a/b, /c/d, /c/d/e, /c/f] sorted · approach 3", "headers": ["f", "last kept", "Starts with last + \"/\"?", "out"],
         "rows": [["/a", "—", "—", "/a"], ["/a/b", "/a", "yes, skip", "/a"], ["/c/d", "/a", "no", "/a, /c/d"], ["/c/d/e", "/c/d", "yes, skip", "/a, /c/d"], ["/c/f", "/c/d", "no", "/a, /c/d, /c/f ✓"]], "hit": 4, "mono": True},
 "side": [["Set of parents", "O(n·L²)", "O(n·L)", "Unsorted output needed"],
          ["Trie of parts", "O(chars)", "O(chars)", "Tree shown directly"],
          ["Sort + last kept", "O(n log n·L)", "O(1)", "Default answer"]],
 "trigger": "Remove items that are <b>extensions of another item</b> (paths, prefixes) → sort so each parent precedes its block, or use a trie.",
 "edges": "\"/a\" and \"/ab\" are unrelated · deep nesting \"/a/b/c\" under \"/a\" is removed too · a single folder stays.",
 "related": "#648 Replace Words · #208 Implement Trie (Prefix Tree) · #588 Design In-Memory File System",
 "recall": "Sort; keep f unless it starts with lastKept + \"/\".",
}

LONGEST_COMMON_PREFIX_INTS = {
 "id": "length-of-longest-common-prefix", "lc": 3043, "title": "Find the Length of the Longest Common Prefix", "diff": "Medium",
 "tags": ["Trie", "Hash set", "Digits"], "tech": "Store every prefix of the first array",
 "problem": ["For positive integers <code>arr1</code> and <code>arr2</code>, find the longest common prefix of digits over all pairs (x from arr1, y from arr2). Return its length, or 0.",
             "Prefixes of a number are what remains after dropping digits from the right: 1234 → 123 → 12 → 1. Store all prefixes of arr1 in a set. For each y, drop digits until the rest is in the set."],
 "bullets": ["1 ≤ arr1.length, arr2.length ≤ 5 · 10⁴.", "1 ≤ values ≤ 10⁸ (at most 9 digits)."],
 "example": "arr1 = [1, 10, 100], arr2 = [1000] → 3\narr1 = [1, 2, 3], arr2 = [4, 4, 4] → 0",
 "example_note": "100 and 1000 share \"100\".",
 "approaches": [
  {"title": "Compare every pair", "time": "O(n · m · d)", "space": "O(d)",
   "intuition": "turn both numbers into digit strings and count matching leading digits.",
   "steps": ["For every x, y: walk digits while equal.", "Keep the maximum."],
   "note": "2.5 · 10⁹ pairs at the limit; too slow.",
   "code": """func longestCommonPrefix(_ arr1: [Int],
                         _ arr2: [Int]) -> Int {
    var best = 0
    for x in arr1 {
        let a = Array(String(x))
        for y in arr2 {
            let b = Array(String(y))
            var k = 0
            while k < min(a.count, b.count) && a[k] == b[k] {
                k += 1
            }
            best = max(best, k)
        }
    }
    return best
}"""},
  {"title": "Digit trie of arr1", "time": "O((n + m) · d)", "space": "O(10 · nodes)",
   "intuition": "insert the digits of every x into a 10-way trie. Walking y's digits, the depth reached is its longest prefix shared with some x.",
   "steps": ["Insert each x digit by digit.", "For each y: walk while the child exists; depth = shared length.", "Keep the maximum."],
   "note": "The textbook trie version.",
   "code": """func longestCommonPrefix(_ arr1: [Int],
                         _ arr2: [Int]) -> Int {
    final class Node {
        var next = [Node?](repeating: nil, count: 10)
    }
    let root = Node()
    for x in arr1 {
        var node = root
        for d in String(x).utf8 {
            let i = Int(d) - 48
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
    }
    var best = 0
    for y in arr2 {
        var node = root, len = 0
        for d in String(y).utf8 {
            guard let nxt = node.next[Int(d) - 48] else { break }
            node = nxt; len += 1
        }
        best = max(best, len)
    }
    return best
}"""},
  {"title": "Set of numeric prefixes", "time": "O((n + m) · d)", "space": "O(n · d)",
   "intuition": "a number's prefixes are x, x / 10, x / 100, … Put them all in a set; for each y divide by 10 until it is in the set.",
   "steps": ["For each x: insert x, x / 10, … (stop early if already there).",
             "For each y: while y &gt; 0 and not in the set, y /= 10.", "If y &gt; 0, its digit count is a candidate."],
   "note": "No strings while building; plain integer division.",
   "code": """func longestCommonPrefix(_ arr1: [Int],
                         _ arr2: [Int]) -> Int {
    var prefixes = Set<Int>()
    for var x in arr1 {
        while x > 0 && prefixes.insert(x).inserted { x /= 10 }
    }
    var best = 0
    for var y in arr2 {
        while y > 0 && !prefixes.contains(y) { y /= 10 }
        if y > 0 { best = max(best, String(y).count) }
    }
    return best
}"""},
 ],
 "dry": {"intro": "arr1 = [1, 10, 100], arr2 = [1000] · approach 3", "headers": ["Step", "Set / y", "Result"],
         "rows": [["insert 1", "{1}", "—"], ["insert 10", "{1, 10}", "stops at 1 (already in)"], ["insert 100", "{1, 10, 100}", "stops at 10"],
                  ["y = 1000", "not in set → 100", "100 in set"], ["length of 100", "3", "best = 3 ✓"]], "hit": 4},
 "side": [["All pairs", "O(n·m·d)", "O(d)", "Tiny arrays"],
          ["Digit trie", "O((n+m)·d)", "O(10·nodes)", "Trie practice"],
          ["Prefix set", "O((n+m)·d)", "O(n·d)", "Default answer"]],
 "trigger": "Longest shared <b>leading part</b> between any element of one set and any of another → store all prefixes of one side, look up the other.",
 "edges": "No shared first digit → 0 · equal numbers → full length · prefixes stop early once already stored.",
 "related": "#14 Longest Common Prefix · #208 Implement Trie (Prefix Tree) · #421 Maximum XOR of Two Numbers in an Array",
 "recall": "Insert x, x/10, … into a set; for y, divide by 10 until found; answer = digits of what's left.",
}

TWO_EDITS = {
 "id": "words-within-two-edits", "lc": 2452, "title": "Words Within Two Edits of Dictionary", "diff": "Medium",
 "tags": ["Strings", "Trie"], "tech": "Count mismatches, stop at three",
 "problem": ["All words in <code>queries</code> and <code>dictionary</code> have the same length. An edit changes one letter. Return, in order, the queries that can become some dictionary word with at most two edits.",
             "With equal lengths, the number of edits is just the number of positions where the letters differ. So each check is a mismatch count that can stop as soon as it passes two."],
 "bullets": ["1 ≤ queries.length, dictionary.length ≤ 100; word length ≤ 100; lowercase."],
 "example": "queries = [word, note, ants, wood]\ndictionary = [wood, joke, moat]\n→ [word, note, wood]",
 "example_note": "word → wood (1 edit), note → joke (2), wood → wood (0). ants needs more than 2 for every word.",
 "approaches": [
  {"title": "Trie walk with an edit budget", "time": "O(q · 26 · L · branches)", "space": "O(26 · nodes)", "tier": "Trie",
   "intuition": "walk the dictionary trie, following any child. Matching the query's letter is free; any other child costs one edit. Fail when the budget runs out.",
   "steps": ["Insert the dictionary.", "<code>fits(q, node, k, edits)</code>: at the end → true.",
             "For each child c: cost = c == q[k] ? 0 : 1; recurse if edits ≥ cost."],
   "note": "Shares work across dictionary words with common prefixes, but branches a lot.",
   "code": """func twoEditWords(_ queries: [String],
                  _ dictionary: [String]) -> [String] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
    }
    let root = Node()
    for w in dictionary {
        var node = root
        for b in w.utf8 {
            let i = Int(b) - 97
            if node.next[i] == nil { node.next[i] = Node() }
            node = node.next[i]!
        }
    }
    func fits(_ q: [Int], _ node: Node,
              _ k: Int, _ edits: Int) -> Bool {
        if k == q.count { return true }
        for c in 0..<26 {
            guard let nxt = node.next[c] else { continue }
            let cost = c == q[k] ? 0 : 1
            if edits >= cost && fits(q, nxt, k + 1, edits - cost) {
                return true
            }
        }
        return false
    }
    return queries.filter {
        fits($0.utf8.map { Int($0) - 97 }, root, 0, 2)
    }
}"""},
  {"title": "Compare with every dictionary word", "time": "O(q · d · L)", "space": "O(d · L)", "tier": "Optimal",
   "intuition": "for each query, look for one dictionary word with at most two differing positions. Stop counting at the third mismatch.",
   "steps": ["Store dictionary words as byte arrays.", "For each query: any word where mismatches ≤ 2?", "Keep the query if so (order preserved by filter)."],
   "note": "10⁶ letter comparisons at the limit; simple and fast.",
   "why": "<b>Why not use the trie here?</b> With only 100 words, the trie's branching costs more than it saves. It pays off when the dictionary is large and the budget small.",
   "code": """func twoEditWords(_ queries: [String],
                  _ dictionary: [String]) -> [String] {
    let dict = dictionary.map { Array($0.utf8) }
    return queries.filter { q in
        let a = Array(q.utf8)
        return dict.contains { w in
            var diff = 0
            for i in a.indices where a[i] != w[i] {
                diff += 1
                if diff > 2 { return false }   // give up early
            }
            return true
        }
    }
}"""},
 ],
 "dry": {"intro": "query \"note\" against [wood, joke, moat] · approach 2", "headers": ["Word", "Mismatches", "≤ 2?"],
         "rows": [["wood", "n/w, t/d → then e/d: 3", "no, stop"], ["joke", "n/j, t/k: 2", "yes ✓"]], "hit": 1, "mono": True},
 "side": [["Trie + budget", "branches", "O(26·nodes)", "Big dictionary"],
          ["Compare all", "O(q·d·L)", "O(d·L)", "Default answer"]],
 "trigger": "Same-length words within <b>k substitutions</b> → count mismatched positions with an early exit (a trie with a budget when the dictionary is huge).",
 "edges": "Query in the dictionary → 0 edits, kept · one-letter words always fit · keep queries in input order.",
 "related": "#211 Design Add and Search Words Data Structure · #72 Edit Distance · #161 One Edit Distance",
 "recall": "For each query: any dictionary word with ≤ 2 mismatched positions; break at the third.",
}

MAX_XOR = {
 "id": "maximum-xor-of-two-numbers", "lc": 421, "title": "Maximum XOR of Two Numbers in an Array", "diff": "Medium",
 "tags": ["Binary trie", "Bits", "Greedy"], "tech": "Go the opposite bit whenever you can",
 "problem": ["Return the maximum <code>nums[i] XOR nums[j]</code> over all pairs.",
             "XOR is large when high bits differ. Store the numbers bit by bit, highest first, in a binary trie. For each x, walk down choosing the opposite bit whenever that branch exists: each choice fixes one more bit of the answer, from the top down."],
 "bullets": ["1 ≤ n ≤ 2 · 10⁵; 0 ≤ nums[i] &lt; 2³¹."],
 "example": "[3, 10, 5, 25, 2, 8] → 28\n[14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70] → 127",
 "example_note": "5 XOR 25 = 00101 ^ 11001 = 11100 = 28.",
 "approaches": [
  {"title": "Try every pair", "time": "O(n²)", "space": "O(1)",
   "intuition": "XOR all pairs and keep the largest.",
   "steps": ["Two loops; <code>best = max(best, a ^ b)</code>."],
   "note": "4 · 10¹⁰ pairs at the limit.",
   "code": """func findMaximumXOR(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        for j in i..<nums.count {
            best = max(best, nums[i] ^ nums[j])
        }
    }
    return best
}"""},
  {"title": "Grow the answer bit by bit with a prefix set", "time": "O(31 · n)", "space": "O(n)",
   "intuition": "decide the answer from the top bit down. To test whether this bit can be 1, look for two prefixes p, q with p ^ q == candidate, i.e. q == p ^ candidate.",
   "steps": ["mask keeps the top bits seen so far.", "seen = all <code>x &amp; mask</code>.",
             "candidate = best with this bit set; if some p has <code>p ^ candidate</code> in seen, keep it."],
   "note": "Same idea as two-sum, done on prefixes.",
   "code": """func findMaximumXOR(_ nums: [Int]) -> Int {
    var best = 0, mask = 0
    for bit in stride(from: 30, through: 0, by: -1) {
        mask |= 1 << bit
        let seen = Set(nums.map { $0 & mask })
        let want = best | (1 << bit)    // can this bit be 1?
        if seen.contains(where: { seen.contains($0 ^ want) }) {
            best = want
        }
    }
    return best
}"""},
  {"title": "Binary trie, greedy opposite bit", "time": "O(31 · n)", "space": "O(31 · n) nodes",
   "intuition": "insert every number as 31 bits. For each x, walk from the top: if the child with the opposite bit exists, take it and set that bit of the result; otherwise follow the same bit.",
   "steps": ["Insert all numbers, bits 30 down to 0.", "For each x: opposite child exists → bit is 1 in the XOR, go there; else go the same way.",
             "Track the largest result."],
   "note": "Each walk always succeeds: every node has at least one child.",
   "why": "<b>Why is greedy right?</b> A 1 at a higher bit beats all lower bits together (2ᵏ &gt; 2ᵏ − 1), so taking the opposite branch whenever possible is never wrong.",
   "code": """func findMaximumXOR(_ nums: [Int]) -> Int {
    final class Node { var kid: [Node?] = [nil, nil] }
    let root = Node()
    for x in nums {
        var node = root
        for bit in stride(from: 30, through: 0, by: -1) {
            let b = (x >> bit) & 1
            if node.kid[b] == nil { node.kid[b] = Node() }
            node = node.kid[b]!
        }
    }
    var best = 0
    for x in nums {
        var node = root, got = 0
        for bit in stride(from: 30, through: 0, by: -1) {
            let b = (x >> bit) & 1
            if let opp = node.kid[1 - b] {  // differ: bit is 1
                got |= 1 << bit; node = opp
            } else {
                node = node.kid[b]!
            }
        }
        best = max(best, got)
    }
    return best
}"""},
 ],
 "dry": {"intro": "trie holds [3, 10, 5, 25, 2, 8] · query x = 5 (00101) · approach 3, low 5 bits", "headers": ["Bit", "x bit", "Opposite exists?", "XOR so far"],
         "rows": [["4", "0", "1 yes (25)", "10000"], ["3", "0", "1 yes (25 = 11…)", "11000"], ["2", "1", "0 yes (25 = 110…)", "11100"],
                  ["1", "0", "1 no (25 = 1100…)", "11100"], ["0", "1", "0 no (25 = 11001)", "11100 = 28 ✓"]], "hit": 4, "mono": True},
 "side": [["All pairs", "O(n²)", "O(1)", "Never at this size"],
          ["Prefix set", "O(31·n)", "O(n)", "No tree code"],
          ["Binary trie", "O(31·n)", "O(31·n)", "Default answer"]],
 "trigger": "Maximise <b>XOR</b> of a pair (or of x with a set) → binary trie on bits, high to low, always try the opposite bit.",
 "edges": "One element → 0 · all equal → 0 · values up to 2³¹ − 1 need bits 30 to 0.",
 "related": "#1707 Maximum XOR With an Element From Array · #1938 Maximum Genetic Difference Query · #136 Single Number",
 "recall": "Insert 31-bit paths; for each x take the opposite bit when that child exists, set that bit of the result.",
}

WORD_SEARCH_II = {
 "id": "word-search-ii", "lc": 212, "title": "Word Search II", "diff": "Hard",
 "tags": ["Trie", "Backtracking", "Grid DFS"], "tech": "One DFS, guided by a trie of all words",
 "problem": ["Return every word from <code>words</code> that can be traced on the letter <code>board</code> through horizontally or vertically adjacent cells, using each cell at most once per word.",
             "Searching each word separately repeats the same paths again and again. Put all words in a trie and run one DFS from each cell: a path only continues while it is a prefix of some word, and each word end reached is a found word."],
 "bullets": ["1 ≤ m, n ≤ 12; 1 ≤ words.length ≤ 3 · 10⁴; word length ≤ 10.", "Lowercase letters; words are unique."],
 "example": "board =\n  o a a n\n  e t a e\n  i h k r\n  i f l v\nwords = [oath, pea, eat, rain] → [oath, eat]",
 "example_note": "pea and rain cannot be traced.",
 "approaches": [
  {"title": "Word Search I for every word", "time": "O(W · m · n · 4^L)", "space": "O(L)",
   "intuition": "for each word, try a backtracking DFS from every cell, marking cells used on the current path.",
   "steps": ["dfs(w, k, r, c): out of bounds or wrong letter → false; k == len → true.",
             "Mark the cell, try four directions, unmark (<code>defer</code>).", "Keep words found from some cell."],
   "note": "3 · 10⁴ words × 144 cells × branching: far too slow at the limit.",
   "code": """func findWords(_ board: [[Character]],
               _ words: [String]) -> [String] {
    var b = board
    let m = b.count, n = b[0].count
    func dfs(_ w: [Character], _ k: Int,
             _ r: Int, _ c: Int) -> Bool {
        if k == w.count { return true }
        guard r >= 0, r < m, c >= 0, c < n,
              b[r][c] == w[k] else { return false }
        b[r][c] = "#"                   // used on this path
        defer { b[r][c] = w[k] }
        return dfs(w, k + 1, r + 1, c) || dfs(w, k + 1, r - 1, c)
            || dfs(w, k + 1, r, c + 1) || dfs(w, k + 1, r, c - 1)
    }
    return words.filter { word in
        let w = Array(word)
        for r in 0..<m {
            for c in 0..<n where dfs(w, 0, r, c) { return true }
        }
        return false
    }
}"""},
  {"title": "Trie of words + one DFS, with pruning", "time": "O(m · n · 3^L)", "space": "O(total chars)",
   "intuition": "the DFS carries a trie node instead of a word. A missing child ends the path at once. A node holding a word is a hit; clear it so the word is reported once, and delete branches that become empty.",
   "steps": ["Insert all words; store the word on its end node.",
             "dfs(r, c, parent): no child for this letter → return. Word here → record, set to nil.",
             "Mark the cell, recurse on neighbours, unmark.", "If the child now has no children and no word, remove it from parent."],
   "note": "Pruning matters: without it, found words keep costing DFS time.",
   "why": "<b>Why 3^L and not 4^L?</b> After the first step, one direction is the cell you came from, which is marked.",
   "code": """func findWords(_ board: [[Character]],
               _ words: [String]) -> [String] {
    final class Node {
        var next: [Character: Node] = [:]
        var word: String? = nil
    }
    let root = Node()
    for w in words {
        var node = root
        for ch in w {
            if node.next[ch] == nil { node.next[ch] = Node() }
            node = node.next[ch]!
        }
        node.word = w
    }
    var b = board, found: [String] = []
    let m = b.count, n = b[0].count
    let dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    func dfs(_ r: Int, _ c: Int, _ parent: Node) {
        let ch = b[r][c]
        guard let node = parent.next[ch] else { return }
        if let w = node.word { found.append(w); node.word = nil }
        b[r][c] = "#"
        for (dr, dc) in dirs {
            let nr = r + dr, nc = c + dc
            if nr >= 0, nr < m, nc >= 0, nc < n {
                dfs(nr, nc, node)
            }
        }
        b[r][c] = ch
        if node.next.isEmpty && node.word == nil {
            parent.next[ch] = nil       // prune a used-up branch
        }
    }
    for r in 0..<m {
        for c in 0..<n { dfs(r, c, root) }
    }
    return found
}"""},
 ],
 "dry": {"intro": "words oath, pea, eat, rain · start at (0, 0) 'o' · approach 2", "headers": ["Cell", "Letter", "Trie node", "Event"],
         "rows": [["(0,0)", "o", "o", "go on"], ["(0,1)", "a", "oa", "go on"], ["(1,1)", "t", "oat", "go on"], ["(2,1)", "h", "oath", "found oath, prune ✓"]], "hit": 3, "mono": True,
         "note": "From (1,0) 'e', the path e → a → t finds eat later in the same scan."},
 "side": [["Per word", "O(W·m·n·4^L)", "O(L)", "One or two words"],
          ["Trie + one DFS", "O(m·n·3^L)", "O(chars)", "Default answer"]],
 "trigger": "Find <b>many words</b> in one grid → trie of the words, a single backtracking DFS that follows trie children.",
 "edges": "Same word reachable twice → report once (clear node.word) · word longer than the cells → never found · one-cell board.",
 "related": "#79 Word Search · #208 Implement Trie (Prefix Tree) · #211 Design Add and Search Words Data Structure",
 "recall": "DFS carries a trie node; missing child → stop; node.word → record and clear; mark, recurse, unmark, prune empty child.",
}

STREAM_CHECKER = {
 "id": "stream-of-characters", "lc": 1032, "title": "Stream of Characters", "diff": "Hard",
 "tags": ["Trie", "Design", "Strings"], "tech": "Trie of reversed words, read the stream backwards",
 "problem": ["Build <code>StreamChecker(words)</code>. Each <code>query(letter)</code> appends a letter to a stream and returns true if some word is a suffix of the stream so far.",
             "A suffix ends at the newest letter, so read the stream from the newest letter backwards. Store the words reversed in a trie; the backward walk then follows the trie and succeeds at the first word end."],
 "bullets": ["1 ≤ words.length ≤ 2000; word length ≤ 200; lowercase.", "At most 4 · 10⁴ queries."],
 "example": "words = [cd, f, kl]\nquery a → false, b → false, c → false, d → true,\ne → false, f → true, … k → false, l → true",
 "example_note": "After d, the stream ends in \"cd\".",
 "approaches": [
  {"title": "Check every word as a suffix", "time": "O(W · L) per query", "space": "O(stream + words)",
   "intuition": "append the letter, then ask each word whether it matches the end of the stream.",
   "steps": ["Keep the stream as an array.", "query: any word w with <code>stream.suffix(w.count) == w</code>."],
   "note": "2000 words × 200 letters per query: slow at 4 · 10⁴ queries.",
   "code": """class StreamChecker {
    private let words: [[Character]]
    private var stream: [Character] = []

    init(_ words: [String]) {
        self.words = words.map { Array($0) }
    }

    func query(_ letter: Character) -> Bool {
        stream.append(letter)
        return words.contains { w in
            w.count <= stream.count &&
                stream.suffix(w.count).elementsEqual(w)
        }
    }
}"""},
  {"title": "Reversed-word trie, walk back from the newest letter", "time": "O(L) per query", "space": "O(total chars + stream)",
   "intuition": "insert each word reversed. On a query, start at the newest letter and step back while the trie has a child; hitting a word end means that word is a suffix.",
   "steps": ["init: insert reversed words; remember the longest length.",
             "query: append; walk back from the end, at most maxLen letters.", "True at the first <code>isEnd</code>; false when the path breaks."],
   "note": "Aho-Corasick also solves this in O(1) amortised per letter, with much more code.",
   "code": """class StreamChecker {
    private final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    private let root = Node()
    private var stream: [Int] = []
    private var maxLen = 0

    init(_ words: [String]) {
        for w in words {
            var node = root
            for b in w.utf8.reversed() {    // store reversed
                let i = Int(b) - 97
                if node.next[i] == nil { node.next[i] = Node() }
                node = node.next[i]!
            }
            node.isEnd = true
            maxLen = max(maxLen, w.utf8.count)
        }
    }

    func query(_ letter: Character) -> Bool {
        stream.append(Int(letter.asciiValue!) - 97)
        var node = root, i = stream.count - 1
        while i >= 0, stream.count - i <= maxLen,
              let nxt = node.next[stream[i]] {
            if nxt.isEnd { return true }
            node = nxt; i -= 1
        }
        return false
    }
}"""},
 ],
 "dry": {"intro": "words cd, f, kl → trie of dc, f, lk · stream \"abcd\" · approach 2", "headers": ["Step back", "Letter", "Trie node", "isEnd?"],
         "rows": [["1", "d", "d", "no"], ["2", "c", "dc", "yes → true ✓"]], "hit": 1, "mono": True,
         "note": "On the query 'e' the first step already fails: no reversed word starts with e."},
 "side": [["Check all suffixes", "O(W·L) per query", "O(words)", "Few short words"],
          ["Reversed trie", "O(L) per query", "O(chars)", "Default answer"]],
 "trigger": "\"Does the stream <b>end with</b> any of these words?\" → reversed trie, walk back from the newest character.",
 "edges": "Word longer than the stream so far → can't match yet · overlapping words: the shortest match returns first · stream can be capped at maxLen letters.",
 "related": "#208 Implement Trie (Prefix Tree) · #212 Word Search II · #745 Prefix and Suffix Search",
 "recall": "Insert words reversed; per query walk from the last letter backwards; true at the first isEnd.",
}

CONCATENATED_WORDS = {
 "id": "concatenated-words", "lc": 472, "title": "Concatenated Words", "diff": "Hard",
 "tags": ["Trie", "DP", "Word break"], "tech": "Word Break using only shorter words",
 "problem": ["Return every word in the list that is made by joining at least two shorter words from the same list (words may repeat).",
             "That is Word Break with the list as the dictionary, except a word may not use itself. Process words from shortest to longest and only allow the words added so far: then any successful split uses at least two pieces."],
 "bullets": ["1 ≤ words.length ≤ 10⁴; word length ≤ 30; total ≤ 10⁵ chars.", "Words are unique."],
 "example": "[cat, cats, catsdogcats, dog, dogcatsdog, hippopotamuses, rat, ratcatdogcat]\n→ [catsdogcats, dogcatsdog, ratcatdogcat]",
 "example_note": "catsdogcats = cats + dog + cats.",
 "approaches": [
  {"title": "Sort by length, Word Break with a set", "time": "O(n · L³)", "space": "O(total chars)",
   "intuition": "ok[i] means the first i letters split into dictionary words. ok[i] is true if some ok[j] is true and word[j..&lt;i] is in the set of shorter words.",
   "steps": ["Sort by length.", "For each word: ok[0] = true; fill ok[1…n].", "ok[n] → concatenated. Then add the word to the set."],
   "note": "Making each substring costs O(L), hence L³.",
   "code": """func findAllConcatenatedWordsInADict(
    _ words: [String]
) -> [String] {
    var dict = Set<String>(), out: [String] = []
    for w in words.sorted(by: { $0.count < $1.count }) {
        let s = Array(w), n = s.count
        var ok = [Bool](repeating: false, count: n + 1)
        ok[0] = true
        for i in stride(from: 1, through: n, by: 1) {
            for j in 0..<i
            where ok[j] && dict.contains(String(s[j..<i])) {
                ok[i] = true; break
            }
        }
        if n > 0 && ok[n] { out.append(w) }
        dict.insert(w)
    }
    return out
}"""},
  {"title": "Sort by length, Word Break walking a trie", "time": "O(n · L²)", "space": "O(26 · nodes)",
   "intuition": "from each reachable position i, walk the trie forward along the word. Every word end met marks a new reachable position, without building substrings.",
   "steps": ["Sort by length; trie starts empty.", "For each word: ok[0] = true; for every reachable i, walk the trie from i and set ok[j] at each isEnd.",
             "ok[n] → concatenated. Then insert the word."],
   "note": "Each start walks at most L letters: L² per word.",
   "code": """func findAllConcatenatedWordsInADict(
    _ words: [String]
) -> [String] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var isEnd = false
    }
    let root = Node()
    var out: [String] = []
    for w in words.sorted(by: { $0.count < $1.count }) {
        let s = w.utf8.map { Int($0) - 97 }, n = s.count
        var ok = [Bool](repeating: false, count: n + 1)
        ok[0] = true
        for i in 0..<n where ok[i] {    // walk the trie from i
            var node = root, j = i
            while j < n, let nxt = node.next[s[j]] {
                node = nxt; j += 1
                if node.isEnd { ok[j] = true }
            }
        }
        if n > 0 && ok[n] { out.append(w) }
        var node = root                 // then add w itself
        for c in s {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
        }
        node.isEnd = true
    }
    return out
}"""},
 ],
 "dry": {"intro": "\"catsdogcats\" with cat, cats, dog in the trie · approach 2", "headers": ["From i", "Walk", "Marks"],
         "rows": [["0", "c-a-t (end), c-a-t-s (end)", "ok[3], ok[4]"], ["3", "s… no word starts with s", "—"],
                  ["4", "d-o-g (end)", "ok[7]"], ["7", "c-a-t (end), c-a-t-s (end)", "ok[10], ok[11]"], ["end", "ok[11] true", "concatenated ✓"]], "hit": 4, "mono": True},
 "side": [["Word Break + set", "O(n·L³)", "O(chars)", "Short words"],
          ["Word Break + trie", "O(n·L²)", "O(26·nodes)", "Default answer"]],
 "trigger": "Which words <b>split into other words</b> of the same list → sort by length, Word Break against the words seen so far.",
 "edges": "Empty string in the input must not count as a piece (skip n == 0) · a word can reuse the same piece (\"aaaa\" from \"a\") · single word list → none.",
 "related": "#139 Word Break · #140 Word Break II · #208 Implement Trie (Prefix Tree)",
 "recall": "Sort by length; ok[0] = true; from each ok[i] walk the trie, set ok[j] at word ends; ok[n] → answer; then insert.",
}

WORD_SQUARES = {
 "id": "word-squares", "lc": 425, "title": "Word Squares", "diff": "Hard",
 "tags": ["Trie", "Backtracking"], "tech": "Row k must start with column k",
 "problem": ["Given unique words of equal length L, return all word squares: L words (repeats allowed) where row k reads the same as column k.",
             "Once rows 0…k − 1 are chosen, column k is already partly fixed: its first k letters are row 0's k-th letter, row 1's k-th letter, and so on. So row k must start with that prefix. Backtracking needs a fast \"words with this prefix\" lookup."],
 "bullets": ["1 ≤ words.length ≤ 1000; 1 ≤ L ≤ 4; lowercase; unique."],
 "example": "[area, lead, wall, lady, ball]\n→ [[ball, area, lead, lady], [wall, area, lead, lady]]",
 "example_note": "ball / area / lead / lady reads the same down the columns.",
 "approaches": [
  {"title": "Backtrack, scan all words for the prefix", "time": "O(n^L · L) in the worst case", "space": "O(L²)",
   "intuition": "for row k, build the prefix from column k of the rows so far and try every word that starts with it.",
   "steps": ["square empty; build().", "k == L → record.", "prefix = rows' k-th letters; for each word starting with it: add, recurse, remove."],
   "note": "Each step scans all n words.",
   "code": """func wordSquares(_ words: [String]) -> [[String]] {
    let w = words.map { Array($0) }, L = w[0].count
    var square: [[Character]] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { String($0) }); return }
        let prefix = square.map { $0[k] }   // column k so far
        for cand in w where cand.starts(with: prefix) {
            square.append(cand); build(); square.removeLast()
        }
    }
    build()
    return out
}"""},
  {"title": "Backtrack with a prefix → words map", "time": "O(n · L²) to build, then output-sized", "space": "O(n · L²)",
   "intuition": "precompute every prefix of every word (including \"\") and the indices of words with it. Each step is then one lookup.",
   "steps": ["<code>byPrefix[word[..&lt;k]]</code> gets the word's index for k = 0…L.", "Backtrack as before, but iterate only <code>byPrefix[prefix]</code>."],
   "note": "Simple, with string keys.",
   "code": """func wordSquares(_ words: [String]) -> [[String]] {
    let w = words.map { Array($0) }, L = w[0].count
    var byPrefix: [String: [Int]] = [:]
    for (i, word) in w.enumerated() {
        for k in 0...L {
            byPrefix[String(word[..<k]), default: []].append(i)
        }
    }
    var square: [Int] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { words[$0] }); return }
        let prefix = String(square.map { w[$0][k] })
        for i in byPrefix[prefix] ?? [] {
            square.append(i); build(); square.removeLast()
        }
    }
    build()
    return out
}"""},
  {"title": "Backtrack with a trie that lists word indices", "time": "O(n · L) to build, then output-sized", "space": "O(n · L)",
   "intuition": "each trie node keeps the indices of the words passing through it. The prefix for row k is found by walking column k down the trie.",
   "steps": ["Insert each word; append its index on every node passed (root too).",
             "Row k: walk the trie with letters <code>w[row][k]</code> for the rows chosen.", "Try every index on the node reached."],
   "note": "No string keys; same lookups.",
   "code": """func wordSquares(_ words: [String]) -> [[String]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var ids: [Int] = []             // words through here
    }
    let w = words.map { $0.utf8.map { Int($0) - 97 } }
    let L = w[0].count, root = Node()
    for (i, word) in w.enumerated() {
        var node = root
        node.ids.append(i)
        for c in word {
            if node.next[c] == nil { node.next[c] = Node() }
            node = node.next[c]!
            node.ids.append(i)
        }
    }
    var square: [Int] = [], out: [[String]] = []
    func build() {
        let k = square.count
        if k == L { out.append(square.map { words[$0] }); return }
        var node: Node? = root
        for i in square { node = node?.next[w[i][k]] }  // column k
        for i in node?.ids ?? [] {
            square.append(i); build(); square.removeLast()
        }
    }
    build()
    return out
}"""},
 ],
 "dry": {"intro": "[area, lead, wall, lady, ball] · first row ball · approach 3", "headers": ["Row k", "Prefix (column k)", "Candidates", "Pick"],
         "rows": [["0", "\"\"", "all five", "ball"], ["1", "a", "area", "area"], ["2", "le", "lead", "lead"], ["3", "lad", "lady", "lady → square ✓"]], "hit": 3, "mono": True},
 "side": [["Scan words", "n per step", "O(L²)", "Very few words"],
          ["Prefix map", "O(1) lookup", "O(n·L²)", "Simplest fast version"],
          ["Trie with ids", "O(L) lookup", "O(n·L)", "Default answer"]],
 "trigger": "Backtracking where each step needs <b>all words with a given prefix</b> → trie (or prefix map) storing word lists per prefix.",
 "edges": "L = 1 → every word is a square · the same word may appear in several rows · no square → [].",
 "related": "#212 Word Search II · #208 Implement Trie (Prefix Tree) · #422 Valid Word Square",
 "recall": "Row k's prefix = column k so far; look up words with that prefix (trie node ids); add, recurse, remove.",
}

PALINDROME_PAIRS = {
 "id": "palindrome-pairs", "lc": 336, "title": "Palindrome Pairs", "diff": "Hard",
 "tags": ["Trie", "Hash map", "Palindromes"], "tech": "Split each word: palindrome part + reversed partner",
 "problem": ["Return all pairs of distinct indices (i, j) where <code>words[i] + words[j]</code> is a palindrome.",
             "Split words[i] into left + right. If right is a palindrome and some word equals reverse(left), then words[i] + that word reads left · right · reverse(left), a palindrome. Mirror it for the other order. Trying all L + 1 splits per word avoids comparing every pair."],
 "bullets": ["1 ≤ words.length ≤ 5000; word length ≤ 300; lowercase; unique.", "The empty string may appear."],
 "example": "[abcd, dcba, lls, s, sssll] → [[0,1], [1,0], [3,2], [2,4]]\n[a, \"\"] → [[0,1], [1,0]]",
 "example_note": "s + lls = slls; lls + sssll = llssssll.",
 "approaches": [
  {"title": "Check every ordered pair", "time": "O(n² · L)", "space": "O(L)",
   "intuition": "join each ordered pair and test whether it reads the same backwards.",
   "steps": ["For i ≠ j: palindrome(words[i] + words[j]) → record."],
   "note": "2.5 · 10⁷ pairs × 600 letters: too slow.",
   "code": """func palindromePairs(_ words: [String]) -> [[Int]] {
    let w = words.map { Array($0.utf8) }
    func isPal(_ s: [UInt8]) -> Bool {
        s.elementsEqual(s.reversed())
    }
    var out: [[Int]] = []
    for i in w.indices {
        for j in w.indices where i != j && isPal(w[i] + w[j]) {
            out.append([i, j])
        }
    }
    return out
}"""},
  {"title": "Trie of reversed words with palindrome lists", "time": "O(n · L²)", "space": "O(26 · nodes)",
   "intuition": "walk words[i] forward down a trie of reversed words. A reversed word ending early pairs if the rest of words[i] is a palindrome. If words[i] runs out first, every longer word whose unread part is a palindrome pairs; each node keeps that list.",
   "steps": ["Insert words reversed; at each depth, if the unread start of the word is a palindrome, add its index to <code>palRest</code>.",
             "For words[i]: while walking, if a word ends here and the rest of words[i] is a palindrome → (i, id).",
             "After the walk, every j in the final node's palRest → (i, j)."],
   "note": "The trie version of the same split idea.",
   "code": """func palindromePairs(_ words: [String]) -> [[Int]] {
    final class Node {
        var next = [Node?](repeating: nil, count: 26)
        var id = -1               // a reversed word ends here
        var palRest: [Int] = []   // words whose rest is a palindrome
    }
    let w = words.map { $0.utf8.map { Int($0) - 97 } }
    func isPal(_ s: [Int], _ lo: Int, _ hi: Int) -> Bool {
        var lo = lo, hi = hi
        while lo < hi {
            if s[lo] != s[hi] { return false }
            lo += 1; hi -= 1
        }
        return true
    }
    let root = Node()
    for (i, s) in w.enumerated() {      // insert s reversed
        var node = root
        for k in stride(from: s.count - 1, through: 0, by: -1) {
            if isPal(s, 0, k) { node.palRest.append(i) }
            if node.next[s[k]] == nil { node.next[s[k]] = Node() }
            node = node.next[s[k]]!
        }
        node.id = i
        node.palRest.append(i)
    }
    var out: [[Int]] = []
    for (i, s) in w.enumerated() {
        var node: Node? = root, k = 0
        while let cur = node, k < s.count {
            if cur.id >= 0, cur.id != i,
               isPal(s, k, s.count - 1) {  // shorter partner
                out.append([i, cur.id])
            }
            node = cur.next[s[k]]; k += 1
        }
        guard let end = node else { continue }
        for j in end.palRest where j != i { out.append([i, j]) }
    }
    return out
}"""},
  {"title": "Hash map of reversed words, try every split", "time": "O(n · L²)", "space": "O(n · L)",
   "intuition": "store reverse(word) → index. For each split left | right of words[i]: right palindrome and left reversed is a word → (i, j); left palindrome and right reversed is a word → (j, i).",
   "steps": ["<code>index[reversed(word)] = i</code>.", "For k = 0…len: left = s[..&lt;k], right = s[k...].",
             "Case 1 for every k; case 2 only for k &gt; 0, so the empty split isn't counted twice."],
   "note": "Same complexity as the trie, far less code.",
   "why": "<b>Why skip k = 0 in case 2?</b> Case 2 at k = 0 finds the same pair that the partner word finds through case 1 at k = len.",
   "code": """func palindromePairs(_ words: [String]) -> [[Int]] {
    let w = words.map { Array($0.utf8) }
    var index: [[UInt8]: Int] = [:]
    for (i, s) in w.enumerated() { index[Array(s.reversed())] = i }
    func isPal(_ s: ArraySlice<UInt8>) -> Bool {
        s.elementsEqual(s.reversed())
    }
    var out: [[Int]] = []
    for (i, s) in w.enumerated() {
        for k in 0...s.count {
            let left = s[..<k], right = s[k...]
            // s + t: t == reverse(left), right is a palindrome
            if isPal(right), let j = index[Array(left)], j != i {
                out.append([i, j])
            }
            // t + s: t == reverse(right), left is a palindrome
            if k > 0, isPal(left), let j = index[Array(right)],
               j != i {
                out.append([j, i])
            }
        }
    }
    return out
}"""},
 ],
 "dry": {"intro": "word \"lls\" (i = 2), index has reversed words · approach 3", "headers": ["k", "left | right", "Case 1", "Case 2"],
         "rows": [["0", "\"\" | lls", "lls not a palindrome", "skipped (k = 0)"], ["1", "l | ls", "ls no", "l pal; reverse(ls) = sl? no"],
                  ["2", "ll | s", "s pal; reverse(ll) = ll? no", "ll pal; word \"s\" reversed = s → (3, 2) ✓"], ["3", "lls | \"\"", "\"\" pal; reverse(lls) = sll? no", "lls not a palindrome"]], "hit": 2, "mono": True},
 "side": [["All pairs", "O(n²·L)", "O(L)", "Tiny lists"],
          ["Reversed trie", "O(n·L²)", "O(26·nodes)", "Trie practice"],
          ["Map + splits", "O(n·L²)", "O(n·L)", "Default answer"]],
 "trigger": "Pairs whose <b>concatenation is a palindrome</b> → split each word into a palindrome part and a part whose reverse must exist.",
 "edges": "Empty string pairs with every palindrome, both orders · a word with its own reverse in the list → both orders · avoid duplicates at the empty split.",
 "related": "#5 Longest Palindromic Substring · #214 Shortest Palindrome · #1 Two Sum",
 "recall": "index[rev(w)] = i; for each split: right pal & left in index → (i, j); k &gt; 0, left pal & right in index → (j, i).",
}

TOPIC = {
 "num": "18", "name": "Tries", "slug": "tries",
 "lead": "A trie stores words letter by letter down a tree, so words with a shared beginning share a path. Every node is a prefix and a flag marks where whole words end. Prefix queries then cost the length of the prefix, not the number of words. The same idea works on bits (for XOR) and on reversed words (for suffixes).",
 "subtopics": [
  {"name": "Trie Implementation", "spot": "insert words, then ask whether a word or any word with a prefix exists.",
   "move": "a node with 26 children and an end flag; insert creates missing nodes, find walks and returns nil at the first missing letter.",
   "template": "final class Node {\n    var next = [Node?](repeating: nil, count: 26)\n    var isEnd = false\n}\nvar node = root\nfor b in word.utf8 {\n    let i = Int(b) - 97\n    if node.next[i] == nil { node.next[i] = Node() }\n    node = node.next[i]!\n}\nnode.isEnd = true",
   "ids": ["implement-trie"]},
  {"name": "Prefix and Search", "spot": "wildcard search, suggestions for each typed prefix, or words whose every prefix is a word.",
   "move": "walk the trie; branch on wildcards, keep small answers on nodes, or only pass through word ends.",
   "template": "func dfs(_ node: Node, _ k: Int) -> Bool {\n    if k == p.count { return node.isEnd }\n    if p[k] == dot {             // any child\n        return node.next.contains {\n            $0.map { dfs($0, k + 1) } ?? false\n        }\n    }\n    guard let nxt = node.next[idx(p[k])] else {\n        return false\n    }\n    return dfs(nxt, k + 1)\n}",
   "ids": ["add-and-search-words", "search-suggestions-system", "longest-word-in-dictionary"]},
  {"name": "Trie String Operations", "spot": "shortest root of each word, paths inside other paths, shared prefixes between two lists, or near matches.",
   "move": "insert one side, walk the other; stop at the first end, the first break, or when an edit budget runs out.",
   "template": "var node = root, len = 0\nfor b in word.utf8 {\n    guard let nxt = node.next[Int(b) - 97] else { break }\n    node = nxt; len += 1\n    if node.isEnd { break }      // shortest root\n}\n// len = matched prefix length",
   "ids": ["replace-words", "remove-sub-folders", "length-of-longest-common-prefix", "words-within-two-edits"]},
  {"name": "Trie + Bits", "spot": "maximise the XOR of two numbers, or of a number with a set.",
   "move": "a binary trie on bits from high to low; walk the opposite bit whenever that child exists.",
   "template": "var node = root, got = 0\nfor bit in stride(from: 30, through: 0, by: -1) {\n    let b = (x >> bit) & 1\n    if let opp = node.kid[1 - b] {\n        got |= 1 << bit; node = opp\n    } else {\n        node = node.kid[b]!\n    }\n}",
   "ids": ["maximum-xor-of-two-numbers"]},
  {"name": "Hard Trie", "spot": "many words at once against a grid, a stream, each other, or a backtracking search.",
   "move": "let the trie guide the search: follow children, record word ends, prune used branches, reverse words for suffixes.",
   "template": "func dfs(_ r: Int, _ c: Int, _ parent: Node) {\n    let ch = b[r][c]\n    guard let node = parent.next[ch] else { return }\n    if let w = node.word { found.append(w); node.word = nil }\n    b[r][c] = \"#\"\n    for (nr, nc) in neighbours(r, c) { dfs(nr, nc, node) }\n    b[r][c] = ch\n}",
   "ids": ["word-search-ii", "stream-of-characters", "concatenated-words", "word-squares", "palindrome-pairs"]},
 ],
}

_ALL = [IMPLEMENT_TRIE, ADD_SEARCH, SEARCH_SUGGESTIONS, LONGEST_WORD, REPLACE_WORDS, REMOVE_SUBFOLDERS,
        LONGEST_COMMON_PREFIX_INTS, TWO_EDITS, MAX_XOR, WORD_SEARCH_II, STREAM_CHECKER, CONCATENATED_WORDS,
        WORD_SQUARES, PALINDROME_PAIRS]
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
