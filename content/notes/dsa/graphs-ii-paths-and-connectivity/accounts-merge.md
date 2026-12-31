---
{
 "title": "Accounts Merge",
 "lc": 721,
 "difficulty": "Medium",
 "tags": [
  "Union-find",
  "Hash map",
  "DFS"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Union find",
 "weight": 13,
 "technique": "Union emails that share an account; group by root",
 "description": "accounts[i] = [name, email, email, …]. Accounts sharing any email belong to the same person. Merge them and return each person as [name] + their emails sor",
 "problem": [
  "accounts[i] = [name, email, email, …]. Accounts sharing any email belong to the same person. Merge them and return each person as [name] + their emails sorted. Same email always means the same name.",
  "Emails are nodes; every account links all its emails together. Give each email an index, union each email with the first email of its account, then group emails by their root."
 ],
 "constraints": [
  "1 ≤ accounts ≤ 1000; up to 10 emails each."
 ],
 "example": "[[\"John\", \"js@m\", \"jn@m\"],\n [\"John\", \"js@m\", \"j0@m\"],\n [\"Mary\", \"m@m\"],\n [\"John\", \"jb@m\"]]\n→ [[John, j0@m, jn@m, js@m],\n   [Mary, m@m], [John, jb@m]]",
 "exampleNote": "Two different Johns: jb@m shares nothing with the others.",
 "approachCount": 2,
 "best": {
  "time": "O(N log N)",
  "space": "O(N)"
 },
 "prev": {
  "title": "Redundant Connection",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/redundant-connection/"
 },
 "next": {
  "title": "Most Stones Removed with Same Row or Column",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/most-stones-removed-with-same-row-or-column/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Email graph + DFS" time="O(N log N)" space="O(N)" >}}
<p><b>Idea.</b> link each email to the account's first email (both ways). Every DFS component is one person; sort its emails.</p>

<ol><li>adj[first] ↔ adj[e] for each e; remember owner names.</li><li>DFS each unseen email; collect its component.</li><li>[owner] + sorted emails.</li></ol>

```swift
func accountsMerge(_ accounts: [[String]]) -> [[String]] {
    var adj: [String: [String]] = [:], owner: [String: String] = [:]
    for a in accounts {
        for e in a.dropFirst() {
            adj[a[1], default: []].append(e); adj[e, default: []].append(a[1])
            owner[e] = a[0]
        }
    }
    var seen = Set<String>(), out: [[String]] = []
    for e in adj.keys where !seen.contains(e) {
        var group: [String] = [], stack = [e]
        seen.insert(e)
        while let x = stack.popLast() {
            group.append(x)
            for y in adj[x]! where seen.insert(y).inserted { stack.append(y) }
        }
        out.append([owner[e]!] + group.sorted())
    }
    return out
}
```

<p class="dsa-note">N = total emails; sorting dominates.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Union-find over email indices" time="O(N log N)" space="O(N)" >}}
<p><b>Idea.</b> give each new email an index; union it with the account's first email. Then bucket emails by root and sort each bucket.</p>

<ol><li>id[email] on first sight; owner[email] = name.</li><li>union(id[a[1]], id[e]).</li><li>Group by find(id); emit [owner] + sorted.</li></ol>

```swift
func accountsMerge(_ accounts: [[String]]) -> [[String]] {
    var id: [String: Int] = [:], owner: [String: String] = [:]
    var dsu = DSU(accounts.reduce(0) { $0 + $1.count })
    for a in accounts {
        for e in a.dropFirst() {
            if id[e] == nil { id[e] = id.count; owner[e] = a[0] }
            dsu.union(id[a[1]]!, id[e]!)  // same account → same person
        }
    }
    var groups: [Int: [String]] = [:]
    for (e, i) in id { groups[dsu.find(i), default: []].append(e) }
    return groups.values.map { g in [owner[g[0]]!] + g.sorted() }
}
```

<p class="dsa-note">Upper bound for the DSU size: total emails.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Account</th><th>New ids</th><th>Unions</th></tr></thead><tbody><tr><td>John js, jn</td><td>js 0, jn 1</td><td>0–1</td></tr><tr><td>John js, j0</td><td>j0 2</td><td>0–2</td></tr><tr><td>Mary m</td><td>m 3</td><td></td></tr><tr><td>John jb</td><td>jb 4</td><td></td></tr><tr class="hit"><td>groups</td><td>{js, jn, j0}, {m}, {jb}</td><td>3 people ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Graph + DFS</td><td>O(N log N)</td><td>O(N)</td><td>Graph view</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Union-find</td><td>O(N log N)</td><td>O(N)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Merge records that <b>share any key</b> → union-find on the keys, then group by root.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Same person listed many times · one account with one email · two people with the same name.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/number-of-provinces/">#547 Number of Provinces</a> · #737 Sentence Similarity II · #1202 Smallest String With Swaps</p></div><div class="tk hue-green"><span class="num">In one line</span><p>index emails; union each with the account's first; group by root; sort.</p></div></div>
