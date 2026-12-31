---
{
 "title": "Cracking the Safe",
 "lc": 753,
 "difficulty": "Hard",
 "tags": [
  "Eulerian path",
  "De Bruijn",
  "DFS"
 ],
 "chapter": "Graphs III: Advanced",
 "chapterNum": "25",
 "chapterSlug": "graphs-iii-advanced",
 "hue": "amber",
 "subtopic": "Eulerian paths",
 "weight": 2,
 "technique": "De Bruijn sequence: Euler circuit on (n − 1)-digit nodes",
 "description": "A safe's password has n digits, each in 0…k − 1. The safe checks the last n digits typed after every key. Return a shortest string that is guaranteed to op",
 "problem": [
  "A safe's password has n digits, each in 0…k − 1. The safe checks the last n digits typed after every key. Return a shortest string that is guaranteed to open it.",
  "The string must contain every one of the kⁿ passwords as a substring, overlapping as much as possible. Make each (n − 1)-digit string a node and each password an edge (the node plus one digit). Walking every edge once is an Euler circuit, giving length kⁿ + n − 1."
 ],
 "constraints": [
  "1 ≤ n ≤ 4; 1 ≤ k ≤ 10; kⁿ ≤ 4096."
 ],
 "example": "n = 1, k = 2 → \"10\" (or \"01\")\nn = 2, k = 2 → \"01100\" (any valid answer)",
 "exampleNote": "\"01100\" contains 01, 11, 10 and 00.",
 "approachCount": 2,
 "best": {
  "time": "O(kⁿ)",
  "space": "O(kⁿ)"
 },
 "prev": {
  "title": "Reconstruct Itinerary",
  "url": "/notes/dsa/graphs-iii-advanced/reconstruct-itinerary/"
 },
 "next": {
  "title": "Valid Arrangement of Pairs",
  "url": "/notes/dsa/graphs-iii-advanced/valid-arrangement-of-pairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="DFS over passwords with backtracking" time="O(kⁿ · k) in practice" space="O(kⁿ)" >}}
<p><b>Idea.</b> start with n zeros. Repeatedly append a digit whose new last-n-digit password is unseen; undo if stuck. Stop when all kⁿ are seen.</p>

<ol><li>s = n zeros; seen = {s}.</li><li>Try digits d: combo = last n − 1 digits + d; unseen → add and recurse.</li><li>Undo on failure.</li></ol>

```swift
func crackSafe(_ n: Int, _ k: Int) -> String {
    var total = 1
    for _ in 0..<n { total *= k }
    var s = [Character](repeating: "0", count: n)
    var seen: Set<String> = [String(s)]
    func dfs() -> Bool {
        if seen.count == total { return true }
        let tail = String(s.suffix(n - 1))
        for d in 0..<k {
            let combo = tail + String(d)
            if seen.contains(combo) { continue }
            seen.insert(combo); s.append(Character(String(d)))
            if dfs() { return true }
            seen.remove(combo); s.removeLast()   // undo
        }
        return false
    }
    _ = dfs()
    return String(s)
}
```

<p class="dsa-note">On this graph the first try never gets stuck, but the code doesn't rely on it.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Hierholzer on (n − 1)-digit nodes" time="O(kⁿ)" space="O(kⁿ)" >}}
<p><b>Idea.</b> encode a node as an integer. Edge node · k + d is a password; its last n − 1 digits (mod kⁿ⁻¹) are the next node. Post-order collects the digits of an Euler circuit.</p>

<ol><li>mod = kⁿ⁻¹.</li><li>dfs(node): for each d, edge = node · k + d; unseen → mark, dfs(edge % mod), then append d.</li><li>Answer: n − 1 zeros + the digits reversed.</li></ol>

```swift
func crackSafe(_ n: Int, _ k: Int) -> String {
    var mod = 1                     // number of (n-1)-digit nodes
    for _ in 1..<n { mod *= k }
    var seen = Set<Int>(), out: [Int] = []
    func dfs(_ node: Int) {
        for d in 0..<k {
            let edge = node * k + d     // an n-digit password
            if seen.insert(edge).inserted {
                dfs(edge % mod)         // keep the last n-1 digits
                out.append(d)
            }
        }
    }
    dfs(0)
    let start = String(repeating: "0", count: n - 1)
    return start + out.reversed().map(String.init).joined()
}
```

<p class="dsa-note">Every node has k edges in and k out, so an Euler circuit exists.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 2, k = 2 · nodes 0 and 1 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Event</th><th>out</th></tr></thead><tbody><tr><td>dfs(0)</td><td class=mono>edge 00 → node 0</td><td class=mono>—</td></tr><tr><td>dfs(0)</td><td class=mono>edge 01 → node 1</td><td class=mono>—</td></tr><tr><td>dfs(1)</td><td class=mono>edge 10 → node 0 (its edges are used): append 0</td><td class=mono>[0]</td></tr><tr><td>dfs(1)</td><td class=mono>edge 11 → node 1 (nothing left): append 1</td><td class=mono>[0, 1]</td></tr><tr><td>unwind</td><td class=mono>append 1, then 0</td><td class=mono>[0, 1, 1, 0]</td></tr><tr class="hit"><td>answer</td><td class=mono>"0" + reversed</td><td class=mono>"00110" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backtracking DFS</td><td>≈ O(kⁿ · k)</td><td>O(kⁿ)</td><td>Direct idea</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Hierholzer</td><td>O(kⁿ)</td><td>O(kⁿ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Shortest string containing <b>every combination</b> of length n → De Bruijn sequence; Euler circuit on (n − 1)-length nodes.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → all digits once · k = 1 → n zeros · recursion depth up to kⁿ = 4096 is fine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-iii-advanced/reconstruct-itinerary/">#332 Reconstruct Itinerary</a> · <a href="/notes/dsa/graphs-iii-advanced/valid-arrangement-of-pairs/">#2097 Valid Arrangement of Pairs</a> · #1461 Check If a String Contains All Binary Codes of Size K</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Nodes = last n − 1 digits; dfs(node): for d, unseen edge → dfs(edge % mod), append d; answer zeros + reversed.</p></div></div>
