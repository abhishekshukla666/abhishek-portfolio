---
{
 "title": "Simplify Path",
 "lc": 71,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Strings",
  "Parsing"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 11,
 "technique": "\"..\" pops, \".\" and \"\" skip",
 "description": "Turn an absolute Unix path into its canonical form: single slashes, no trailing slash, \".\" means the current folder, \"..\" means the parent (at root it stay",
 "problem": [
  "Turn an absolute Unix path into its canonical form: single slashes, no trailing slash, \".\" means the current folder, \"..\" means the parent (at root it stays at root). Any other name, including \"...\", is a folder.",
  "Walking into folders pushes, \"..\" pops: the stack is the path from the root."
 ],
 "constraints": [
  "1 ≤ n ≤ 3000; starts with \"/\"."
 ],
 "example": "\"/home/\"               → \"/home\"\n\"/home//foo/\"          → \"/home/foo\"\n\"/a/./b/../../c/\"     → \"/c\"\n\"/../\"                 → \"/\"\n\"/.../a/../b/c/../d/./\" → \"/.../b/d\"",
 "exampleNote": "\"...\" is an ordinary folder name.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Asteroid Collision",
  "url": "/notes/dsa/stacks/asteroid-collision/"
 },
 "next": {
  "title": "Validate Stack Sequences",
  "url": "/notes/dsa/stacks/validate-stack-sequences/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan names by hand, stack them" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> skip slashes, read a name up to the next slash, then apply it to the stack.</p>

<ol><li>Skip "/"s; read a name.</li><li>".." → pop if possible; "" or "." → skip; else push.</li><li>Join with "/".</li></ol>

```swift
func simplifyPath(_ path: String) -> String {
    let c = Array(path)
    var stack: [String] = [], i = 0
    while i < c.count {
        while i < c.count && c[i] == "/" { i += 1 }
        var name = ""
        while i < c.count && c[i] != "/" {
            name.append(c[i]); i += 1
        }
        if name == ".." { _ = stack.popLast() }
        else if !name.isEmpty && name != "." {
            stack.append(name)
        }
    }
    return "/" + stack.joined(separator: "/")
}
```

<p class="dsa-note">Shows the parsing explicitly.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="split + stack" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> <code>split(separator: "/")</code> drops empty pieces, so only names, "." and ".." remain.</p>

<ol><li>For each part: ".." → pop; "." → skip; else push.</li><li>"/" + joined.</li></ol>

```swift
func simplifyPath(_ path: String) -> String {
    var stack: [Substring] = []
    for part in path.split(separator: "/") {
        if part == ".." { _ = stack.popLast() }
        else if part != "." { stack.append(part) }
    }
    return "/" + stack.joined(separator: "/")
}
```

<p class="dsa-note"><code>popLast()</code> is a safe no-op at the root.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"/a/./b/../../c/"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Part</th><th>Action</th><th>Stack</th></tr></thead><tbody><tr><td>a</td><td>push</td><td>a</td></tr><tr><td>.</td><td>skip</td><td>a</td></tr><tr><td>b</td><td>push</td><td>a b</td></tr><tr><td>..</td><td>pop</td><td>a</td></tr><tr><td>..</td><td>pop</td><td>(root)</td></tr><tr class="hit"><td>c</td><td>push</td><td>c → "/c" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Manual scan</td><td>O(n)</td><td>O(n)</td><td>No split</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>split + stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Navigate into and out of nested levels → <b>stack of names</b>; "up" pops.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>"/" · "/../" at root · "..." as a name · repeated slashes.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#388 Longest Absolute File Path · #1598 Crawler Log Folder</p></div><div class="tk hue-green"><span class="num">In one line</span><p>split on "/"; ".." pop, "." skip, else push; "/" + join.</p></div></div>
