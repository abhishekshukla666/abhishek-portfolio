---
{
 "title": "Find the Length of the Longest Common Prefix",
 "lc": 3043,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Hash set",
  "Digits"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie string operations",
 "weight": 7,
 "technique": "Store every prefix of the first array",
 "description": "For positive integers arr1 and arr2, find the longest common prefix of digits over all pairs (x from arr1, y from arr2). Return its length, or 0.",
 "problem": [
  "For positive integers <code>arr1</code> and <code>arr2</code>, find the longest common prefix of digits over all pairs (x from arr1, y from arr2). Return its length, or 0.",
  "Prefixes of a number are what remains after dropping digits from the right: 1234 → 123 → 12 → 1. Store all prefixes of arr1 in a set. For each y, drop digits until the rest is in the set."
 ],
 "constraints": [
  "1 ≤ arr1.length, arr2.length ≤ 5 · 10⁴.",
  "1 ≤ values ≤ 10⁸ (at most 9 digits)."
 ],
 "example": "arr1 = [1, 10, 100], arr2 = [1000] → 3\narr1 = [1, 2, 3], arr2 = [4, 4, 4] → 0",
 "exampleNote": "100 and 1000 share \"100\".",
 "approachCount": 3,
 "best": {
  "time": "O((n + m) · d)",
  "space": "O(n · d)"
 },
 "prev": {
  "title": "Remove Sub-Folders from the Filesystem",
  "url": "/notes/dsa/tries/remove-sub-folders-from-the-filesystem/"
 },
 "next": {
  "title": "Words Within Two Edits of Dictionary",
  "url": "/notes/dsa/tries/words-within-two-edits-of-dictionary/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Compare every pair" time="O(n · m · d)" space="O(d)" >}}
<p><b>Idea.</b> turn both numbers into digit strings and count matching leading digits.</p>

<ol><li>For every x, y: walk digits while equal.</li><li>Keep the maximum.</li></ol>

```swift
func longestCommonPrefix(_ arr1: [Int],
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
}
```

<p class="dsa-note">2.5 · 10⁹ pairs at the limit; too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Digit trie of arr1" time="O((n + m) · d)" space="O(10 · nodes)" >}}
<p><b>Idea.</b> insert the digits of every x into a 10-way trie. Walking y's digits, the depth reached is its longest prefix shared with some x.</p>

<ol><li>Insert each x digit by digit.</li><li>For each y: walk while the child exists; depth = shared length.</li><li>Keep the maximum.</li></ol>

```swift
func longestCommonPrefix(_ arr1: [Int],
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
}
```

<p class="dsa-note">The textbook trie version.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Set of numeric prefixes" time="O((n + m) · d)" space="O(n · d)" >}}
<p><b>Idea.</b> a number's prefixes are x, x / 10, x / 100, … Put them all in a set; for each y divide by 10 until it is in the set.</p>

<ol><li>For each x: insert x, x / 10, … (stop early if already there).</li><li>For each y: while y &gt; 0 and not in the set, y /= 10.</li><li>If y &gt; 0, its digit count is a candidate.</li></ol>

```swift
func longestCommonPrefix(_ arr1: [Int],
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
}
```

<p class="dsa-note">No strings while building; plain integer division.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">arr1 = [1, 10, 100], arr2 = [1000] · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Set / y</th><th>Result</th></tr></thead><tbody><tr><td>insert 1</td><td>{1}</td><td>—</td></tr><tr><td>insert 10</td><td>{1, 10}</td><td>stops at 1 (already in)</td></tr><tr><td>insert 100</td><td>{1, 10, 100}</td><td>stops at 10</td></tr><tr><td>y = 1000</td><td>not in set → 100</td><td>100 in set</td></tr><tr class="hit"><td>length of 100</td><td>3</td><td>best = 3 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n·m·d)</td><td>O(d)</td><td>Tiny arrays</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Digit trie</td><td>O((n+m)·d)</td><td>O(10·nodes)</td><td>Trie practice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Prefix set</td><td>O((n+m)·d)</td><td>O(n·d)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest shared <b>leading part</b> between any element of one set and any of another → store all prefixes of one side, look up the other.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No shared first digit → 0 · equal numbers → full length · prefixes stop early once already stored.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/arrays-and-strings-basics/longest-common-prefix/">#14 Longest Common Prefix</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/tries/maximum-xor-of-two-numbers-in-an-array/">#421 Maximum XOR of Two Numbers in an Array</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Insert x, x/10, … into a set; for y, divide by 10 until found; answer = digits of what's left.</p></div></div>
