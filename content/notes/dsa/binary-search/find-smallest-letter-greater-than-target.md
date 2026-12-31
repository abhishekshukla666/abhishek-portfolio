---
{
 "title": "Find Smallest Letter Greater Than Target",
 "lc": 744,
 "difficulty": "Easy",
 "tags": [
  "Upper bound",
  "Wrap around"
 ],
 "chapter": "Binary Search",
 "chapterNum": "08",
 "chapterSlug": "binary-search",
 "hue": "teal",
 "subtopic": "Standard binary search",
 "weight": 6,
 "technique": "First letter > target, else wrap",
 "description": "letters is sorted (with repeats) and has at least two different letters. Return the smallest letter strictly greater than target; if none, wrap around to l",
 "problem": [
  "<code>letters</code> is sorted (with repeats) and has at least two different letters. Return the smallest letter strictly greater than <code>target</code>; if none, wrap around to letters[0].",
  "Like finding the next train after a given time on a circular daily timetable: the first one later today, or else the first one tomorrow."
 ],
 "constraints": [
  "2 ≤ n ≤ 10⁴; lowercase letters, sorted."
 ],
 "example": "[\"c\", \"f\", \"j\"], \"a\" → \"c\"\n[\"c\", \"f\", \"j\"], \"c\" → \"f\"\n[\"x\", \"x\", \"y\", \"y\"], \"z\" → \"x\"",
 "exampleNote": "Strictly greater: \"c\" doesn't count for target \"c\".",
 "approachCount": 2,
 "best": {
  "time": "O(log n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Guess Number Higher or Lower",
  "url": "/notes/dsa/binary-search/guess-number-higher-or-lower/"
 },
 "next": {
  "title": "Find First and Last Position of Element in Sorted Array",
  "url": "/notes/dsa/binary-search/find-first-and-last-position-of-element-in-sorted-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Linear scan" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> first letter &gt; target, else the first letter.</p>

<ol><li>first(where: &gt; target) ?? letters[0].</li></ol>

```swift
func nextGreatestLetter(_ letters: [Character],
                        _ target: Character) -> Character {
    letters.first { $0 > target } ?? letters[0]
}
```

<p class="dsa-note">One line, but linear.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Upper bound, then wrap" time="O(log n)" space="O(1)" >}}
<p><b>Idea.</b> find the first index with letters[i] &gt; target (an upper bound). If it's n, wrap to 0 with % n.</p>

<ol><li>letters[mid] ≤ target → lo = mid + 1; else hi = mid.</li><li>Return letters[lo % n].</li></ol>

```swift
func nextGreatestLetter(_ letters: [Character],
                        _ target: Character) -> Character {
    var lo = 0, hi = letters.count
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if letters[mid] <= target { lo = mid + 1 } else { hi = mid }
    }
    return letters[lo % letters.count]  // n wraps to 0
}
```

<p class="dsa-note">Upper bound is lower bound with ≤ instead of &lt;.</p><p class="dsa-why"><b>Lower vs upper bound:</b> lower bound = first index with value ≥ x (condition <code>&lt; x</code> moves lo); upper bound = first index with value &gt; x (condition <code>≤ x</code> moves lo). Upper − lower = number of copies of x.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">letters = [c, f, j] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>target</th><th>Probes (lo, hi, mid → letter)</th><th>lo</th><th>Answer</th></tr></thead><tbody><tr><td>c</td><td>(0, 3, 1 → f) → hi = 1; (0, 1, 0 → c) → lo = 1</td><td>1</td><td>f</td></tr><tr class="hit"><td>j</td><td>(0, 3, 1 → f) → lo = 2; (2, 3, 2 → j) → lo = 3</td><td>3</td><td>3 % 3 = 0 → c ✓</td></tr></tbody></table></div>

<p class="dsa-note">lo = n means "nothing greater": wrap to the first letter.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Linear</td><td>O(n)</td><td>O(1)</td><td>Tiny input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Upper bound + wrap</td><td>O(log n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Smallest element <b>strictly greater</b> than x" → upper bound; circular → wrap with % n.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Target beyond the last letter (wrap) · repeated letters · target before the first letter.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-search/search-insert-position/">#35 Search Insert Position</a> · <a href="/notes/dsa/binary-search/find-first-and-last-position-of-element-in-sorted-array/">#34 Find First and Last Position</a> · #2300 Successful Pairs of Spells and Potions</p></div><div class="tk hue-green"><span class="num">In one line</span><p>lo = 0, hi = n; letters[mid] ≤ target ? lo = mid + 1 : hi = mid. Return letters[lo % n].</p></div></div>
