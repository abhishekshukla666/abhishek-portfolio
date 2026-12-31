---
{
 "title": "Removing Stars From a String",
 "lc": 2390,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Backspace"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 9,
 "technique": "\"*\" = backspace",
 "description": "Each \"*\" removes itself and the closest non-star character to its left. Return the string after all stars are processed.",
 "problem": [
  "Each \"*\" removes itself and the closest non-star character to its left. Return the string after all stars are processed.",
  "It's a backspace key: typing letters pushes, a star deletes the last typed letter."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵.",
  "Every star has a letter to delete."
 ],
 "example": "\"leet**cod*e\" → \"lecoe\"\n\"erase*****\"  → \"\"",
 "exampleNote": "The first two stars delete \"t\" then \"e\".",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Baseball Game",
  "url": "/notes/dsa/stacks/baseball-game/"
 },
 "next": {
  "title": "Asteroid Collision",
  "url": "/notes/dsa/stacks/asteroid-collision/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Find a star, delete it and its left neighbour" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> repeat: locate the first star and remove it with the character before it.</p>

<ol><li>i = first star.</li><li>Remove c[i − 1…i].</li></ol>

```swift
func removeStars(_ s: String) -> String {
    var c = Array(s)
    while let i = c.firstIndex(of: "*") {
        c.removeSubrange((i - 1)...i)
    }
    return String(c)
}
```

<p class="dsa-note">Each removal shifts the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of typed letters" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> letters are pushed; a star pops the most recent one.</p>

<ol><li>Letter → push.</li><li>"*" → pop.</li><li>Join.</li></ol>

```swift
func removeStars(_ s: String) -> String {
    var stack: [Character] = []
    for ch in s {
        if ch == "*" { stack.removeLast() }
        else { stack.append(ch) }
    }
    return String(stack)
}
```

<p class="dsa-note">Exactly how a text field handles backspace.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"leet**cod*e"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Chars</th><th>Stack</th></tr></thead><tbody><tr><td>l e e t</td><td>l e e t</td></tr><tr><td>* *</td><td>l e</td></tr><tr><td>c o d</td><td>l e c o d</td></tr><tr><td>*</td><td>l e c o</td></tr><tr class="hit"><td>e</td><td>l e c o e ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete per star</td><td>O(n²)</td><td>O(n)</td><td>Literal reading</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Delete the closest thing to the left" → <b>backspace stack</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Everything deleted · no stars · stars in a row.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/two-pointers/backspace-string-compare/">#844 Backspace String Compare</a> · <a href="/notes/dsa/stacks/remove-all-adjacent-duplicates-in-string/">#1047 Remove All Adjacent Duplicates In String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>Letter → push; star → pop; join.</p></div></div>
