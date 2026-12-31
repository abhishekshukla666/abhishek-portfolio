---
{
 "title": "Minimum Deletions to Make Character Frequencies Unique",
 "lc": 1647,
 "difficulty": "Medium",
 "tags": [
  "Counting",
  "Greedy"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 15,
 "technique": "Lower clashing counts",
 "description": "Delete characters so that no two different letters have the same frequency. Return the minimum number of deletions. (A letter with frequency 0 doesn't coun",
 "problem": [
  "Delete characters so that no two <b>different letters</b> have the same frequency. Return the <b>minimum</b> number of deletions. (A letter with frequency 0 doesn't count.)",
  "Like a race where nobody may finish tied: anyone tied must drop to the next free place below, and dropping to zero means leaving the race."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; lowercase letters."
 ],
 "example": "Input:  \"aab\"      → 0\nInput:  \"aaabbbcc\" → 2\nInput:  \"ceabaacb\" → 2",
 "exampleNote": "\"aaabbbcc\": a = 3, b = 3, c = 2 → lower b to 2 and c to 1 (2 deletions).",
 "approachCount": 2,
 "best": {
  "time": "O(n + 26 log 26)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Determine if Two Strings Are Close",
  "url": "/notes/dsa/hashing-and-frequency-counting/determine-if-two-strings-are-close/"
 },
 "next": {
  "title": "Number of Good Ways to Split a String",
  "url": "/notes/dsa/hashing-and-frequency-counting/number-of-good-ways-to-split-a-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Greedy" hue="blue" title="Lower each count until it's unused" time="O(n + 26²)" space="O(1)" >}}
<p><b>Idea.</b> go through the letter counts; while a count is already taken, delete one more (lower it). Record the final count as taken.</p>

<ol><li>Count letters.</li><li>While <code>f &gt; 0</code> and f is taken: f −= 1, deletions += 1.</li><li>Mark f as taken.</li></ol>

```swift
func minDeletions(_ s: String) -> Int {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var used = Set<Int>(), deletions = 0
    for var f in count where f > 0 {
        while f > 0 && used.contains(f) {
            f -= 1
            deletions += 1
        }
        used.insert(f)
    }
    return deletions
}
```

<p class="dsa-note">At most 26 counts, each lowered at most n times in total.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Sort counts, cap at previous − 1" time="O(n + 26 log 26)" space="O(1)" >}}
<p><b>Idea.</b> sort the counts from high to low. Each count may be at most one less than the previous kept count (and not below 0). The difference is what you delete.</p>

<ol><li>Sort counts descending.</li><li><code>allowed = max(0, min(f, cap))</code>.</li><li>deletions += f − allowed; <code>cap = allowed - 1</code>.</li></ol>

```swift
func minDeletions(_ s: String) -> Int {
    var count = [Int](repeating: 0, count: 26)
    for c in s.utf8 { count[Int(c) - 97] += 1 }
    var cap = Int.max, deletions = 0
    for f in count.sorted(by: >) where f > 0 {
        let allowed = max(0, min(f, cap))
        deletions += f - allowed
        cap = allowed - 1  // next letter must be lower
    }
    return deletions
}
```

<p class="dsa-note">No Set; each count is handled once.</p><p class="dsa-why"><b>Why is greedy optimal?</b> Lowering a count to the highest free value deletes as little as possible for that letter, and leaves every lower value available for the letters after it. Processing big counts first means you never lower a big count when a small one could have moved instead.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"aaabbbcc"</code> · approach 2 (sorted counts: 3, 3, 2)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>f</th><th>cap</th><th>allowed</th><th>Deleted</th><th>Total</th></tr></thead><tbody><tr><td>3</td><td>∞</td><td>3</td><td>0</td><td>0</td></tr><tr><td>3</td><td>2</td><td>2</td><td>1</td><td>1</td></tr><tr class="hit"><td>2</td><td>1</td><td>1</td><td>1</td><td>2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Final frequencies 3, 2, 1 are all different.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Lower until unused</td><td>O(n + 26²)</td><td>O(1)</td><td>Easy to reason about</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + cap</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Make all counts distinct with minimum removals" → sort counts high to low and <b>cap each at the previous − 1</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Counts already unique → 0 · many letters with count 1 → all but one go to 0 · a letter lowered to 0 disappears and doesn't clash.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1846 Maximum Element After Decreasing and Rearranging · #945 Minimum Increment to Make Array Unique · <a href="/notes/dsa/sorting/sort-characters-by-frequency/">#451 Sort Characters by Frequency</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort counts descending; allowed = max(0, min(f, cap)); delete f − allowed; cap = allowed − 1. O(n).</p></div></div>
