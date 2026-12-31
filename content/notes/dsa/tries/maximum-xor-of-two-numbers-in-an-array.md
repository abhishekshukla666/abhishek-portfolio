---
{
 "title": "Maximum XOR of Two Numbers in an Array",
 "lc": 421,
 "difficulty": "Medium",
 "tags": [
  "Binary trie",
  "Bits",
  "Greedy"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie + bits",
 "weight": 9,
 "technique": "Go the opposite bit whenever you can",
 "description": "Return the maximum nums[i] XOR nums[j] over all pairs.",
 "problem": [
  "Return the maximum <code>nums[i] XOR nums[j]</code> over all pairs.",
  "XOR is large when high bits differ. Store the numbers bit by bit, highest first, in a binary trie. For each x, walk down choosing the opposite bit whenever that branch exists: each choice fixes one more bit of the answer, from the top down."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁵; 0 ≤ nums[i] &lt; 2³¹."
 ],
 "example": "[3, 10, 5, 25, 2, 8] → 28\n[14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70] → 127",
 "exampleNote": "5 XOR 25 = 00101 ^ 11001 = 11100 = 28.",
 "approachCount": 3,
 "best": {
  "time": "O(31 · n)",
  "space": "O(31 · n) nodes"
 },
 "prev": {
  "title": "Words Within Two Edits of Dictionary",
  "url": "/notes/dsa/tries/words-within-two-edits-of-dictionary/"
 },
 "next": {
  "title": "Word Search II",
  "url": "/notes/dsa/tries/word-search-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try every pair" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> XOR all pairs and keep the largest.</p>

<ol><li>Two loops; <code>best = max(best, a ^ b)</code>.</li></ol>

```swift
func findMaximumXOR(_ nums: [Int]) -> Int {
    var best = 0
    for i in nums.indices {
        for j in i..<nums.count {
            best = max(best, nums[i] ^ nums[j])
        }
    }
    return best
}
```

<p class="dsa-note">4 · 10¹⁰ pairs at the limit.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Grow the answer bit by bit with a prefix set" time="O(31 · n)" space="O(n)" >}}
<p><b>Idea.</b> decide the answer from the top bit down. To test whether this bit can be 1, look for two prefixes p, q with p ^ q == candidate, i.e. q == p ^ candidate.</p>

<ol><li>mask keeps the top bits seen so far.</li><li>seen = all <code>x &amp; mask</code>.</li><li>candidate = best with this bit set; if some p has <code>p ^ candidate</code> in seen, keep it.</li></ol>

```swift
func findMaximumXOR(_ nums: [Int]) -> Int {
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
}
```

<p class="dsa-note">Same idea as two-sum, done on prefixes.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Binary trie, greedy opposite bit" time="O(31 · n)" space="O(31 · n) nodes" >}}
<p><b>Idea.</b> insert every number as 31 bits. For each x, walk from the top: if the child with the opposite bit exists, take it and set that bit of the result; otherwise follow the same bit.</p>

<ol><li>Insert all numbers, bits 30 down to 0.</li><li>For each x: opposite child exists → bit is 1 in the XOR, go there; else go the same way.</li><li>Track the largest result.</li></ol>

```swift
func findMaximumXOR(_ nums: [Int]) -> Int {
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
}
```

<p class="dsa-note">Each walk always succeeds: every node has at least one child.</p><p class="dsa-why"><b>Why is greedy right?</b> A 1 at a higher bit beats all lower bits together (2ᵏ &gt; 2ᵏ − 1), so taking the opposite branch whenever possible is never wrong.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">trie holds [3, 10, 5, 25, 2, 8] · query x = 5 (00101) · approach 3, low 5 bits</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Bit</th><th>x bit</th><th>Opposite exists?</th><th>XOR so far</th></tr></thead><tbody><tr><td>4</td><td class=mono>0</td><td class=mono>1 yes (25)</td><td class=mono>10000</td></tr><tr><td>3</td><td class=mono>0</td><td class=mono>1 yes (25 = 11…)</td><td class=mono>11000</td></tr><tr><td>2</td><td class=mono>1</td><td class=mono>0 yes (25 = 110…)</td><td class=mono>11100</td></tr><tr><td>1</td><td class=mono>0</td><td class=mono>1 no (25 = 1100…)</td><td class=mono>11100</td></tr><tr class="hit"><td>0</td><td class=mono>1</td><td class=mono>0 no (25 = 11001)</td><td class=mono>11100 = 28 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>All pairs</td><td>O(n²)</td><td>O(1)</td><td>Never at this size</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix set</td><td>O(31·n)</td><td>O(n)</td><td>No tree code</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary trie</td><td>O(31·n)</td><td>O(31·n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Maximise <b>XOR</b> of a pair (or of x with a set) → binary trie on bits, high to low, always try the opposite bit.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>One element → 0 · all equal → 0 · values up to 2³¹ − 1 need bits 30 to 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1707 Maximum XOR With an Element From Array · #1938 Maximum Genetic Difference Query · <a href="/notes/dsa/bit-manipulation/single-number/">#136 Single Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Insert 31-bit paths; for each x take the opposite bit when that child exists, set that bit of the result.</p></div></div>
