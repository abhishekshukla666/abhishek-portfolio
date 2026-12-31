---
{
 "title": "Remove Sub-Folders from the Filesystem",
 "lc": 1233,
 "difficulty": "Medium",
 "tags": [
  "Trie",
  "Sorting",
  "Strings"
 ],
 "chapter": "Tries",
 "chapterNum": "18",
 "chapterSlug": "tries",
 "hue": "green",
 "subtopic": "Trie string operations",
 "weight": 6,
 "technique": "Sorted order puts parents first",
 "description": "Given folder paths like \"/a/b\", remove every folder that is inside another folder in the list. Return the rest in any order.",
 "problem": [
  "Given folder paths like <code>\"/a/b\"</code>, remove every folder that is inside another folder in the list. Return the rest in any order.",
  "\"/a/b\" is inside \"/a\", but \"/ab\" is not: the parent must be followed by <code>/</code>. After sorting, a parent comes right before its whole subtree, so one pass comparing with the last kept folder is enough."
 ],
 "constraints": [
  "1 ≤ folder.length ≤ 4 · 10⁴; each path ≤ 100 chars of lowercase letters and '/'.",
  "Paths are unique and start with '/'."
 ],
 "example": "[\"/a\", \"/a/b\", \"/c/d\", \"/c/d/e\", \"/c/f\"] → [\"/a\", \"/c/d\", \"/c/f\"]\n[\"/a/b/c\", \"/a/b/ca\", \"/a/b/d\"] → all three",
 "exampleNote": "\"/a/b/ca\" is not inside \"/a/b/c\".",
 "approachCount": 3,
 "best": {
  "time": "O(n log n · L)",
  "space": "O(1) beyond the output"
 },
 "prev": {
  "title": "Replace Words",
  "url": "/notes/dsa/tries/replace-words/"
 },
 "next": {
  "title": "Find the Length of the Longest Common Prefix",
  "url": "/notes/dsa/tries/find-the-length-of-the-longest-common-prefix/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Set, check every parent" time="O(n · L²)" space="O(n · L)" >}}
<p><b>Idea.</b> a folder is a sub-folder if one of its parent paths (cut at a '/') is in the list.</p>

<ol><li><code>all = Set(folder)</code>.</li><li>For each '/' after position 0: is the part before it in the set?</li><li>Keep folders where no parent is.</li></ol>

```swift
func removeSubfolders(_ folder: [String]) -> [String] {
    let all = Set(folder)
    return folder.filter { f in
        let s = Array(f)
        for i in 1..<s.count where s[i] == "/" {
            if all.contains(String(s[..<i])) { return false }
        }
        return true
    }
}
```

<p class="dsa-note">Each cut builds a new string, hence the extra L.</p>
{{< /approach >}}

{{< approach n="2" kind="Trie" hue="blue" title="Trie of path parts" time="O(total chars)" space="O(total chars)" >}}
<p><b>Idea.</b> each node is a folder name. A folder is removed if a node on its path, before its own, marks the end of another folder.</p>

<ol><li>Insert each path split on '/'; mark the last node.</li><li>For each folder: walk its parts except the last; any marked node → remove.</li></ol>

```swift
func removeSubfolders(_ folder: [String]) -> [String] {
    final class Node {
        var next: [Substring: Node] = [:]
        var isEnd = false
    }
    let root = Node()
    for f in folder {
        var node = root
        for part in f.split(separator: "/") {
            if node.next[part] == nil { node.next[part] = Node() }
            node = node.next[part]!
        }
        node.isEnd = true
    }
    return folder.filter { f in
        var node = root
        for part in f.split(separator: "/").dropLast() {
            node = node.next[part]!
            if node.isEnd { return false }   // a parent exists
        }
        return true
    }
}
```

<p class="dsa-note">Shows the tree structure directly.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Sort, compare with the last kept" time="O(n log n · L)" space="O(1) beyond the output" >}}
<p><b>Idea.</b> sorted, a folder's sub-folders follow it directly. Skip anything that starts with the last kept folder + "/".</p>

<ol><li>Sort.</li><li>If <code>f.hasPrefix(last + "/")</code>, skip.</li><li>Otherwise keep f; it becomes the new last.</li></ol>

```swift
func removeSubfolders(_ folder: [String]) -> [String] {
    var out: [String] = []
    for f in folder.sorted() {
        if let last = out.last, f.hasPrefix(last + "/") {
            continue                    // inside the last kept
        }
        out.append(f)
    }
    return out
}
```

<p class="dsa-note">The trailing "/" is what keeps "/ab" from looking like a child of "/a".</p><p class="dsa-why"><b>Why is one comparison enough?</b> '/' sorts before every letter, so "/a/…" paths come right after "/a" and before "/ab". The subtree is one block.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">[/a, /a/b, /c/d, /c/d/e, /c/f] sorted · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>f</th><th>last kept</th><th>Starts with last + "/"?</th><th>out</th></tr></thead><tbody><tr><td>/a</td><td class=mono>—</td><td class=mono>—</td><td class=mono>/a</td></tr><tr><td>/a/b</td><td class=mono>/a</td><td class=mono>yes, skip</td><td class=mono>/a</td></tr><tr><td>/c/d</td><td class=mono>/a</td><td class=mono>no</td><td class=mono>/a, /c/d</td></tr><tr><td>/c/d/e</td><td class=mono>/c/d</td><td class=mono>yes, skip</td><td class=mono>/a, /c/d</td></tr><tr class="hit"><td>/c/f</td><td class=mono>/c/d</td><td class=mono>no</td><td class=mono>/a, /c/d, /c/f ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Set of parents</td><td>O(n·L²)</td><td>O(n·L)</td><td>Unsorted output needed</td></tr><tr><td><span class="dsa-dot hue-blue"></span>Trie of parts</td><td>O(chars)</td><td>O(chars)</td><td>Tree shown directly</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Sort + last kept</td><td>O(n log n·L)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Remove items that are <b>extensions of another item</b> (paths, prefixes) → sort so each parent precedes its block, or use a trie.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>"/a" and "/ab" are unrelated · deep nesting "/a/b/c" under "/a" is removed too · a single folder stays.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/replace-words/">#648 Replace Words</a> · <a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · <a href="/notes/dsa/data-structure-design/design-in-memory-file-system/">#588 Design In-Memory File System</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Sort; keep f unless it starts with lastKept + "/".</p></div></div>
