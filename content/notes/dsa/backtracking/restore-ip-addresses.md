---
{
 "title": "Restore IP Addresses",
 "lc": 93,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Pruning"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Partitioning and grid search",
 "weight": 13,
 "technique": "4 parts of 1–3 digits, ≤ 255, no leading 0",
 "description": "Insert three dots into a digit string to form every valid IPv4 address: four parts, each 0–255, no leading zeros (except \"0\" itself).",
 "problem": [
  "Insert three dots into a digit string to form every valid IPv4 address: four parts, each 0–255, no leading zeros (except \"0\" itself).",
  "Each part is 1 to 3 digits, so there are at most 3⁴ = 81 ways to cut. Pruning by remaining length cuts most of them."
 ],
 "constraints": [
  "1 ≤ n ≤ 20; digits only."
 ],
 "example": "\"25525511135\"\n→ 255.255.11.135\n  255.255.111.35\n\"0000\" → 0.0.0.0\n\"101023\" → 5 addresses",
 "exampleNote": "\"01\" is never a valid part.",
 "approachCount": 2,
 "best": {
  "time": "O(3⁴)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Palindrome Partitioning",
  "url": "/notes/dsa/backtracking/palindrome-partitioning/"
 },
 "next": {
  "title": "Word Search",
  "url": "/notes/dsa/backtracking/word-search/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Three nested loops for the part lengths" time="O(3⁴ · n)" space="O(1)" >}}
<p><b>Idea.</b> choose lengths a, b, c for the first three parts; the fourth is what's left. Check all four parts.</p>

<ol><li>a, b, c in 1…3; d = n − a − b − c in 1…3.</li><li>All parts valid → add.</li></ol>

```swift
func restoreIpAddresses(_ s: String) -> [String] {
    let c = Array(s), n = c.count
    func ok(_ p: ArraySlice<Character>) -> Bool {
        !(p.count > 1 && p.first == "0") && Int(String(p))! <= 255
    }
    var result: [String] = []
    for a in 1...3 { for b in 1...3 { for l in 1...3 {
        let d = n - a - b - l
        guard (1...3).contains(d) else { continue }
        let cuts = [0, a, a + b, a + b + l, n]
        let parts = (0..<4).map { c[cuts[$0]..<cuts[$0 + 1]] }
        if parts.allSatisfy(ok) {
            result.append(parts.map { String($0) }
                               .joined(separator: "."))
        }
    } } }
    return result
}
```

<p class="dsa-note">Fixed 27 combinations; very direct.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking with length pruning" time="O(3⁴)" space="O(1)" >}}
<p><b>Idea.</b> build the parts one by one. With left parts to go, the remaining digits must number between left and 3 · left.</p>

<ol><li>4 parts → record if every digit is used.</li><li>Prune if rest &lt; left or rest &gt; 3 · left.</li><li>Try lengths 1…3; an invalid part ends the loop (longer is also invalid).</li></ol>

```swift
func restoreIpAddresses(_ s: String) -> [String] {
    let c = Array(s)
    var result: [String] = [], parts: [String] = []
    func ok(_ p: ArraySlice<Character>) -> Bool {
        !(p.count > 1 && p.first == "0") && Int(String(p))! <= 255
    }
    func backtrack(_ start: Int) {
        if parts.count == 4 {
            if start == c.count {
                result.append(parts.joined(separator: "."))
            }
            return
        }
        let left = 4 - parts.count, rest = c.count - start
        guard rest >= left && rest <= 3 * left else { return }
        for len in 1...min(3, rest) {
            let p = c[start..<(start + len)]
            guard ok(p) else { break }  // longer won't help
            parts.append(String(p))
            backtrack(start + len)
            parts.removeLast()
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">Breaking on the first invalid length is safe: leading zeros and &gt; 255 only get worse.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"0000"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>parts</th><th>rest</th><th>Lengths tried</th></tr></thead><tbody><tr><td>[]</td><td>4</td><td>1 ("0"); "00" invalid → break</td></tr><tr><td>[0]</td><td>3</td><td>1</td></tr><tr><td>[0, 0]</td><td>2</td><td>1</td></tr><tr class="hit"><td>[0, 0, 0]</td><td>1</td><td>1 → 0.0.0.0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Three loops</td><td>O(27 · n)</td><td>O(1)</td><td>Fixed shape</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Pruned backtracking</td><td>O(81)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Split into a fixed number of bounded pieces → backtracking with <b>remaining-length pruning</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Length &lt; 4 or &gt; 12 (none) · leading zeros · "0000".</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/palindrome-partitioning/">#131 Palindrome Partitioning</a> · #468 Validate IP Address · #282 Expression Add Operators</p></div><div class="tk hue-green"><span class="num">In one line</span><p>4 parts; prune rest ∉ [left, 3·left]; lengths 1…3, break on an invalid part.</p></div></div>
