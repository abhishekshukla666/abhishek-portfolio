---
{
 "title": "Number of Good Ways to Split a String",
 "lc": 1525,
 "difficulty": "Medium",
 "tags": [
  "Prefix / suffix",
  "Distinct counts"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 16,
 "technique": "Distinct counts left vs right",
 "description": "Split s into a non-empty left and right part. The split is good if both parts have the same number of distinct letters. How many good splits are there?",
 "problem": [
  "Split <code>s</code> into a non-empty left and right part. The split is <b>good</b> if both parts have the same number of <b>distinct</b> letters. How many good splits are there?",
  "Like dividing a bag of sweets into two piles so that both piles have the same number of flavours."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; lowercase letters."
 ],
 "example": "Input:  \"aacaba\" → 2\nInput:  \"abcd\"   → 1",
 "exampleNote": "\"aac | aba\" and \"aaca | ba\" both have 2 distinct letters on each side.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Minimum Deletions to Make Character Frequencies Unique",
  "url": "/notes/dsa/hashing-and-frequency-counting/minimum-deletions-to-make-character-frequencies-unique/"
 },
 "next": {
  "title": "Isomorphic Strings",
  "url": "/notes/dsa/hashing-and-frequency-counting/isomorphic-strings/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Count distinct letters for every split" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> for each split point, build Sets of both sides and compare their sizes.</p>

<ol><li>For each i: <code>Set(left).count == Set(right).count</code>.</li></ol>

```swift
func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8)
    var good = 0
    for i in 1..<max(a.count, 1) {
        if Set(a[..<i]).count == Set(a[i...]).count { good += 1 }
    }
    return good
}
```

<p class="dsa-note">Rebuilds both Sets every time.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Prefix and suffix distinct arrays" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> precompute distinct counts for every prefix (left to right) and every suffix (right to left); compare at each split.</p>

<ol><li><code>left[i]</code> = distinct in a[0…i].</li><li><code>right[i]</code> = distinct in a[i…].</li><li>Count <code>left[i - 1] == right[i]</code>.</li></ol>

```swift
func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8), n = a.count
    var left = [Int](repeating: 0, count: n)
    var right = [Int](repeating: 0, count: n)
    var seen = Set<UInt8>()
    for i in 0..<n { seen.insert(a[i]); left[i] = seen.count }
    seen.removeAll()
    for i in stride(from: n - 1, through: 0, by: -1) {
        seen.insert(a[i]); right[i] = seen.count
    }
    var good = 0
    for i in 1..<max(n, 1) where left[i - 1] == right[i] { good += 1 }
    return good
}
```

<p class="dsa-note">Two extra arrays of size n.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Move letters from right to left" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> start with every letter counted on the right. Move letters one at a time to the left, updating both distinct counts as you go.</p>

<ol><li>Count all letters on the right; <code>distinctRight</code>.</li><li>Move a letter: new on the left → distinctLeft += 1.</li><li>Its right count hits 0 → distinctRight −= 1; compare.</li></ol>

```swift
func numSplits(_ s: String) -> Int {
    let a = Array(s.utf8)
    var right = [Int](repeating: 0, count: 26)
    var left = [Bool](repeating: false, count: 26)
    for c in a { right[Int(c) - 97] += 1 }
    var dRight = right.filter { $0 > 0 }.count, dLeft = 0
    var good = 0
    for c in a.dropLast() {
        let k = Int(c) - 97
        if !left[k] { left[k] = true; dLeft += 1 }
        right[k] -= 1
        if right[k] == 0 { dRight -= 1 }
        if dLeft == dRight { good += 1 }
    }
    return good
}
```

<p class="dsa-note">Two 26-slot arrays, one pass.</p><p class="dsa-why"><b>Swift trap:</b> <code>1..&lt;a.count</code> crashes when a.count is 0 (an invalid range); versions 1 and 2 guard with <code>max(n, 1)</code>. Version 3 sidesteps it with <code>dropLast()</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"aacaba"</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Split</th><th>Left</th><th>Right</th><th>Distinct left</th><th>Distinct right</th><th>Good?</th></tr></thead><tbody><tr><td>1</td><td>a</td><td>acaba</td><td>1</td><td>3</td><td>no</td></tr><tr><td>2</td><td>aa</td><td>caba</td><td>1</td><td>3</td><td>no</td></tr><tr><td>3</td><td>aac</td><td>aba</td><td>2</td><td>2</td><td>yes</td></tr><tr><td>4</td><td>aaca</td><td>ba</td><td>2</td><td>2</td><td>yes</td></tr><tr class="hit"><td>5</td><td>aacab</td><td>a</td><td>3</td><td>1</td><td>no → 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Distinct left only grows and distinct right only shrinks.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Rebuild Sets</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Prefix + suffix arrays</td><td>O(n)</td><td>O(n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Move right → left</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compare a property of <b>prefix vs suffix</b> at every split → precompute both, or keep running counts while moving items from one side to the other.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 0 splits · all letters equal → every split is good · all distinct → only the middle split can be good.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2559 Count Vowel Strings in Ranges · #1422 Maximum Score After Splitting a String · #2270 Number of Ways to Split Array</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count everything on the right; move letters left one by one, updating distinct counts on both sides; count equal splits. O(n).</p></div></div>
