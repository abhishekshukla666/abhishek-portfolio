---
{
 "title": "Cyclic Sort",
 "lc": null,
 "difficulty": "Medium",
 "tags": [
  "Index placement",
  "Values 1…n",
  "In place",
  "O(n)"
 ],
 "chapter": "Sorting",
 "chapterNum": "03",
 "chapterSlug": "sorting",
 "hue": "blue",
 "subtopic": "Sorting algorithms (primer)",
 "weight": 7,
 "technique": "Send each value home",
 "description": "When the values are exactly 1…n (or 0…n − 1), value v belongs at index v − 1. Keep swapping the current value to its home until the right value arrives.",
 "problem": [
  "When the values are exactly <b>1…n</b> (or 0…n − 1), value v belongs at index <b>v − 1</b>. Keep swapping the current value to its home until the right value arrives.",
  "Like hotel guests holding room numbers: keep sending whoever is in room i to their own room until room i's guest shows up."
 ],
 "constraints": [
  "O(n) time, O(1) space: values are used as addresses, not compared.",
  "Only works when values map to indices.",
  "The engine behind missing-number and duplicate problems."
 ],
 "example": "Input:  [3, 1, 5, 4, 2]\nOutput: [1, 2, 3, 4, 5]",
 "exampleNote": "Every value ends at index value − 1.",
 "approachCount": 1,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Heap Sort",
  "url": "/notes/dsa/sorting/heap-sort/"
 },
 "next": {
  "title": "Tim Sort",
  "url": "/notes/dsa/sorting/tim-sort/"
 }
}
---

## Implementation {#approaches}

{{< approach n="1" kind="Implementation" hue="blue" title="Swap each value home" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> at index i, if the value isn't home, swap it home; the value that comes back gets the same treatment. Move on only when index i is settled.</p>

<ol><li><code>home = a[i] - 1</code>.</li><li><code>a[i] != a[home]</code> → swap.</li><li>Else → <code>i += 1</code>.</li></ol>

```swift
func cyclicSort(_ a: inout [Int]) {
    var i = 0
    while i < a.count {
        let home = a[i] - 1
        if a[i] != a[home] {
            a.swapAt(i, home)  // send a[i] to its room
        } else {
            i += 1             // home, or a duplicate
        }
    }
}
```

<p class="dsa-note">Each swap seats one value for good: at most n − 1 swaps, plus n steps of i.</p><p class="dsa-why"><b>Why compare values, not <code>i != home</code>?</b> With duplicates the home slot can already hold an equal value; comparing indices would swap the two copies forever.</p>
{{< /approach >}}

## Variants {#variants}

<div class="card dsa-variant"><h3 class="t-h3">Values 0…n − 1</h3><p>Value v lives at index v: use <code>home = a[i]</code>. #268 Missing Number is this with one value out of range.</p></div>


<div class="card dsa-variant"><h3 class="t-h3">Find what's missing or repeated</h3><p>Skip values outside 1…n during placement, then scan: index i holding the wrong value means i + 1 is missing and <code>a[i]</code> is a duplicate.</p></div>

```swift
for i in a.indices where a[i] != i + 1 {
    // i + 1 is missing; a[i] is a duplicate
}
```


<div class="card dsa-variant"><h3 class="t-h3">First Missing Positive</h3><p>Arrays #10 is this loop plus a range check <code>1 ≤ a[i] ≤ n</code>, because the input can hold anything.</p></div>


## Dry run {#dry-run}

<p class="t-mono">a = <code>[3, 1, 5, 4, 2]</code> · green = value at its home index</p>

<p class="dsa-tbl dsa-legend"><span class="c set">&nbsp;</span> At home index</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>a[i]</th><th>home</th><th>Action</th><th>Array after</th></tr></thead><tbody><tr><td>0</td><td class=mono>3</td><td class=mono>2</td><td class=mono>swapAt(0, 2)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">5</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">2</span><i class="r"></i></span></span></td></tr><tr><td>0</td><td class=mono>5</td><td class=mono>4</td><td class=mono>swapAt(0, 4)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c ">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c ">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span></span></td></tr><tr><td>0</td><td class=mono>2</td><td class=mono>1</td><td class=mono>swapAt(0, 1)</td><td class=mono><span class="mini tight"><span class="cell"><i class="w"></i><span class="c set">1</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">2</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">3</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">4</span><i class="r"></i></span><span class="cell"><i class="w"></i><span class="c set">5</span><i class="r"></i></span></span></td></tr><tr class="hit"><td>0 … 4</td><td class=mono>—</td><td class=mono>—</td><td class=mono>all home → i += 1 each</td><td class=mono>done ✓</td></tr></tbody></table></div>

<p class="dsa-note">Three swaps fixed all five values; i never moved until index 0 was settled.</p>

## Complexity {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable</th><th>In place</th></tr></thead><tbody><tr><td>O(n)</td><td>O(n)</td><td>O(n)</td><td>O(1)</td><td>—</td><td>Yes</td></tr></tbody></table></div>

<p class="dsa-note">At most n − 1 swaps (each places a value for good) plus n increments of i. Beats the O(n log n) comparison-sort limit because it doesn't compare.</p>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Values in <b>1…n or 0…n − 1</b> and the question asks for a <b>missing</b>, <b>duplicate</b> or <b>misplaced</b> number in O(n) time and O(1) space.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Values outside the range crash on <code>a[home]</code>: skip them in variants · duplicates need the value comparison · 0-based ranges use <code>home = a[i]</code>.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/cyclic-sort/missing-number/">#268 Missing Number</a> · <a href="/notes/dsa/cyclic-sort/find-all-numbers-disappeared-in-an-array/">#448 Find All Numbers Disappeared</a> · #442 Find All Duplicates · <a href="/notes/dsa/cyclic-sort/find-the-duplicate-number/">#287 Find the Duplicate Number</a> · <a href="/notes/dsa/cyclic-sort/first-missing-positive/">#41 First Missing Positive</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>home = a[i] − 1. If a[i] != a[home], swap; otherwise i += 1. Then scan for the index holding the wrong value. O(n), O(1).</p></div></div>
