---
{
 "title": "Longest Substring with At Most K Distinct Characters",
 "lc": 340,
 "difficulty": "Medium",
 "tags": [
  "Variable window",
  "Counts map"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Variable size (longest window)",
 "weight": 13,
 "technique": "Shrink while > k keys",
 "description": "Return the length of the longest substring with at most k distinct characters.",
 "problem": [
  "Return the length of the longest substring with <b>at most k distinct characters</b>.",
  "The general form of #159 and #904: the window keeps a count of each character and gives back from the left whenever a (k + 1)-th kind shows up."
 ],
 "constraints": [
  "1 ≤ n ≤ 5 × 10⁴; 0 ≤ k ≤ 50.",
  "LeetCode Premium."
 ],
 "example": "\"eceba\", k = 2 → 3   (\"ece\")\n\"aa\",    k = 1 → 2\n\"abc\",   k = 0 → 0",
 "exampleNote": "k = 0 allows nothing.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(k)"
 },
 "prev": {
  "title": "Longest Substring with At Most Two Distinct Characters",
  "url": "/notes/dsa/sliding-window/longest-substring-with-at-most-two-distinct-characters/"
 },
 "next": {
  "title": "Frequency of the Most Frequent Element",
  "url": "/notes/dsa/sliding-window/frequency-of-the-most-frequent-element/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start" time="O(n²)" space="O(k)" >}}
<p><b>Idea.</b> from each start, extend while at most k distinct characters are present.</p>

<ol><li>Set per start; stop at k + 1 distinct.</li></ol>

```swift
func lengthOfLongestSubstringKDistinct(_ s: String,
                                        _ k: Int) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            seen.insert(a[j])
            if seen.count > k { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">Quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Counts map, shrink while over k" time="O(n)" space="O(k)" >}}
<p><b>Idea.</b> the window holds counts per character; the number of keys is the number of distinct characters. Over k → drop from the left until a key disappears.</p>

<ol><li>counts[c] += 1.</li><li>While counts.count &gt; k: drop a[l], delete zero keys.</li><li>Record r − l + 1.</li></ol>

```swift
func lengthOfLongestSubstringKDistinct(_ s: String,
                                        _ k: Int) -> Int {
    let a = Array(s.utf8)
    var counts: [UInt8: Int] = [:]
    var l = 0, best = 0
    for r in a.indices {
        counts[a[r], default: 0] += 1
        while counts.count > k {
            counts[a[l]]! -= 1
            if counts[a[l]] == 0 { counts[a[l]] = nil }
            l += 1
        }
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Each character enters and leaves once.</p><p class="dsa-why"><b>Follow-up (a stream too long to store):</b> keep each character's last index instead of counts. On overflow, evict the stalest character; an ordered map makes that O(1).</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"eceba"</code>, k = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>c</th><th>counts</th><th>l</th><th>Window</th><th>best</th></tr></thead><tbody><tr><td>0–2</td><td class=mono>e c e</td><td class=mono>e: 2, c: 1</td><td class=mono>0</td><td class=mono>ece</td><td class=mono>3</td></tr><tr><td>3</td><td class=mono>b</td><td class=mono>e: 1, b: 1</td><td class=mono>2</td><td class=mono>eb</td><td class=mono>3</td></tr><tr class="hit"><td>4</td><td class=mono>a</td><td class=mono>b: 1, a: 1</td><td class=mono>3</td><td class=mono>ba</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">At r = 3, dropping e (one of two) and then c empties c's key.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Every start</td><td>O(n²)</td><td>O(k)</td><td>Opening answer</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Counts, shrink</td><td>O(n)</td><td>O(k)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"At most k distinct" in the longest window → counts map; <b>number of keys</b> = distinct count.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = 0 → 0 · k ≥ distinct letters → n · delete zero-count keys.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-with-at-most-two-distinct-characters/">#159 … At Most Two Distinct Characters</a> · <a href="/notes/dsa/sliding-window/fruit-into-baskets/">#904 Fruit Into Baskets</a> · <a href="/notes/dsa/sliding-window/subarrays-with-k-different-integers/">#992 Subarrays with K Different Integers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>counts[a[r]]++; while counts.count > k: counts[a[l]]−−, delete at 0, l++; best = max. O(n).</p></div></div>
