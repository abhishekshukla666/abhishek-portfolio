---
{
 "title": "Longest Duplicate Substring",
 "lc": 1044,
 "difficulty": "Hard",
 "tags": [
  "Binary search",
  "Rabin–Karp",
  "Rolling hash"
 ],
 "chapter": "String Matching",
 "chapterNum": "35",
 "chapterSlug": "string-matching",
 "hue": "coral",
 "subtopic": "",
 "weight": 6,
 "technique": "Binary search the length; Rabin–Karp finds a repeat of that length",
 "description": "Return any longest substring of s that occurs at least twice (occurrences may overlap), or \"\".",
 "problem": [
  "Return any longest substring of s that occurs at least twice (occurrences may overlap), or \"\".",
  "If a duplicate of length L exists, one of length L − 1 does too (drop its last character), so the answer's length can be binary searched. For a fixed L, slide a rolling hash over all windows and look for two equal windows, comparing the actual characters when hashes match."
 ],
 "constraints": [
  "2 ≤ s.length ≤ 3 · 10⁴; lowercase letters."
 ],
 "example": "\"banana\" → \"ana\"\n\"abcd\" → \"\"",
 "exampleNote": "\"ana\" appears at 1 and 3 (overlapping).",
 "approachCount": 2,
 "best": {
  "time": "O(n log n) expected",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Happy Prefix",
  "url": "/notes/dsa/string-matching/longest-happy-prefix/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Longest length first, set of windows" time="O(n³)" space="O(n²)" >}}
<p><b>Idea.</b> for L from n − 1 down, put every window of length L in a set; the first repeat wins.</p>

<ol><li>For L = n − 1 … 1.</li><li>Window already in the set → return it.</li><li>Else "".</li></ol>

```swift
func longestDupSubstring(_ s: String) -> String {
    let c = Array(s), n = c.count
    for L in stride(from: n - 1, through: 1, by: -1) {
        var seen = Set<String>()
        for i in 0...(n - L) {
            let w = String(c[i..<i + L])
            if !seen.insert(w).inserted { return w }  // second copy
        }
    }
    return ""
}
```

<p class="dsa-note">Hopeless at n = 3 · 10⁴; good for checking.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search + Rabin–Karp" time="O(n log n) expected" space="O(n)" >}}
<p><b>Idea.</b> find(L) slides a hash over windows of length L, bucketing start indices by hash and comparing characters on a hash hit. Binary search keeps the largest L for which find succeeds.</p>

<ol><li>Rolling hash: h = h · B + c − c_old · B^L (mod p).</li><li>Bucket starts by hash; verify on a hit.</li><li>lo/hi binary search over L.</li></ol>

```swift
func longestDupSubstring(_ s: String) -> String {
    let c = s.utf8.map { Int($0) }, n = c.count
    let mod = 1_000_000_007, base = 131
    func find(_ L: Int) -> Int? {  // start of a repeated window
        var h = 0, top = 1, buckets: [Int: [Int]] = [:]
        for _ in 0..<L { top = top * base % mod }  // base^L
        for i in 0..<n {
            h = (h * base + c[i]) % mod
            if i >= L { h = ((h - c[i - L] * top) % mod + mod) % mod }
            guard i >= L - 1 else { continue }
            let start = i - L + 1
            for o in buckets[h, default: []]
                where c[o..<o + L] == c[start..<start + L] {
                return start  // verified, not just a hash match
            }
            buckets[h, default: []].append(start)
        }
        return nil
    }
    var lo = 1, hi = n - 1, best = (0, 0)  // (start, length)
    while lo <= hi {
        let mid = (lo + hi) / 2
        if let st = find(mid) { best = (st, mid); lo = mid + 1 }
        else { hi = mid - 1 }
    }
    return String(decoding: s.utf8.dropFirst(best.0).prefix(best.1),
                  as: UTF8.self)
}
```

<p class="dsa-note">Verifying matches makes a single modulus safe.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">"banana" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo, hi</th><th>mid</th><th>find(mid)</th><th>Next</th></tr></thead><tbody><tr><td>1, 5</td><td>3</td><td>"ana" at 1 and 3</td><td>best = ana, lo = 4</td></tr><tr><td>4, 5</td><td>4</td><td>none</td><td>hi = 3</td></tr><tr class="hit"><td>4, 3</td><td></td><td>stop</td><td>"ana" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set by length</td><td>O(n³)</td><td>O(n²)</td><td>Checking only</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary search + RK</td><td>O(n log n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Longest substring with a property that's <b>monotone in length</b> → binary search L + rolling-hash window check.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No duplicate → "" · all same letter → n − 1 letters · overlapping occurrences count.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1062 Longest Repeating Substring · #718 Maximum Length of Repeated Subarray · <a href="/notes/dsa/string-matching/number-of-distinct-substrings-in-a-string/">#1698 Number of Distinct Substrings</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>binary search L; Rabin–Karp windows; verify on hash hit.</p></div></div>
