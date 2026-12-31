---
{
 "title": "Design In-Memory File System",
 "lc": 588,
 "difficulty": "Hard",
 "tags": [
  "Trie of directories",
  "Hash map",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Complex system design",
 "weight": 18,
 "technique": "Each directory node maps names to subdirectories and files",
 "description": "ls(path) lists a directory's entries sorted, or [name] if path is a file. mkdir(path) creates directories along the path. addContentToFile(path, content) c",
 "problem": [
  "ls(path) lists a directory's entries sorted, or [name] if path is a file. mkdir(path) creates directories along the path. addContentToFile(path, content) creates the file or appends to it. readContentFromFile(path) returns its content.",
  "A file system is a tree keyed by path components, a trie over names. Walking the components from the root finds any node; creating missing directories during the walk handles mkdir -p for free."
 ],
 "constraints": [
  "Paths are absolute, start with \"/\", and are valid; up to 300 calls.",
  "LeetCode Premium problem."
 ],
 "example": "ls(\"/\") → []\nmkdir(\"/a/b/c\")\naddContentToFile(\"/a/b/c/d\", \"hello\")\nls(\"/\") → [\"a\"]\nls(\"/a/b/c/d\") → [\"d\"]\nreadContentFromFile(\"/a/b/c/d\")\n→ \"hello\"",
 "exampleNote": "ls on a file returns just its name.",
 "approachCount": 2,
 "best": {
  "time": "O(depth) + sort for ls",
  "space": "O(total names)"
 },
 "prev": {
  "title": "Design Search Autocomplete System",
  "url": "/notes/dsa/data-structure-design/design-search-autocomplete-system/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Flat dictionary of full paths" time="ls O(total paths)" space="O(total path length)" >}}
<p><b>Idea.</b> store every directory path in a set and every file path in a dictionary. ls scans all paths for those under the prefix and takes the next component.</p>

<ol><li>mkdir: insert every prefix of the path.</li><li>add: mkdir the parent; append content.</li><li>ls: file → [name]; else next components under prefix, sorted.</li></ol>

```swift
class FileSystem {
    private var dirs: Set<String> = ["/"]
    private var files: [String: String] = [:]
    func ls(_ path: String) -> [String] {
        if files[path] != nil {
            return [String(path.split(separator: "/").last!)]
        }
        let prefix = path == "/" ? "/" : path + "/"
        var names: Set<String> = []
        for p in dirs.union(files.keys)
        where p.hasPrefix(prefix) && p != prefix {
            let rest = p.dropFirst(prefix.count)
            names.insert(String(rest.split(separator: "/")[0]))
        }
        return names.sorted()
    }
    func mkdir(_ path: String) {
        var cur = ""
        for part in path.split(separator: "/") {
            cur += "/" + part; dirs.insert(cur)
        }
    }
    func addContentToFile(_ filePath: String, _ content: String) {
        mkdir(String(filePath[..<filePath.lastIndex(of: "/")!]))
        files[filePath, default: ""] += content
    }
    func readContentFromFile(_ filePath: String) -> String {
        files[filePath] ?? ""
    }
}
```

<p class="dsa-note">Easy to write; ls touches every stored path.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Tree of directory nodes" time="O(depth) + sort for ls" space="O(total names)" >}}
<p><b>Idea.</b> Dir holds dirs: [name: Dir] and files: [name: content]. walk(components) goes down from the root, creating missing directories. The last component is looked up in its parent.</p>

<ol><li>parts = path split by "/".</li><li>ls: parent = walk(all but last); file → [name]; else sorted names of that dir.</li><li>add / read: walk to the parent; use files[last].</li></ol>

```swift
final class Dir {
    var dirs: [String: Dir] = [:]
    var files: [String: String] = [:]  // name → content
}

class FileSystem {
    private let root = Dir()
    func ls(_ path: String) -> [String] {
        let p = parts(path)
        guard let name = p.last else { return names(root) }
        let parent = walk(p.dropLast())
        if parent.files[name] != nil { return [name] }  // a file
        return names(parent.dirs[name]!)
    }
    func mkdir(_ path: String) { _ = walk(parts(path)[...]) }
    func addContentToFile(_ filePath: String, _ content: String) {
        let p = parts(filePath)
        walk(p.dropLast()).files[p.last!, default: ""] += content
    }
    func readContentFromFile(_ filePath: String) -> String {
        let p = parts(filePath)
        return walk(p.dropLast()).files[p.last!] ?? ""
    }
    private func parts(_ path: String) -> [String] {
        path.split(separator: "/").map(String.init)
    }
    private func walk(_ p: ArraySlice<String>) -> Dir {
        var d = root  // creates missing directories on the way
        for name in p {
            if d.dirs[name] == nil { d.dirs[name] = Dir() }
            d = d.dirs[name]!
        }
        return d
    }
    private func names(_ d: Dir) -> [String] {
        (Array(d.dirs.keys) + Array(d.files.keys)).sorted()
    }
}
```

<p class="dsa-note">Every call touches only the path it names.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Walk</th><th>Tree after</th><th>Returns</th></tr></thead><tbody><tr><td>ls("/")</td><td>root</td><td>/</td><td>[]</td></tr><tr><td>mkdir(/a/b/c)</td><td>a → b → c (created)</td><td>/a/b/c</td><td></td></tr><tr><td>add(/a/b/c/d, hello)</td><td>a → b → c</td><td>c.files[d] = hello</td><td></td></tr><tr><td>ls("/")</td><td>root</td><td></td><td>[a]</td></tr><tr><td>ls(/a/b/c/d)</td><td>a → b → c, d is a file</td><td></td><td>[d]</td></tr><tr class="hit"><td>read(/a/b/c/d)</td><td>a → b → c</td><td></td><td>hello ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Flat paths</td><td>O(all paths) ls</td><td>O(path text)</td><td>Few files</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Directory tree</td><td>O(depth) + sort</td><td>O(names)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Hierarchical paths → a <b>trie keyed by path components</b>; walk and create as you go.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>ls("/") on an empty system · ls on a file · appending to an existing file · deep paths.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/tries/implement-trie-prefix-tree/">#208 Implement Trie (Prefix Tree)</a> · #1166 Design File System · <a href="/notes/dsa/stacks/simplify-path/">#71 Simplify Path</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>split path; walk from root creating dirs; last component: file → [name], dir → sorted entries.</p></div></div>
