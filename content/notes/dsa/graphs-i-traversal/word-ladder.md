---
{
 "title": "Word Ladder",
 "lc": 127,
 "difficulty": "Hard",
 "tags": [
  "BFS",
  "Bidirectional BFS"
 ],
 "chapter": "Graphs I: Traversal",
 "chapterNum": "23",
 "chapterSlug": "graphs-i-traversal",
 "hue": "amber",
 "subtopic": "BFS shortest path (unweighted)",
 "weight": 21,
 "technique": "Words are nodes; one-letter changes are edges",
 "description": "Return the number of words in the shortest transformation sequence from beginWord to endWord, changing one letter at a time, with every word after the firs",
 "problem": [
  "Return the number of words in the shortest transformation sequence from beginWord to endWord, changing one letter at a time, with every word after the first taken from wordList. Return 0 if none exists.",
  "An unweighted shortest path over words. Comparing every pair of words costs n² · L; generating the 25 · L single-letter edits of a word and looking them up in a set is much cheaper. Searching from both ends meets in the middle."
 ],
 "constraints": [
  "1 ≤ L ≤ 10; up to 5000 words; lowercase; beginWord ≠ endWord."
 ],
 "example": "hit → cog\nwordList = [hot, dot, dog,\n            lot, log, cog] → 5\nwithout \"cog\" → 0",
 "exampleNote": "hit → hot → dot → dog → cog.",
 "approachCount": 3,
 "best": {
  "time": "O(n · L² · 26)",
  "space": "O(n · L)"
 },
 "prev": {
  "title": "Snakes and Ladders",
  "url": "/notes/dsa/graphs-i-traversal/snakes-and-ladders/"
 },
 "next": {
  "title": "Bus Routes",
  "url": "/notes/dsa/graphs-i-traversal/bus-routes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="BFS comparing against every word" time="O(n² · L)" space="O(n)" >}}
<p><b>Idea.</b> from each word, every unused list word that differs in one position is a neighbour.</p>

<ol><li>Queue beginWord; level = 1.</li><li>Pop; equals endWord → level.</li><li>Unused words at distance 1 → mark, queue.</li></ol>

```swift
func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    let words = wordList.map { Array($0) }, goal = Array(endWord)
    var used = [Bool](repeating: false, count: words.count)
    var q = [Array(beginWord)], head = 0, level = 1
    while head < q.count {
        for _ in head..<q.count {
            let w = q[head]; head += 1
            if w == goal { return level }
            for (i, x) in words.enumerated() where !used[i] {
                if zip(w, x).filter({ $0 != $1 }).count == 1 {
                    used[i] = true; q.append(x)
                }
            }
        }
        level += 1
    }
    return 0
}
```

<p class="dsa-note">Too slow for 5000 words of length 10.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="BFS generating one-letter edits" time="O(n · L² · 26)" space="O(n · L)" >}}
<p><b>Idea.</b> for each word, try all 26 letters at each position; any result still in the unvisited set is a neighbour. Removing it marks it visited.</p>

<ol><li>left = Set(wordList); endWord missing → 0.</li><li>Level BFS; edits(w) found in left → remove, queue.</li><li>Popping endWord → level.</li></ol>

```swift
func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    var left = Set(wordList)  // not yet visited
    guard left.contains(endWord) else { return 0 }
    var q = [beginWord], head = 0, level = 1
    while head < q.count {
        for _ in head..<q.count {
            let w = q[head]; head += 1
            if w == endWord { return level }
            for s in edits(w) where left.remove(s) != nil {
                q.append(s)
            }
        }
        level += 1
    }
    return 0
}

func edits(_ w: String) -> [String] {  // every one-letter change
    var chars = Array(w.utf8), out: [String] = []
    for i in chars.indices {
        let original = chars[i]
        for x in UInt8(ascii: "a")...UInt8(ascii: "z")
        where x != original {
            chars[i] = x
            out.append(String(decoding: chars, as: UTF8.self))
        }
        chars[i] = original
    }
    return out
}
```

<p class="dsa-note">Building each edit costs O(L), hence L².</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Bidirectional BFS" time="O(n · L² · 26)" space="O(n · L)" >}}
<p><b>Idea.</b> grow a frontier from each end, always expanding the smaller. An edit that lands in the opposite frontier connects the two halves.</p>

<ol><li>front = {begin}, back = {end}; remove both from left.</li><li>Expand the smaller; edit in back → level + 1.</li><li>Else edits in left → next frontier.</li></ol>

```swift
func ladderLength(_ beginWord: String, _ endWord: String,
                  _ wordList: [String]) -> Int {
    var left = Set(wordList)
    guard left.remove(endWord) != nil else { return 0 }
    left.remove(beginWord)
    var front: Set = [beginWord], back: Set = [endWord], level = 1
    while !front.isEmpty && !back.isEmpty {
        if front.count > back.count { (front, back) = (back, front) }
        var next = Set<String>()
        for w in front {
            for s in edits(w) {
                if back.contains(s) { return level + 1 }  // met
                if left.remove(s) != nil { next.insert(s) }
            }
        }
        front = next; level += 1
    }
    return 0
}
```

<p class="dsa-note">Each frontier only grows to about half the depth.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>level</th><th>Expand</th><th>Other side</th><th>Result</th></tr></thead><tbody><tr><td>1</td><td>{hit}</td><td>{cog}</td><td>next {hot}</td></tr><tr><td>2</td><td>{hot}</td><td>{cog}</td><td>next {dot, lot}</td></tr><tr><td>3</td><td>{cog} (smaller)</td><td>{dot, lot}</td><td>next {dog, log}</td></tr><tr class="hit"><td>4</td><td>{dog, log}</td><td>{dot, lot}</td><td>dog → dot met → 5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Compare all pairs</td><td>O(n² · L)</td><td>O(n)</td><td>Small lists</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Generate edits</td><td>O(n · 26L²)</td><td>O(nL)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bidirectional</td><td>O(n · 26L²)</td><td>O(nL)</td><td>Fastest in practice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest chain of one-edit changes through a dictionary → <b>BFS on generated edits</b>, bidirectional for speed.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>endWord not in the list → 0 · beginWord in the list · no path.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#126 Word Ladder II · <a href="/notes/dsa/graphs-i-traversal/minimum-genetic-mutation/">#433 Minimum Genetic Mutation</a> · <a href="/notes/dsa/graphs-i-traversal/open-the-lock/">#752 Open the Lock</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>set of unvisited words; BFS levels over 26·L edits; bidirectional: expand the smaller.</p></div></div>
