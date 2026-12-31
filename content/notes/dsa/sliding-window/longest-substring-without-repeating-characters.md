---
{
 "title": "Longest Substring Without Repeating Characters",
 "lc": 3,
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
 "weight": 8,
 "technique": "Jump left past the repeat",
 "description": "Return the length of the longest substring of s with no repeated characters.",
 "problem": [
  "Return the length of the longest substring of <code>s</code> with <b>no repeated characters</b>.",
  "Like a queue where no two people may share a name: when a duplicate joins, everyone up to and including the earlier one with that name leaves."
 ],
 "constraints": [
  "0 ≤ n ≤ 5 × 10⁴; letters, digits, symbols and spaces (ASCII)."
 ],
 "example": "\"abcabcbb\" → 3   (\"abc\")\n\"bbbbb\"    → 1\n\"pwwkew\"   → 3   (\"wke\")",
 "exampleNote": "Substring, not subsequence: \"pwke\" doesn't count.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Substring with Concatenation of All Words",
  "url": "/notes/dsa/sliding-window/substring-with-concatenation-of-all-words/"
 },
 "next": {
  "title": "Longest Repeating Character Replacement",
  "url": "/notes/dsa/sliding-window/longest-repeating-character-replacement/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Grow from every start with a Set" time="O(n · a)" space="O(a)" >}}
<p><b>Idea.</b> from each start, extend until a character repeats. a is the alphabet size (at most 128), which caps each run.</p>

<ol><li>New Set for each start.</li><li>Extend while insert succeeds.</li><li>Record the length.</li></ol>

```swift
func lengthOfLongestSubstring(_ s: String) -> Int {
    let a = Array(s.utf8)
    var best = 0
    for i in a.indices {
        var seen = Set<UInt8>()
        for j in i..<a.count {
            if !seen.insert(a[j]).inserted { break }
            best = max(best, j - i + 1)
        }
    }
    return best
}
```

<p class="dsa-note">Rescans overlapping windows.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Shrink with a Set" time="O(n)" space="O(a)" >}}
<p><b>Idea.</b> keep the window's characters in a Set. When a[r] is already inside, remove from the left until it isn't.</p>

<ol><li>While a[r] in the Set: remove a[l], l += 1.</li><li>Insert a[r]; record r − l + 1.</li></ol>

```swift
func lengthOfLongestSubstring(_ s: String) -> Int {
    let a = Array(s.utf8)
    var seen = Set<UInt8>(), l = 0, best = 0
    for r in a.indices {
        while seen.contains(a[r]) {
            seen.remove(a[l])
            l += 1
        }
        seen.insert(a[r])
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Each character enters and leaves once: at most 2n steps.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Jump with last-seen indices" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> remember where each character was last seen. On a repeat inside the window, move l straight to one past that position instead of stepping.</p>

<ol><li>last[c] ≥ l → l = last[c] + 1.</li><li>last[c] = r; record r − l + 1.</li></ol>

```swift
func lengthOfLongestSubstring(_ s: String) -> Int {
    var last = [Int](repeating: -1, count: 128)  // ASCII
    var l = 0, best = 0
    for (r, c) in s.utf8.enumerated() {
        if last[Int(c)] >= l { l = last[Int(c)] + 1 }  // jump
        last[Int(c)] = r
        best = max(best, r - l + 1)
    }
    return best
}
```

<p class="dsa-note">Exactly one step per character; 128 Ints of memory.</p><p class="dsa-why"><b>Why check last[c] ≥ l?</b> An old position to the left of the window doesn't matter; jumping back to it would move l backwards and grow an invalid window.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s = <code>"abcabcbb"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>c</th><th>l after</th><th>Window</th><th>best</th></tr></thead><tbody><tr><td>0–2</td><td class=mono>a, b, c</td><td class=mono>0</td><td class=mono>abc</td><td class=mono>3</td></tr><tr><td>3</td><td class=mono>a</td><td class=mono>1 (jump)</td><td class=mono>bca</td><td class=mono>3</td></tr><tr><td>4</td><td class=mono>b</td><td class=mono>2</td><td class=mono>cab</td><td class=mono>3</td></tr><tr><td>5</td><td class=mono>c</td><td class=mono>3</td><td class=mono>abc</td><td class=mono>3</td></tr><tr><td>6</td><td class=mono>b</td><td class=mono>5</td><td class=mono>cb</td><td class=mono>3</td></tr><tr class="hit"><td>7</td><td class=mono>b</td><td class=mono>7</td><td class=mono>b</td><td class=mono>3 ✓</td></tr></tbody></table></div>

<p class="dsa-note">l only moves forward, and in jumps.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Grow from each start</td><td>O(n · a)</td><td>O(a)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Shrink with Set</td><td>O(n)</td><td>O(a)</td><td>Generic template</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Last-index jump</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Longest window with <b>no repeats</b>" → variable window; on a repeat, jump l past its last position.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty string → 0 · spaces and symbols are characters · all equal → 1 · ignore stale last[c] &lt; l.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/longest-substring-with-at-most-two-distinct-characters/">#159 Longest Substring with At Most Two Distinct Characters</a> · <a href="/notes/dsa/sliding-window/longest-substring-with-at-most-k-distinct-characters/">#340 … At Most K Distinct</a> · <a href="/notes/dsa/sliding-window/subarrays-with-k-different-integers/">#992 Subarrays with K Different Integers</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>last[c] ≥ l → l = last[c] + 1; last[c] = r; best = max(best, r − l + 1). O(n).</p></div></div>
