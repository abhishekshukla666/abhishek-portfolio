---
{
 "title": "Asteroid Collision",
 "lc": 735,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Simulation"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 10,
 "technique": "A left-mover fights right-movers on top",
 "description": "Asteroids move along a line: positive = right, negative = left, size = |value|. When two meet, the smaller explodes; equal sizes both explode. Return the s",
 "problem": [
  "Asteroids move along a line: positive = right, negative = left, size = |value|. When two meet, the smaller explodes; equal sizes both explode. Return the state after all collisions.",
  "Only a left-mover arriving after right-movers can collide. It fights the right-movers on top of the stack one by one."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; values non-zero, |value| ≤ 1000."
 ],
 "example": "[5, 10, -5]   → [5, 10]\n[8, -8]       → []\n[10, 2, -5]   → [10]\n[-2, -1, 1, 2] → [-2, -1, 1, 2]",
 "exampleNote": "Two left-movers followed by right-movers never meet.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Removing Stars From a String",
  "url": "/notes/dsa/stacks/removing-stars-from-a-string/"
 },
 "next": {
  "title": "Simplify Path",
  "url": "/notes/dsa/stacks/simplify-path/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Resolve adjacent collisions one by one" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> find a right-mover directly followed by a left-mover, resolve it, then step back one place, since the survivor may hit its left neighbour.</p>

<ol><li>a[i] &gt; 0 and a[i + 1] &lt; 0 → remove the loser(s).</li><li>i = max(i − 1, 0).</li><li>Else i += 1.</li></ol>

```swift
func asteroidCollision(_ asteroids: [Int]) -> [Int] {
    var a = asteroids, i = 0
    while i + 1 < a.count {
        if a[i] > 0 && a[i + 1] < 0 {
            let l = a[i], r = -a[i + 1]
            if l == r { a.removeSubrange(i...(i + 1)) }
            else if l > r { a.remove(at: i + 1) }
            else { a.remove(at: i) }
            i = max(i - 1, 0)  // survivor may hit its left side
        } else {
            i += 1
        }
    }
    return a
}
```

<p class="dsa-note">Removing from an array shifts elements each time.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of survivors" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds asteroids that are safe so far. A left-mover keeps destroying smaller right-movers on top until it dies, ties, or meets nothing that moves right.</p>

<ol><li>a &lt; 0 and top &gt; 0: top smaller → pop and continue; equal → pop, a dies; bigger → a dies.</li><li>If a survives, push it.</li></ol>

```swift
func asteroidCollision(_ asteroids: [Int]) -> [Int] {
    var stack: [Int] = []
    for a in asteroids {
        var alive = true
        while alive, a < 0, let top = stack.last, top > 0 {
            if top < -a {
                stack.removeLast()  // top explodes; keep going
            } else {
                if top == -a { stack.removeLast() }
                alive = false
            }
        }
        if alive { stack.append(a) }
    }
    return stack
}
```

<p class="dsa-note">Each asteroid is pushed and popped at most once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[10, 2, -5]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>a</th><th>Fight</th><th>Stack</th></tr></thead><tbody><tr><td>10</td><td></td><td>10</td></tr><tr><td>2</td><td></td><td>10 2</td></tr><tr><td>−5</td><td>2 &lt; 5 → 2 explodes</td><td>10</td></tr><tr class="hit"><td>−5</td><td>10 &gt; 5 → −5 explodes</td><td>10 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Adjacent pairs</td><td>O(n²)</td><td>O(n)</td><td>Literal simulation</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Incoming items that <b>fight the most recent ones</b> until they lose → stack with a while loop.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All same direction · equal sizes · one big left-mover clearing everything.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2211 Count Collisions on a Road · <a href="/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/">#1047 Remove All Adjacent Duplicates In String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>While a &lt; 0 and top &gt; 0: smaller top pops; equal pops and a dies; bigger kills a. Push survivors.</p></div></div>
