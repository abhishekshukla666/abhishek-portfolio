---
{
 "title": "Text Justification",
 "lc": 68,
 "difficulty": "Hard",
 "tags": [
  "Greedy packing",
  "Simulation"
 ],
 "chapter": "Arrays and Strings Basics",
 "chapterNum": "01",
 "chapterSlug": "arrays-and-strings-basics",
 "hue": "blue",
 "subtopic": "Simulation and string building",
 "weight": 22,
 "technique": "Greedy lines, divide the spaces",
 "description": "Lay out words in lines of exactly maxWidth characters. Put as many words as fit on each line. Spread the spaces as evenly as possible, giving extra spaces ",
 "problem": [
  "Lay out <code>words</code> in lines of exactly <code>maxWidth</code> characters. Put as many words as fit on each line. Spread the spaces <b>as evenly as possible</b>, giving extra spaces to the <b>left</b> gaps. The last line, and any line with one word, is left-justified and padded on the right.",
  "Like a newspaper column: every line ends flush with the right edge, except the last line of the paragraph."
 ],
 "constraints": [
  "1 ≤ words.count ≤ 300; 1 ≤ word length ≤ 20 ≤ maxWidth ≤ 100.",
  "Every word fits on a line by itself."
 ],
 "example": "words = [\"This\",\"is\",\"an\",\"example\",\"of\",\"text\",\"justification.\"]\nmaxWidth = 16\n\n\"This    is    an\"\n\"example  of text\"\n\"justification.  \"",
 "exampleNote": "Line 2 has 3 spaces for 2 gaps: the left gap gets the extra one.",
 "approachCount": 2,
 "best": {
  "time": "O(n·W)",
  "space": "O(W)"
 },
 "prev": {
  "title": "Integer to English Words",
  "url": "/notes/dsa/arrays-and-strings-basics/integer-to-english-words/"
 },
 "next": {
  "title": "Guess the Word",
  "url": "/notes/dsa/arrays-and-strings-basics/guess-the-word/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Simulation" hue="blue" title="Pack greedily, hand out spaces one by one" time="O(n·W)" space="O(W)" >}}
<p><b>Idea.</b> fill a line while the next word still fits with single spaces. Then give the leftover spaces to the gaps one at a time, left to right, round and round.</p>

<ol><li>Pack: letters + word + gaps ≤ maxWidth.</li><li>Not the last line: deal spare spaces round-robin.</li><li>Pad the end to maxWidth.</li></ol>

```swift
func fullJustify(_ words: [String], _ maxWidth: Int) -> [String] {
    var result: [String] = []
    var i = 0
    while i < words.count {
        var j = i, letters = 0
        while j < words.count {
            let gaps = j - i  // one space before each extra word
            if letters + words[j].count + gaps > maxWidth { break }
            letters += words[j].count
            j += 1
        }
        var gaps = [Int](repeating: 1, count: j - i - 1)
        var spare = maxWidth - letters - gaps.count
        if j < words.count && !gaps.isEmpty {
            var k = 0
            while spare > 0 {  // deal spaces left to right
                gaps[k] += 1
                spare -= 1
                k = (k + 1) % gaps.count
            }
        }
        var line = ""
        for k in i..<j {
            line += words[k]
            if k - i < gaps.count {
                line += String(repeating: " ", count: gaps[k - i])
            }
        }
        line += String(repeating: " ", count: maxWidth - line.count)
        result.append(line)
        i = j
    }
    return result
}
```

<p class="dsa-note">Easy to follow; the round-robin loop is the slow part.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Pack greedily, divide the spaces" time="O(n·W)" space="O(W)" >}}
<p><b>Idea.</b> the same packing, but compute the spacing directly: <code>each = spaces / gaps</code>, and the first <code>spaces % gaps</code> gaps get one more.</p>

<ol><li>Pack the line.</li><li>Last line or one word → single spaces, pad right.</li><li>Else gap g gets <code>each + (g &lt; extra ? 1 : 0)</code>.</li></ol>

```swift
func fullJustify(_ words: [String], _ maxWidth: Int) -> [String] {
    var result: [String] = []
    var i = 0
    while i < words.count {
        var j = i + 1, letters = words[i].count
        while j < words.count,
              letters + words[j].count + (j - i) <= maxWidth {
            letters += words[j].count
            j += 1
        }
        let gaps = j - i - 1
        var line = words[i]
        if j == words.count || gaps == 0 {  // left-justify
            for w in words[(i + 1)..<j] { line += " " + w }
            line += String(repeating: " ", count: maxWidth - line.count)
        } else {                            // spread evenly
            let spaces = maxWidth - letters
            let each = spaces / gaps, extra = spaces % gaps
            for g in 0..<gaps {
                let pad = each + (g < extra ? 1 : 0)
                line += String(repeating: " ", count: pad)
                line += words[i + 1 + g]
            }
        }
        result.append(line)
        i = j
    }
    return result
}
```

<p class="dsa-note">Each line is built in one pass.</p><p class="dsa-why"><b>Why the packing test is <code>letters + word + (j − i)</code>:</b> with j − i words already on the line, adding one more needs j − i single spaces between them. Greedy packing is what the problem asks for, so no DP is needed.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">The example above, maxWidth = 16 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Line</th><th>Words</th><th>Letters</th><th>Gaps</th><th>Spaces: each + extra</th><th>Result</th></tr></thead><tbody><tr><td>1</td><td class=mono>This, is, an</td><td class=mono>8</td><td class=mono>2</td><td class=mono>8 → 4 + 0</td><td class=mono>"This    is    an"</td></tr><tr><td>2</td><td class=mono>example, of, text</td><td class=mono>13</td><td class=mono>2</td><td class=mono>3 → 1 + 1</td><td class=mono>"example  of text"</td></tr><tr class="hit"><td>3</td><td class=mono>justification. (last)</td><td class=mono>14</td><td class=mono>0</td><td class=mono>left-justify, pad 2</td><td class=mono>"justification.  " ✓</td></tr></tbody></table></div>

<p class="dsa-note">Line 2: the first gap gets 2 spaces, the second gets 1.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-blue"></span>Round-robin spaces</td><td>O(n·W)</td><td>O(W)</td><td>Easy to reason about</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Divide the spaces</td><td>O(n·W)</td><td>O(W)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Fit as many as possible per line" → <b>greedy packing</b>; spacing rules → integer <b>division and remainder</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>The last line is left-justified · a single word on a non-last line pads right · extra spaces go to the left gaps · every line is exactly maxWidth long.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1592 Rearrange Spaces Between Words · #2138 Divide a String Into Groups of Size k · #418 Sentence Screen Fitting</p></div><div class="tk hue-green"><span class="num">In one line</span><p>Pack while letters + word + gaps fits. Last line or one word: single spaces, pad right. Else each = spaces / gaps, first spaces % gaps gaps get +1.</p></div></div>
