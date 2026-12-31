---
{
 "title": "Backtracking",
 "layout": "dsa-chapter",
 "chapterNum": "15",
 "hue": "purple",
 "lead": "Backtracking explores a tree of choices: <b>choose</b>, <b>recurse</b>, <b>undo</b>. Subsets record at every node; combinations stop at a size or sum; permutations pick any unused element; grid searches mark a cell while it's on the path. The speed comes from <b>pruning</b>: break when sorted values overshoot, skip duplicate choices at the same depth, and stop branches that can't finish. In Swift, nested <code>func</code>s capture <code>result</code> and <code>path</code> without passing them around.",
 "subtopics": [
  {
   "name": "Recursion basics",
   "id": "recursion-basics",
   "count": 1
  },
  {
   "name": "Subsets and combinations",
   "id": "subsets-and-combinations",
   "count": 6
  },
  {
   "name": "Permutations",
   "id": "permutations",
   "count": 3
  },
  {
   "name": "Partitioning and grid search",
   "id": "partitioning-and-grid-search",
   "count": 4
  },
  {
   "name": "Hard backtracking",
   "id": "hard-backtracking",
   "count": 5
  }
 ],
 "count": 19,
 "description": "Backtracking explores a tree of choices: choose, recurse, undo. Subsets record at every node; combinations stop at a size or sum; permutations pick any unu",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Recursion basics" id="recursion-basics" ids="pow-x-n" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a problem that shrinks to a smaller copy of itself.</p></div><div><span class="t-label">Core move</span><p>solve the smaller copy once, combine, and stop at a base case. Halving the input gives O(log n).</p></div></div>

```swift {title="Template"}
func f(_ n: Int) -> T {
    if n == 0 { return base }
    let half = f(n / 2)  // once!
    return combine(half, n)
}
```
{{< /pattern >}}

{{< pattern n="2" name="Subsets and combinations" id="subsets-and-combinations" ids="subsets,subsets-ii,combinations,combination-sum,combination-sum-ii,combination-sum-iii" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>choose some elements, order doesn't matter: all subsets, k of n, or a target sum.</p></div><div><span class="t-label">Core move</span><p>loop from a start index so each set is built in one order; recurse with i + 1 (or i to allow reuse); sort to break early and skip duplicates.</p></div></div>

```swift {title="Template"}
func bt(_ start: Int) {
    result.append(path)  // or check goal
    for i in start..<n {
        if i > start && a[i] == a[i - 1] {
            continue  // duplicate choice
        }
        path.append(a[i])
        bt(i + 1)
        path.removeLast()
    }
}
```
{{< /pattern >}}

{{< pattern n="3" name="Permutations" id="permutations" ids="permutations,permutations-ii,letter-combinations-of-a-phone-number" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>every ordering, or one choice from each of several groups.</p></div><div><span class="t-label">Core move</span><p>at each position try every unused element (a used array, or swap into place); for groups, loop over the current group's options.</p></div></div>

```swift {title="Template"}
func bt() {
    if path.count == n {
        result.append(path); return
    }
    for i in 0..<n where !used[i] {
        used[i] = true; path.append(a[i])
        bt()
        path.removeLast(); used[i] = false
    }
}
```
{{< /pattern >}}

{{< pattern n="4" name="Partitioning and grid search" id="partitioning-and-grid-search" ids="generate-parentheses,palindrome-partitioning,restore-ip-addresses,word-search" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>cut a string into valid pieces, build a valid string, or trace a path in a grid.</p></div><div><span class="t-label">Core move</span><p>try every next cut (or next cell) that keeps the partial answer valid; in a grid, mark the cell before recursing and unmark after.</p></div></div>

```swift {title="Template"}
func dfs(_ r: Int, _ c: Int, _ i: Int)
    -> Bool {
    if i == word.count { return true }
    guard inBounds, b[r][c] == word[i]
    else { return false }
    b[r][c] = "#"  // mark
    defer { b[r][c] = word[i] }
    return dfs(r + 1, c, i + 1) || …
}
```
{{< /pattern >}}

{{< pattern n="5" name="Hard backtracking" id="hard-backtracking" ids="n-queens,sudoku-solver,remove-invalid-parentheses,unique-paths-iii,special-binary-string" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>large search spaces with strong rules: queens, sudoku, minimal edits, covering every cell.</p></div><div><span class="t-label">Core move</span><p>keep the constraints in O(1)-checkable form (sets, bitmasks, counters) so each step is cheap, and prune as early as possible.</p></div></div>

```swift {title="Template"}
func place(_ r: Int) {
    if r == n { record(); return }
    for c in 0..<n where free(r, c) {
        take(r, c)      // sets / bits
        place(r + 1)
        release(r, c)
    }
}
```
{{< /pattern >}}
