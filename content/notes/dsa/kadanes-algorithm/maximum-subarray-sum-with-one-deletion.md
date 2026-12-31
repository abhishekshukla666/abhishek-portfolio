---
{
 "title": "Maximum Subarray Sum with One Deletion",
 "lc": 1186,
 "difficulty": "Medium",
 "tags": [
  "Kadane variant",
  "Two-state DP"
 ],
 "chapter": "Kadane's Algorithm",
 "chapterNum": "07",
 "chapterSlug": "kadanes-algorithm",
 "hue": "teal",
 "subtopic": "Kadane variants",
 "weight": 8,
 "technique": "keep / deleted-one states",
 "description": "Choose a non-empty subarray and optionally delete at most one element from it; the result must stay non-empty. Return the largest possible sum.",
 "problem": [
  "Choose a non-empty subarray and optionally delete <b>at most one</b> element from it; the result must stay non-empty. Return the largest possible sum.",
  "Like Kadane with one \"skip\" token: track the best run ending here without using the token, and the best run ending here having used it."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; −10⁴ ≤ arr[i] ≤ 10⁴."
 ],
 "example": "[1, -2, 0, 3]   → 4   (delete −2)\n[1, -2, -2, 3]  → 3\n[-1, -1, -1, -1] → -1",
 "exampleNote": "You can't delete the only element of a subarray.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Longest Turbulent Subarray",
  "url": "/notes/dsa/kadanes-algorithm/longest-turbulent-subarray/"
 },
 "next": {
  "title": "Maximum Absolute Sum of Any Subarray",
  "url": "/notes/dsa/kadanes-algorithm/maximum-absolute-sum-of-any-subarray/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Try deleting each element, run Kadane" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> Kadane with no deletion, then Kadane once per possible deletion.</p>

<ol><li>best = Kadane(arr).</li><li>For each k: Kadane(arr without k).</li></ol>

```swift
func maximumSum(_ arr: [Int]) -> Int {
    func kadane(_ a: [Int]) -> Int {
        var cur = a[0], best = a[0]
        for x in a.dropFirst() { cur = max(x, cur + x); best = max(best, cur) }
        return best
    }
    var best = kadane(arr)
    for k in arr.indices where arr.count > 1 {
        var rest = arr
        rest.remove(at: k)
        best = max(best, kadane(rest))
    }
    return best
}
```

<p class="dsa-note">n Kadane passes.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Best ending before + best starting after" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> deleting index i joins the best run ending at i − 1 with the best run starting at i + 1. Precompute both with Kadane from each side.</p>

<ol><li>endHere[i] (left to right Kadane).</li><li>startHere[i] (right to left).</li><li>best = max(max(endHere), endHere[i − 1] + startHere[i + 1]).</li></ol>

```swift
func maximumSum(_ arr: [Int]) -> Int {
    let n = arr.count
    var endHere = arr, startHere = arr
    for i in stride(from: 1, to: n, by: 1) {
        endHere[i] = max(arr[i], endHere[i - 1] + arr[i])
    }
    for i in stride(from: n - 2, through: 0, by: -1) {
        startHere[i] = max(arr[i], startHere[i + 1] + arr[i])
    }
    var best = endHere.max()!  // no deletion
    for i in stride(from: 1, to: n - 1, by: 1) {
        best = max(best, endHere[i - 1] + startHere[i + 1])
    }
    return best
}
```

<p class="dsa-note">Clear and linear.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Two-state Kadane" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> keep = best sum ending here with no deletion; deleted = best ending here with one deletion used. deleted either deletes x (takes the old keep) or extends an earlier deletion with x.</p>

<ol><li>deleted = max(deleted + x, keep_old).</li><li>keep = max(x, keep + x).</li><li>best = max(best, keep, deleted).</li></ol>

```swift
func maximumSum(_ arr: [Int]) -> Int {
    var keep = arr[0]        // no deletion yet
    var deleted = Int.min / 2  // one deletion used
    var best = arr[0]
    for x in arr.dropFirst() {
        deleted = max(deleted + x, keep)  // extend, or delete x
        keep = max(x, keep + x)
        best = max(best, keep, deleted)
    }
    return best
}
```

<p class="dsa-note">Update deleted before keep: it needs the old keep.</p><p class="dsa-why"><b>Why Int.min / 2?</b> deleted is impossible at index 0 (deleting the only element leaves nothing). Half of Int.min means "very small" and adding x can't overflow.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">arr = <code>[1, -2, 0, 3]</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>x</th><th>deleted</th><th>keep</th><th>best</th></tr></thead><tbody><tr><td>1</td><td class=mono>impossible</td><td class=mono>1</td><td class=mono>1</td></tr><tr><td>−2</td><td class=mono>max(−∞, 1) = 1 (delete −2)</td><td class=mono>−1</td><td class=mono>1</td></tr><tr><td>0</td><td class=mono>max(1 + 0, −1) = 1</td><td class=mono>0</td><td class=mono>1</td></tr><tr class="hit"><td>3</td><td class=mono>max(1 + 3, 0) = 4</td><td class=mono>3</td><td class=mono>4 ✓</td></tr></tbody></table></div>

<p class="dsa-note">[1, 0, 3] after deleting −2.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete each + Kadane</td><td>O(n²)</td><td>O(n)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>End / start arrays</td><td>O(n)</td><td>O(n)</td><td>Clear</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two-state Kadane</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Kadane plus <b>one allowed exception</b> → two states: not used yet / used.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All negative → max element · deleting the only element isn't allowed · no deletion needed.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/kadanes-algorithm/maximum-subarray/">#53 Maximum Subarray</a> · #487 Max Consecutive Ones II · <a href="/notes/dsa/kadanes-algorithm/maximum-absolute-sum-of-any-subarray/">#1749 Maximum Absolute Sum of Any Subarray</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>deleted = max(deleted + x, keep); keep = max(x, keep + x); best = max(best, keep, deleted). O(n).</p></div></div>
