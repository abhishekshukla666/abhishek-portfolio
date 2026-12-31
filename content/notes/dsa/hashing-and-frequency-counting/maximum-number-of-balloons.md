---
{
 "title": "Maximum Number of Balloons",
 "lc": 1189,
 "difficulty": "Easy",
 "tags": [
  "Counting",
  "Bottleneck"
 ],
 "chapter": "Hashing and Frequency Counting",
 "chapterNum": "02",
 "chapterSlug": "hashing-and-frequency-counting",
 "hue": "blue",
 "subtopic": "Frequency counting",
 "weight": 11,
 "technique": "Count, divide, take the min",
 "description": "Each character of text can be used once. How many copies of the word \"balloon\" can you form?",
 "problem": [
  "Each character of <code>text</code> can be used once. How many copies of the word <b>\"balloon\"</b> can you form?",
  "Like baking with a recipe: the ingredient you run out of first decides how many batches you can make."
 ],
 "constraints": [
  "1 ≤ |text| ≤ 10⁴; lowercase letters.",
  "\"balloon\" needs b, a, n once and l, o twice."
 ],
 "example": "Input:  \"nlaebolko\"         → 1\nInput:  \"loonbalxballpoon\"  → 2\nInput:  \"leetcode\"          → 0",
 "exampleNote": "The second text has b×2, a×2, l×4, o×4, n×2.",
 "approachCount": 3,
 "best": {
  "time": "O(n + m)",
  "space": "O(1)"
 },
 "prev": {
  "title": "First Unique Character in a String",
  "url": "/notes/dsa/hashing-and-frequency-counting/first-unique-character-in-a-string/"
 },
 "next": {
  "title": "Number of Good Pairs",
  "url": "/notes/dsa/hashing-and-frequency-counting/number-of-good-pairs/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Build words until stuck" time="O(n · w)" space="O(n)" >}}
<p><b>Idea.</b> repeatedly remove the letters of "balloon" from a pool; count complete words.</p>

<ol><li>For each letter of the word: find and remove it.</li><li>Missing → return the count so far.</li></ol>

```swift
func maxNumberOfBalloons(_ text: String) -> Int {
    var pool = Array(text)
    var made = 0
    while true {
        for ch in "balloon" {
            guard let i = pool.firstIndex(of: ch) else {
                return made
            }
            pool.remove(at: i)
        }
        made += 1
    }
}
```

<p class="dsa-note">Each removal scans the pool.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Count letters, divide by need" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> count the five letters; l and o are needed twice, so halve them. The smallest result is the answer.</p>

<ol><li>Count with a dictionary.</li><li><code>min(b, a, l / 2, o / 2, n)</code>.</li></ol>

```swift
func maxNumberOfBalloons(_ text: String) -> Int {
    var c: [Character: Int] = [:]
    for ch in text { c[ch, default: 0] += 1 }
    return min(c["b", default: 0], c["a", default: 0],
               c["l", default: 0] / 2, c["o", default: 0] / 2,
               c["n", default: 0])
}
```

<p class="dsa-note">Clear and linear.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Generalise: any target word" time="O(n + m)" space="O(1)" >}}
<p><b>Idea.</b> count the text and the target word with 26 counters each; the answer is the minimum of <code>have / need</code> over the target's letters.</p>

<ol><li>Count text and word.</li><li>For each needed letter: <code>have / need</code>.</li><li>Take the minimum.</li></ol>

```swift
func maxNumberOfBalloons(_ text: String) -> Int {
    maxCopies(of: "balloon", from: text)
}

func maxCopies(of word: String, from text: String) -> Int {
    var have = [Int](repeating: 0, count: 26)
    var need = [Int](repeating: 0, count: 26)
    for c in text.utf8 { have[Int(c) - 97] += 1 }
    for c in word.utf8 { need[Int(c) - 97] += 1 }
    var best = Int.max
    for i in 0..<26 where need[i] > 0 {
        best = min(best, have[i] / need[i])
    }
    return best
}
```

<p class="dsa-note">The same code answers "how many copies of any word" (#2287).</p><p class="dsa-why"><b>Bottleneck thinking:</b> the answer is the minimum ratio of available to required across ingredients. It shows up again in recipe, resource-allocation and "rearrange characters" problems.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">text = <code>"loonbalxballpoon"</code></p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Letter</th><th>Have</th><th>Needed per word</th><th>Words possible</th></tr></thead><tbody><tr><td>b</td><td>2</td><td>1</td><td>2</td></tr><tr><td>a</td><td>2</td><td>1</td><td>2</td></tr><tr><td>l</td><td>4</td><td>2</td><td>2</td></tr><tr><td>o</td><td>4</td><td>2</td><td>2</td></tr><tr class="hit"><td>n</td><td>2</td><td>1</td><td>2 → min = 2 ✓</td></tr></tbody></table></div>

<p class="dsa-note">Every letter allows exactly 2 words here; the x and p don't matter.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Build until stuck</td><td>O(n · w)</td><td>O(n)</td><td>Simulates the story</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Count + min</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Any target word</td><td>O(n + m)</td><td>O(1)</td><td>Reusable</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"How many times can you form X from Y" → count both, answer = <b>min over letters of have / need</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>A needed letter missing entirely → 0 · l and o need integer division by 2 · extra letters don't matter.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#2287 Rearrange Characters to Make Target String · <a href="/notes/dsa/hashing-and-frequency-counting/ransom-note/">#383 Ransom Note</a> · #1160 Find Words That Can Be Formed by Characters</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Count letters; answer = min(b, a, l / 2, o / 2, n). In general min(have / need). O(n).</p></div></div>
