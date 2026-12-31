---
{
 "title": "Happy Number",
 "lc": 202,
 "difficulty": "Easy",
 "tags": [
  "Cycle detection",
  "Floyd",
  "Math"
 ],
 "chapter": "Linked List",
 "chapterNum": "12",
 "chapterSlug": "linked-list",
 "hue": "teal",
 "subtopic": "Fast and slow pointers",
 "weight": 18,
 "technique": "Numbers form an implicit linked list",
 "description": "Replace n by the sum of the squares of its digits, repeatedly. n is happy if this reaches 1; otherwise it loops forever. Return whether n is happy.",
 "problem": [
  "Replace n by the sum of the squares of its digits, repeatedly. n is happy if this reaches 1; otherwise it loops forever. Return whether n is happy.",
  "Each number points to exactly one next number, like a linked list. Either the chain reaches 1 or it enters a cycle, so this is cycle detection."
 ],
 "constraints": [
  "1 ≤ n ≤ 2³¹ − 1.",
  "Values quickly drop below a few hundred, so the chain is short."
 ],
 "example": "19 → 82 → 68 → 100 → 1  → true\n 2 → 4 → 16 → 37 → 58 → 89\n   → 145 → 42 → 20 → 4 …  → false",
 "exampleNote": "Every unhappy number falls into the same cycle through 4.",
 "approachCount": 2,
 "best": {
  "time": "O(log n) per step",
  "space": "O(1)"
 },
 "prev": {
  "title": "Middle of the Linked List",
  "url": "/notes/dsa/linked-list/middle-of-the-linked-list/"
 },
 "next": {
  "title": "Linked List Cycle II",
  "url": "/notes/dsa/linked-list/linked-list-cycle-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set of seen numbers" time="O(log n) per step" space="O(steps)" >}}
<p><b>Idea.</b> keep stepping; if a number repeats, you're in a cycle that doesn't contain 1.</p>

<ol><li>While n ≠ 1 and n is new: remember it, step.</li><li>Return n == 1.</li></ol>

```swift
func isHappy(_ n: Int) -> Bool {
    func next(_ x: Int) -> Int {
        var x = x, s = 0
        while x > 0 { let d = x % 10; s += d * d; x /= 10 }
        return s
    }
    var n = n, seen = Set<Int>()
    while n != 1 && seen.insert(n).inserted { n = next(n) }
    return n == 1
}
```

<p class="dsa-note">The chain is short, so the set stays small.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Floyd's slow and fast" time="O(log n) per step" space="O(1)" >}}
<p><b>Idea.</b> treat next() as a .next pointer. slow takes one step, fast two. If there's a cycle they meet; if the chain reaches 1, fast gets there first (1 maps to itself).</p>

<ol><li>slow = n, fast = next(n).</li><li>While fast ≠ 1 and slow ≠ fast: step both.</li><li>Return fast == 1.</li></ol>

```swift
func isHappy(_ n: Int) -> Bool {
    func next(_ x: Int) -> Int {
        var x = x, s = 0
        while x > 0 { let d = x % 10; s += d * d; x /= 10 }
        return s
    }
    var slow = n, fast = next(n)
    while fast != 1 && slow != fast {
        slow = next(slow)
        fast = next(next(fast))
    }
    return fast == 1
}
```

<p class="dsa-note">Same answer with no memory: the classic cycle trick on an implicit list.</p><p class="dsa-why"><b>Why it can't grow forever:</b> a number with d digits maps to at most 81·d, which is smaller once d ≥ 4. So the chain stays bounded and must either reach 1 or repeat.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 19 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>slow</th><th>fast</th></tr></thead><tbody><tr><td>Start</td><td>19</td><td>82</td></tr><tr><td>1</td><td>82</td><td>100 (68 → 100)</td></tr><tr class="hit"><td>2</td><td>68</td><td>1 (1 → 1) → stop ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set</td><td>O(steps)</td><td>O(steps)</td><td>Most direct</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Floyd</td><td>O(steps)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>A function applied repeatedly that must end or loop → it's an <b>implicit linked list</b>: use a Set or Floyd.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 · n = 7 (happy) · large n shrinks fast.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#141 Linked List Cycle · <a href="/notes/dsa/linked-list/linked-list-cycle-ii/">#142 Linked List Cycle II</a> · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>slow = next(slow), fast = next(next(fast)) until fast == 1 or they meet; happy iff fast == 1.</p></div></div>
