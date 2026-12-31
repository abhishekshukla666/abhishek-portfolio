---
{
 "title": "Unique Binary Search Trees II",
 "lc": 95,
 "difficulty": "Medium",
 "tags": [
  "Tree DP",
  "Recursion",
  "Catalan"
 ],
 "chapter": "Advanced DP",
 "chapterNum": "32",
 "chapterSlug": "advanced-dp",
 "hue": "coral",
 "subtopic": "Tree DP",
 "weight": 2,
 "technique": "Pick a root, combine all left and right subtrees",
 "description": "Return every structurally different BST that stores exactly the values 1…n.",
 "problem": [
  "Return every structurally different BST that stores exactly the values 1…n.",
  "Choosing root r forces 1…r − 1 into the left subtree and r + 1…n into the right one. So the trees for a range are: for each root, every left tree of its smaller range paired with every right tree of its larger range. The count is the Catalan number."
 ],
 "constraints": [
  "1 ≤ n ≤ 8 (1430 trees at most). Uses LeetCode's <code>TreeNode</code>."
 ],
 "example": "n = 3 → 5 trees:\n[1,null,2,null,3], [1,null,3,2], [2,1,3], [3,1,null,null,2], [3,2,null,1]",
 "exampleNote": "Catalan(3) = 5.",
 "approachCount": 2,
 "best": {
  "time": "O(Catalan(n)) new roots",
  "space": "O(Catalan(n))"
 },
 "prev": {
  "title": "House Robber III",
  "url": "/notes/dsa/advanced-dp/house-robber-iii/"
 },
 "next": {
  "title": "Number of Ways to Arrive at Destination",
  "url": "/notes/dsa/advanced-dp/number-of-ways-to-arrive-at-destination/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Recursive generation per range" time="O(Catalan(n) · n)" space="O(Catalan(n) · n)" >}}
<p><b>Idea.</b> build(lo, hi): empty range → [nil]. Otherwise, for each root, cross every left tree with every right tree.</p>

<ol><li>lo &gt; hi → [nil].</li><li>For root in lo…hi: lefts = build(lo, root − 1), rights = build(root + 1, hi).</li><li>One new root node per pair.</li></ol>

```swift
func generateTrees(_ n: Int) -> [TreeNode?] {
    func build(_ lo: Int, _ hi: Int) -> [TreeNode?] {
        if lo > hi { return [nil] }
        var out: [TreeNode?] = []
        for v in lo...hi {
            let lefts = build(lo, v - 1), rights = build(v + 1, hi)
            for l in lefts {
                for r in rights {
                    let root = TreeNode(v)
                    root.left = l; root.right = r
                    out.append(root)
                }
            }
        }
        return out
    }
    return build(1, n)
}
```

<p class="dsa-note">Small ranges are rebuilt many times.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Memoise ranges, share subtrees" time="O(Catalan(n)) new roots" space="O(Catalan(n))" >}}
<p><b>Idea.</b> the list for a range never changes, so compute it once. Different trees may point to the same subtree objects; the answer only reads them.</p>

<ol><li>key = lo · 100 + hi.</li><li>Same loops as before, reading lists from the memo.</li></ol>

```swift
func generateTrees(_ n: Int) -> [TreeNode?] {
    var memo: [Int: [TreeNode?]] = [:]
    func build(_ lo: Int, _ hi: Int) -> [TreeNode?] {
        if lo > hi { return [nil] }
        if let v = memo[lo * 100 + hi] { return v }
        var out: [TreeNode?] = []
        for v in lo...hi {
            for l in build(lo, v - 1) {
                for r in build(v + 1, hi) {
                    let root = TreeNode(v)
                    root.left = l; root.right = r   // shared subtrees
                    out.append(root)
                }
            }
        }
        memo[lo * 100 + hi] = out
        return out
    }
    return build(1, n)
}
```

<p class="dsa-note">Sharing is fine for output. Copy subtrees if callers will mutate them.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 3 · approach 1</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Root</th><th>Left range → trees</th><th>Right range → trees</th><th>Trees</th></tr></thead><tbody><tr><td>1</td><td>[] → 1</td><td>2…3 → 2</td><td>2</td></tr><tr><td>2</td><td>1 → 1</td><td>3 → 1</td><td>1</td></tr><tr><td>3</td><td>1…2 → 2</td><td>[] → 1</td><td>2</td></tr><tr class="hit"><td>total</td><td>—</td><td>—</td><td>5 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Plain recursion</td><td>O(Cₙ·n)</td><td>O(Cₙ·n)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Memo, shared</td><td>O(Cₙ)</td><td>O(Cₙ)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p><b>List every</b> tree / bracketing / split of a range → choose the root (split point) and combine the lists of both sides.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → one node · the empty side must be [nil], not [] · sharing subtrees is allowed here.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#96 Unique Binary Search Trees · #241 Different Ways to Add Parentheses · #894 All Possible Full Binary Trees</p></div><div class="tk hue-green"><span class="num">In one line</span><p>build(lo, hi): lo &gt; hi → [nil]; for each root, every left × every right; memo by range.</p></div></div>
