---
{
 "title": "Count Binary Substrings",
 "lc": 696,
 "difficulty": "Easy",
 "tags": [
  "Runs",
  "Adjacent groups"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Traversal and counting",
 "weight": 7,
 "technique": "min of adjacent run lengths",
 "description": "Count the substrings that have equal numbers of 0s and 1s, with all the 0s together and all the 1s together (like \"0011\" or \"10\"). Repeats at different pos",
 "problem": [
  "Count the substrings that have <b>equal numbers of 0s and 1s</b>, with all the 0s together and all the 1s together (like \"0011\" or \"10\"). Repeats at different positions count separately.",
  "Like pairing up two teams that stand next to each other in a line: two neighbouring groups of 3 and 5 can form 3 balanced pairs across their boundary."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; only '0' and '1'."
 ],
 "example": "Input:  \"00110011\" → 6\n  0011, 01, 1100, 10, 0011, 01\nInput:  \"10101\"    → 4",
 "exampleNote": "\"00110011\" as a whole doesn't count: the 0s aren't together.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Missing Ranges",
  "url": "/notes/dsa/arrays-and-strings-basics/missing-ranges/"
 },
 "next": {
  "title": "Number of Zero-Filled Subarrays",
  "url": "/notes/dsa/arrays-and-strings-basics/number-of-zero-filled-subarrays/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="One candidate per start" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> from each start i, the only possible substring is: the rest of i's run, then the same number of the other digit right after.</p>

<ol><li>first = length of the run from i.</li><li>Count up to <code>first</code> opposite digits after it.</li><li>Equal → one more substring.</li></ol>

```swift
func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var count = 0
    for i in a.indices {
        var first = 0, second = 0, j = i
        while j < a.count && a[j] == a[i] { first += 1; j += 1 }
        while j < a.count && a[j] != a[i] && second < first {
            second += 1; j += 1
        }
        if second == first { count += 1 }
    }
    return count
}
```

<p class="dsa-note">A long run is rescanned from every position inside it.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Run lengths, then pair neighbours" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> collapse the string into run lengths: "00110011" → [2, 2, 2, 2]. Two neighbouring runs of lengths x and y give exactly min(x, y) valid substrings.</p>

<ol><li>Build the run lengths.</li><li>Sum min(groups[i − 1], groups[i]).</li></ol>

```swift
func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var groups = [1]
    for i in a.indices.dropFirst() {
        if a[i] == a[i - 1] { groups[groups.count - 1] += 1 }
        else { groups.append(1) }
    }
    return zip(groups, groups.dropFirst())
        .reduce(0) { $0 + min($1.0, $1.1) }
}
```

<p class="dsa-note">Makes the counting rule visible.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Only the last two runs" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> the sum only ever needs the previous run and the current run. When the digit changes, add min(prev, cur) and shift.</p>

<ol><li>Same digit → cur += 1.</li><li>Change → total += min(prev, cur); prev = cur; cur = 1.</li><li>Add the last pair at the end.</li></ol>

```swift
func countBinarySubstrings(_ s: String) -> Int {
    let a = Array(s.utf8)
    var prev = 0, cur = 1, total = 0
    for i in a.indices.dropFirst() {
        if a[i] == a[i - 1] {
            cur += 1
        } else {
            total += min(prev, cur)  // across the last boundary
            prev = cur
            cur = 1
        }
    }
    return total + min(prev, cur)
}
```

<p class="dsa-note">Constant space.</p><p class="dsa-why"><b>Why min(x, y)?</b> Around a boundary between runs of x and y, a valid substring takes k from each side for k = 1 … min(x, y). Every valid substring straddles exactly one boundary, so nothing is counted twice.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"00110011"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Digit</th><th>Change?</th><th>prev</th><th>cur</th><th>total</th></tr></thead><tbody><tr><td>1</td><td>0</td><td>no</td><td>0</td><td>2</td><td>0</td></tr><tr><td>2</td><td>1</td><td>yes, + min(0, 2)</td><td>2</td><td>1</td><td>0</td></tr><tr><td>4</td><td>0</td><td>yes, + min(2, 2)</td><td>2</td><td>1</td><td>2</td></tr><tr><td>6</td><td>1</td><td>yes, + min(2, 2)</td><td>2</td><td>1</td><td>4</td></tr><tr class="hit"><td>end</td><td>—</td><td>+ min(2, 2)</td><td>2</td><td>2</td><td>6 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Rows where only cur grows (i = 3, 5, 7) are left out.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>One candidate per start</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Run lengths</td><td>O(n)</td><td>O(n)</td><td>Shows the rule</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last two runs</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Count substrings defined by <b>runs</b> of equal characters → compress into run lengths; neighbouring runs combine.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A single run ("0000") → 0 · alternating digits → n − 1 · n = 1 → 0.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1759 Count Number of Homogenous Substrings · #1869 Longer Contiguous Segments of Ones than Zeros · #2414 Length of the Longest Alphabetical Continuous Substring</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Track prev and cur run lengths; at each digit change add min(prev, cur); add the final min at the end. O(n), O(1).</p></div></div>
