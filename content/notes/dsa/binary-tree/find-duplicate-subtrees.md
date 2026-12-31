---
{
 "title": "Find Duplicate Subtrees",
 "lc": 652,
 "difficulty": "Medium",
 "tags": [
  "Bottom-up DFS",
  "Hashing"
 ],
 "chapter": "Binary Tree",
 "chapterNum": "17",
 "chapterSlug": "binary-tree",
 "hue": "green",
 "subtopic": "Bottom-up DFS (return info up)",
 "weight": 21,
 "technique": "Give each subtree shape an id",
 "description": "Return one root node for every subtree shape (structure + values) that appears more than once.",
 "problem": [
  "Return one root node for every subtree shape (structure + values) that appears more than once.",
  "Describe each subtree by a key built from its children's keys. Seeing a key the second time means a duplicate."
 ],
 "constraints": [
  "1 ≤ n ≤ 5000."
 ],
 "example": "[1,2,3,4,null,2,4,null,null,4]\n→ [[2,4], [4]]",
 "exampleNote": "Report each duplicate shape once, not once per extra copy.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Distribute Coins in Binary Tree",
  "url": "/notes/dsa/binary-tree/distribute-coins-in-binary-tree/"
 },
 "next": {
  "title": "Delete Nodes And Return Forest",
  "url": "/notes/dsa/binary-tree/delete-nodes-and-return-forest/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Serialise every subtree to a string" time="O(n²)" space="O(n²)" >}}
<p><b>Idea.</b> postorder string "left,right,val" for each node; count strings; report at count 2.</p>

<ol><li>key = "(\(l),\(r),\(val))".</li><li>count[key] == 2 → record node.</li></ol>

```swift
func findDuplicateSubtrees(_ root: TreeNode?) -> [TreeNode?] {
    var count: [String: Int] = [:], result: [TreeNode?] = []
    func ser(_ n: TreeNode?) -> String {
        guard let n = n else { return "#" }
        let key = "(\(ser(n.left)),\(ser(n.right)),\(n.val))"
        count[key, default: 0] += 1
        if count[key] == 2 { result.append(n) }  // first repeat
        return key
    }
    _ = ser(root)
    return result
}
```

<p class="dsa-note">Strings grow with subtree size, so building them costs O(n²) overall.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Integer ids for (left id, val, right id)" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> a subtree's shape is determined by (id of left, val, id of right). Map each such triple to a small integer id; equal ids mean equal shapes.</p>

<ol><li>nil → id 0.</li><li>triple → existing id or a new one.</li><li>Second time an id is seen → record.</li></ol>

```swift
func findDuplicateSubtrees(_ root: TreeNode?) -> [TreeNode?] {
    struct Key: Hashable { let l: Int, v: Int, r: Int }
    var ids: [Key: Int] = [:], seen: [Int: Int] = [:]
    var result: [TreeNode?] = []
    func id(_ n: TreeNode?) -> Int {
        guard let n = n else { return 0 }
        let key = Key(l: id(n.left), v: n.val, r: id(n.right))
        let k = ids[key] ?? { ids[key] = ids.count + 1
                              return ids.count }()
        seen[k, default: 0] += 1
        if seen[k] == 2 { result.append(n) }
        return k
    }
    _ = id(root)
    return result
}
```

<p class="dsa-note">Fixed-size keys: each node costs O(1) on average.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Subtree</th><th>Key</th><th>id</th><th>Seen</th></tr></thead><tbody><tr><td>4 (leaf)</td><td>(0, 4, 0)</td><td>1</td><td>1, then 2 → record 4</td></tr><tr><td>2 → 4</td><td>(1, 2, 0)</td><td>2</td><td>1, then 2 → record [2,4]</td></tr><tr><td>4 (third)</td><td>(0, 4, 0)</td><td>1</td><td>3 (already recorded)</td></tr><tr class="hit"><td>others</td><td></td><td></td><td>→ [[2,4], [4]] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>String keys</td><td>O(n²)</td><td>O(n²)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Integer ids</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Compare many subtrees for equality → <b>canonical id per subtree</b>, built bottom-up.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>No duplicates · many identical leaves · same values, different shapes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/binary-tree/subtree-of-another-tree/">#572 Subtree of Another Tree</a> · <a href="/notes/dsa/binary-tree/serialize-and-deserialize-binary-tree/">#297 Serialize and Deserialize Binary Tree</a> · <a href="/notes/dsa/hashing-and-frequency-counting/group-anagrams/">#49 Group Anagrams</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>id = ids[(id(left), val, id(right))]; record when its count reaches 2.</p></div></div>
