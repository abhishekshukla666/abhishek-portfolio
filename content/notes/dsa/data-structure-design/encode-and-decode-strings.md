---
{
 "title": "Encode and Decode Strings",
 "lc": 271,
 "difficulty": "Medium",
 "tags": [
  "String design",
  "Length prefix",
  "Premium"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Key-Value stores",
 "weight": 5,
 "technique": "Write each length before its string",
 "description": "Encode a list of strings into one string and decode it back to the same list. The strings can contain any of the 256 ASCII characters, including whatever d",
 "problem": [
  "Encode a list of strings into one string and decode it back to the same list. The strings can contain any of the 256 ASCII characters, including whatever delimiter you might pick.",
  "A plain delimiter breaks as soon as a string contains it. Either escape the delimiter, or write each string's length first so the decoder knows exactly how many characters to take, whatever they are."
 ],
 "constraints": [
  "0 ≤ strs.length ≤ 200; each string up to 200 characters.",
  "LeetCode Premium problem; no Foundation needed."
 ],
 "example": "[\"lint\", \"code\", \"love\", \"you\"]\n→ \"4#lint4#code4#love4#you\"\n[\"lint\", \"co#de\"]\n→ \"4#lint5#co#de\"",
 "exampleNote": "The # inside \"co#de\" is fine: the decoder already knows to take 5.",
 "approachCount": 2,
 "best": {
  "time": "O(total length)",
  "space": "O(total length)"
 },
 "prev": {
  "title": "Snapshot Array",
  "url": "/notes/dsa/data-structure-design/snapshot-array/"
 },
 "next": {
  "title": "Insert Delete GetRandom O(1)",
  "url": "/notes/dsa/data-structure-design/insert-delete-getrandom-o-1/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Escape the delimiter" time="O(total length)" space="O(total length)" >}}
<p><b>Idea.</b> write every / as //, and end each string with /;. While decoding, // means a literal slash and /; means "string over".</p>

<ol><li>Encode: double each /; append /;.</li><li>Decode: / then ; → finish; / then / → add /; else add the character.</li></ol>

```swift
func encode(_ strs: [String]) -> String {
    var out = ""
    for s in strs {
        for c in s { out += c == "/" ? "//" : String(c) }
        out += "/;"  // end of one string
    }
    return out
}

func decode(_ s: String) -> [String] {
    let c = Array(s)
    var out: [String] = [], cur = "", i = 0
    while i < c.count {
        if c[i] == "/" {
            if c[i + 1] == ";" { out.append(cur); cur = "" }
            else { cur.append("/") }  // escaped slash
            i += 2
        } else {
            cur.append(c[i]); i += 1
        }
    }
    return out
}
```

<p class="dsa-note">Works, but the escaping rules are easy to get subtly wrong.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Length prefix: \"len#string\"" time="O(total length)" space="O(total length)" >}}
<p><b>Idea.</b> write the byte count, a #, then the string. The decoder reads digits up to the first #, then takes exactly that many bytes, so # or digits inside the string don't matter.</p>

<ol><li>Encode: "\(count)#\(s)" for each s.</li><li>Decode: digits until #; len = Int(digits).</li><li>Take len bytes; i = j + 1 + len.</li></ol>

```swift
func encode(_ strs: [String]) -> String {
    strs.map { "\($0.utf8.count)#\($0)" }.joined()
}

func decode(_ s: String) -> [String] {
    let b = Array(s.utf8)
    var out: [String] = [], i = 0
    while i < b.count {
        var j = i
        while b[j] != UInt8(ascii: "#") { j += 1 }  // read length
        let len = Int(String(decoding: b[i..<j], as: UTF8.self))!
        let start = j + 1
        out.append(String(decoding: b[start..<start + len],
                          as: UTF8.self))
        i = start + len
    }
    return out
}
```

<p class="dsa-note">The standard answer; it's how many wire formats frame messages.</p><p class="dsa-why"><b>Swift note:</b> working on <code>utf8</code> bytes keeps every index O(1). <code>String.count</code> counts Characters, which can differ from the byte length, so the length written must be <code>utf8.count</code>.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">decode "4#lint5#co#de" · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>Digits</th><th>len</th><th>Take</th><th>Next i</th></tr></thead><tbody><tr><td>0</td><td class=mono>4</td><td class=mono>4</td><td class=mono>lint</td><td class=mono>6</td></tr><tr class="hit"><td>6</td><td class=mono>5</td><td class=mono>5</td><td class=mono>co#de</td><td class=mono>13 = end ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Escaping</td><td>O(n)</td><td>O(n)</td><td>Delimiter-based formats</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Length prefix</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pack arbitrary strings into one → <b>length-prefix framing</b> (or escaping); never a bare delimiter.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty list · empty strings · strings containing # or digits · non-ASCII characters (use byte length).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/hashing-and-frequency-counting/encode-and-decode-tinyurl/">#535 Encode and Decode TinyURL</a> · <a href="/notes/dsa/binary-tree/serialize-and-deserialize-binary-tree/">#297 Serialize and Deserialize Binary Tree</a> · <a href="/notes/dsa/two-pointers/string-compression/">#443 String Compression</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>encode "len#s"; decode: read digits to #, take len bytes, repeat.</p></div></div>
