---
{
 "title": "Encode and Decode TinyURL",
 "lc": 535,
 "difficulty": "Medium",
 "tags": [
  "Design",
  "Two maps"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Hashing in practice",
 "weight": 21,
 "technique": "Code ↔ URL maps",
 "description": "Design encode(longUrl) returning a short URL, and decode(shortUrl) returning the original. Any scheme works, as long as decode reverses encode.",
 "problem": [
  "Design <code>encode(longUrl)</code> returning a short URL, and <code>decode(shortUrl)</code> returning the original. Any scheme works, as long as decode reverses encode.",
  "Like a coat-check ticket: hand in something long, get a short number back, and trade the number for it later."
 ],
 "constraints": [
  "1 ≤ |url| ≤ 10⁴.",
  "A design question: discuss trade-offs (predictability, collisions, repeats)."
 ],
 "example": "encode(\"https://leetcode.com/problems/design-tinyurl\")\n→ \"http://tinyurl.com/4e9iAk\"\ndecode(\"http://tinyurl.com/4e9iAk\")\n→ \"https://leetcode.com/problems/design-tinyurl\"",
 "exampleNote": "The code itself is your choice.",
 "approachCount": 2,
 "best": {
  "time": "O(1) expected",
  "space": "O(n)"
 },
 "prev": {
  "title": "Group Shifted Strings",
  "url": "/notes/dsa/hashing-and-frequency-counting/group-shifted-strings/"
 },
 "next": {
  "title": "Number of Matching Subsequences",
  "url": "/notes/dsa/hashing-and-frequency-counting/number-of-matching-subsequences/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Simple" hue="blue" title="Counter in base 62" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> give each new URL the next integer, written in base 62 (0–9, a–z, A–Z) to keep it short. Store code → URL.</p>

<ol><li><code>next += 1</code>; encode it in base 62.</li><li>Store <code>codeToURL[code] = url</code>.</li></ol>

```swift
class Codec {
    private let alphabet = Array(
        "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    private var codeToURL: [String: String] = [:]
    private var next = 0

    func encode(_ longUrl: String) -> String {
        next += 1
        var n = next, code = ""
        while n > 0 {
            code.append(alphabet[n % 62])
            n /= 62
        }
        codeToURL[code] = longUrl
        return "http://tinyurl.com/" + code
    }

    func decode(_ shortUrl: String) -> String {
        let code = String(shortUrl.split(separator: "/").last!)
        return codeToURL[code] ?? ""
    }
}
```

<p class="dsa-note">Short and collision-free, but codes are predictable and easy to enumerate.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Random code, retry on clash, reuse repeats" time="O(1) expected" space="O(n)" >}}
<p><b>Idea.</b> pick 6 random base-62 characters (62⁶ ≈ 5.7 × 10¹⁰ codes), retry in the rare case it's taken, and keep a URL → code map so the same URL always gets the same code.</p>

<ol><li>URL seen before → return its code.</li><li>Random 6-character code; retry while taken.</li><li>Store both directions.</li></ol>

```swift
class Codec {
    private let alphabet = Array(
        "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    private var codeToURL: [String: String] = [:]
    private var urlToCode: [String: String] = [:]
    private let base = "http://tinyurl.com/"

    func encode(_ longUrl: String) -> String {
        if let code = urlToCode[longUrl] { return base + code }
        var code: String
        repeat {
            code = String((0..<6).map { _ in alphabet.randomElement()! })
        } while codeToURL[code] != nil  // retry on a clash
        codeToURL[code] = longUrl
        urlToCode[longUrl] = code
        return base + code
    }

    func decode(_ shortUrl: String) -> String {
        codeToURL[String(shortUrl.dropFirst(base.count))] ?? ""
    }
}
```

<p class="dsa-note">Unpredictable, fixed length, no duplicates for repeated URLs.</p><p class="dsa-why"><b>Don't use <code>hashValue</code> as the code:</b> Swift seeds hashing randomly per launch, so the same URL would get a different code after a restart. For a real service, store the maps in a database and use a stable hash or a distributed ID generator.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">approach 1 (counter)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Counter</th><th>Code</th><th>Stored</th></tr></thead><tbody><tr><td>encode(A)</td><td class=mono>1</td><td class=mono>"1"</td><td class=mono>1 → A</td></tr><tr><td>encode(B)</td><td class=mono>2</td><td class=mono>"2"</td><td class=mono>2 → B</td></tr><tr><td>encode(A) again</td><td class=mono>3</td><td class=mono>"3"</td><td class=mono>3 → A (a second code)</td></tr><tr class="hit"><td>decode(".../2")</td><td class=mono>—</td><td class=mono>"2"</td><td class=mono>→ B ✓</td></tr></tbody></table></div>

<p class="dsa-note">Approach 2's URL → code map would return "1" again for the repeated A.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Counter, base 62</td><td>O(1)</td><td>O(n)</td><td>Simplest; predictable codes</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Random + dedupe</td><td>O(1) expected</td><td>O(n)</td><td>Default design answer</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Map long keys to short IDs and back" → <b>two maps</b> (ID → value, value → ID) plus an ID scheme: counter, random or stable hash.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>The same URL encoded twice · code collisions (retry) · persistence across restarts (don't rely on hashValue) · decode of an unknown code.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/encode-and-decode-strings/">#271 Encode and Decode Strings</a> · <a href="/notes/dsa/hashing-and-frequency-counting/design-hashmap/">#706 Design HashMap</a> · #1166 Design File System</p></div><div class="tk hue-green"><span class="num">In one line</span><p>codeToURL for decode, urlToCode for repeats. Codes: base-62 counter (predictable) or 6 random chars with retry (default).</p></div></div>
