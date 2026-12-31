---
{
 "title": "Longest Substring with At Most Two Distinct Characters",
 "lc": 159,
 "difficulty": "Medium",
 "tags": [
  "Variable window",
  "Last index"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 12,
 "technique": "Evict the stalest character",
 "description": "Return the length of the longest substring with at most two distinct characters.",
 "problem": [
  "Return the length of the longest substring with <b>at most two distinct characters</b>.",
  "Fruit Into Baskets with letters. This version keeps each character's last position, so the character to drop is the one seen least recently."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; English letters.",
  "LeetCode Premium."
 ],
 "example": "\"eceba\"    → 3   (\"ece\")\n\"ccaabbb\"  → 5   (\"aabbb\")",
 "exampleNote": "Same rule as #904, over characters.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Fruit Into Baskets",
  "url": "/notes/dsa/sliding-window/fruit-into-baskets/"
 },
 "next": {
  "title": "Longest Substring with At Most K Distinct Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(1)" >}}
<p><b>Idea.</b> extend from each start until a third character appears.</p>

<ol><li>Set per start; stop at 3 distinct.</li></ol>

```swift
func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            seen.insert(a[j])
            if seen.count > 2 { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Counts map, shrink above 2" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count characters in the window; while 3 are present, drop from the left.</p>

<ol><li>counts[c] += 1.</li><li>While 3 keys: drop a[l].</li><li>Record the length.</li></ol>

```swift
func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    let a = Array(s.utf8)
    var counts: [UInt8: Int] = [:]
    var l = 0, best = 0
    for r in a.indices {
        counts[a[r], default: 0] += 1
        while counts.count > 2 {
            counts[a[l]]! -= 1
            if counts[a[l]] == 0 { counts[a[l]] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Same code as Fruit Into Baskets.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Last positions, evict the stalest" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> store each character's last index. With a third character, the one whose last index is smallest must go, and l jumps to just after it.</p>

<ol><li>last[c] = r.</li><li>Three keys → remove the key with the smallest index; l = that + 1.</li><li>Record the length.</li></ol>

```swift
func lengthOfLongestSubstringTwoDistinct(_ s: String) -> Int {
    var last: [Character: Int] = [:]
    var l = 0, best = 0
    for (r, c) in s.enumerated() {
        last[c] = r
        if last.count > 2 {
            let (stale, at) = last.min { $0.value < $1.value }!
            last[stale] = nil
            l = at + 1  // jump past its last occurrence
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">l moves in one jump instead of a loop.</p><p class="dsa-why"><b>Generalising:</b> for at most k characters the min search costs O(k) per eviction; an ordered map (Java's LinkedHashMap) keeps it O(1).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"eceba"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>c</th><th>last</th><th>Evict</th><th>Window</th><th>best</th></tr></thead><tbody><tr><td>0–2</td><td class=mono>e c e</td><td class=mono>e: 2, c: 1</td><td class=mono>—</td><td class=mono>ece</td><td class=mono>3</td></tr><tr><td>3</td><td class=mono>b</td><td class=mono>e: 2, b: 3</td><td class=mono>c (at 1) → l = 2</td><td class=mono>eb</td><td class=mono>3</td></tr><tr class="hit"><td>4</td><td class=mono>a</td><td class=mono>b: 3, a: 4</td><td class=mono>e (at 2) → l = 3</td><td class=mono>ba</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">c is evicted, not e: e was seen more recently.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(1)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Counts map</td><td>O(n)</td><td>O(1)</td><td>Generic template</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Evict stalest</td><td>O(n)</td><td>O(1)</td><td>Jumping left edge</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest window with at most <b>2</b> (or k) distinct" → counts map, or last positions and evict the stalest.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n ≤ 2 → n · one letter · the evicted letter isn't always the leftmost one in the window.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/fruit-into-baskets/">#904 Fruit Into Baskets</a> · <a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 … At Most K Distinct Characters</a> · <a href="/notes/dsa/sliding-window/longest-substring-without-repeating-characters/">#3 Longest Substring Without Repeating Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>last[c] = r; if 3 keys, remove the one with the smallest index and set l = that + 1. O(n).</p></div></div>
