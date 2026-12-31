---
{
 "title": "Maximum Score From Removing Substrings",
 "lc": 1717,
 "difficulty": "Medium",
 "tags": [
  "Greedy",
  "Stack",
  "Counting"
 ],
 "chapter": "Greedy",
 "chapterNum": "21",
 "chapterSlug": "greedy",
 "hue": "green",
 "subtopic": "Local choice",
 "weight": 13,
 "technique": "Remove the more valuable pair first",
 "description": "Removing \"ab\" from s scores x; removing \"ba\" scores y. Remove pairs in any order, any number of times. Return the highest total.",
 "problem": [
  "Removing \"ab\" from <code>s</code> scores x; removing \"ba\" scores y. Remove pairs in any order, any number of times. Return the highest total.",
  "Inside a run of a's and b's, every removal takes one a and one b, so the number of pairs is fixed by the counts. What can change is how many are the valuable kind. Removing all the valuable pairs first, then the cheap ones, gets the most of the valuable kind."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 1 ≤ x, y ≤ 10⁴; lowercase letters."
 ],
 "example": "s = \"cdbcbbaaabab\", x = 4, y = 5 → 19\ns = \"aabbaaxybbaabb\", x = 5, y = 4 → 20",
 "exampleNote": "First: three \"ba\" (15) then one \"ab\" (4).",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Maximum Matrix Sum",
  "url": "/notes/dsa/greedy/maximum-matrix-sum/"
 },
 "next": {
  "title": "Candy",
  "url": "/notes/dsa/greedy/candy/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Repeatedly find and remove the better pair" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> while the valuable pair occurs, remove it; then do the same with the other pair.</p>

<ol><li>Order the pairs by value.</li><li>For each: while <code>range(of:)</code> finds it, remove it and add its score.</li></ol>

```swift
func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    var s = s, score = 0
    let order = x >= y ? [("ab", x), ("ba", y)]
                       : [("ba", y), ("ab", x)]
    for (pair, gain) in order {
        while let r = s.range(of: pair) {
            s.removeSubrange(r)
            score += gain
        }
    }
    return score
}
```

<p class="dsa-note">Every search starts again from the beginning.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Two stack passes" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a stack removes a pair the moment its second letter arrives, including pairs that only meet after earlier removals. Run it for the valuable pair, then on what is left for the other.</p>

<ol><li>Pass 1: push letters; if the top + current is the valuable pair, pop and score.</li><li>Pass 2 on the leftover stack with the other pair.</li></ol>

```swift
func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    let a = UInt8(ascii: "a"), b = UInt8(ascii: "b")
    let (p, q) = x >= y ? (a, b) : (b, a)  // p then q pays more
    func remove(_ s: [UInt8], _ c1: UInt8, _ c2: UInt8,
                _ gain: Int) -> ([UInt8], Int) {
        var st: [UInt8] = [], score = 0
        for c in s {
            if c == c2, st.last == c1 { st.removeLast(); score += gain }
            else { st.append(c) }
        }
        return (st, score)
    }
    let (rest, first) = remove(Array(s.utf8), p, q, max(x, y))
    let (_, second) = remove(rest, q, p, min(x, y))
    return first + second
}
```

<p class="dsa-note">The standard bracket-matching shape.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Counting, no stack" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> within a segment of a's and b's, the stack only ever holds q's followed by p's. So keep two counts: unmatched p's and q's. A q with a p waiting forms a valuable pair; at the segment end, min(p, q) cheap pairs remain.</p>

<ol><li>p, q = letters of the valuable pair, in order.</li><li>p → cp += 1; q → pair with a waiting p (score hi) or cq += 1.</li><li>Any other letter, and the end: score += min(cp, cq) · lo; reset.</li></ol>

```swift
func maximumGain(_ s: String, _ x: Int, _ y: Int) -> Int {
    let a = UInt8(ascii: "a"), b = UInt8(ascii: "b")
    let (p, q) = x >= y ? (a, b) : (b, a)
    let hi = max(x, y), lo = min(x, y)
    var score = 0, cp = 0, cq = 0   // unmatched in this segment
    for c in s.utf8 {
        if c == p {
            cp += 1
        } else if c == q {
            if cp > 0 { cp -= 1; score += hi }  // valuable pair
            else { cq += 1 }
        } else {                    // segment ends
            score += min(cp, cq) * lo
            cp = 0; cq = 0
        }
    }
    return score + min(cp, cq) * lo
}
```

<p class="dsa-note">Other letters split the string into independent segments.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">segment "bbaaabab" of the first example, ba = 5 first · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>cp (b)</th><th>cq (a)</th><th>score</th></tr></thead><tbody><tr><td>b</td><td>1</td><td>0</td><td>0</td></tr><tr><td>b</td><td>2</td><td>0</td><td>0</td></tr><tr><td>a</td><td>1</td><td>0</td><td>5</td></tr><tr><td>a</td><td>0</td><td>0</td><td>10</td></tr><tr><td>a</td><td>0</td><td>1</td><td>10</td></tr><tr><td>b</td><td>1</td><td>1</td><td>10</td></tr><tr><td>a</td><td>0</td><td>1</td><td>15</td></tr><tr><td>b</td><td>1</td><td>1</td><td>15</td></tr><tr class="hit"><td>end</td><td>min = 1 → +4</td><td>—</td><td>19 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Find and remove</td><td>O(n²)</td><td>O(n)</td><td>Short strings</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Two stacks</td><td>O(n)</td><td>O(n)</td><td>Easy to trust</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counting</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Two removable pairs with <b>different values</b> made of the same two letters → greedily remove the valuable one first (stack or counts).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>x == y → order doesn't matter · no a or b → 0 · other letters reset the counts.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/">#1047 Remove All Adjacent Duplicates In String</a> · #2696 Minimum String Length After Removing Substrings · <a href="/notes/dsa/stacks/valid-parentheses/">#20 Valid Parentheses</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Valuable pair first: count waiting p's, pair each q; segment end adds min(cp, cq) · lo.</p></div></div>
