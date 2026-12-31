---
{
 "title": "Remove All Adjacent Duplicates In String",
 "lc": 1047,
 "difficulty": "Easy",
 "tags": [
  "Stack",
  "Cancellation"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 7,
 "technique": "Top equals char → pop",
 "description": "Repeatedly remove two adjacent equal letters until none remain. Return the final string.",
 "problem": [
  "Repeatedly remove two adjacent equal letters until none remain. Return the final string.",
  "Like the game where matching blocks vanish and the blocks around them slide together and may match next."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; lowercase letters.",
  "The final result is unique."
 ],
 "example": "\"abbaca\" → \"ca\"\n\"azxxzy\" → \"ay\"",
 "exampleNote": "Removing \"bb\" makes \"aa\" adjacent, which goes too.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Longest Valid Parentheses",
  "url": "/notes/dsa/stacks/longest-valid-parentheses/"
 },
 "next": {
  "title": "Baseball Game",
  "url": "/notes/dsa/stacks/baseball-game/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan and delete until stable" time="O(n²)" space="O(n)" >}}
<p><b>Idea.</b> find an adjacent pair, delete it, keep scanning; repeat passes until a pass deletes nothing.</p>

<ol><li>Pass over the array; delete pairs.</li><li>Repeat while something changed.</li></ol>

```swift
func removeDuplicates(_ s: String) -> String {
    var c = Array(s), changed = true
    while changed {
        changed = false
        var i = 0
        while i + 1 < c.count {
            if c[i] == c[i + 1] {
                c.removeSubrange(i...(i + 1)); changed = true
            } else {
                i += 1
            }
        }
    }
    return String(c)
}
```

<p class="dsa-note">Every deletion shifts the rest of the array.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack: the top cancels a matching letter" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds the letters that survived so far. A new letter equal to the top cancels it; otherwise it's pushed.</p>

<ol><li>top == ch → pop.</li><li>Else push.</li><li>Join the stack.</li></ol>

```swift
func removeDuplicates(_ s: String) -> String {
    var stack: [Character] = []
    for ch in s {
        if stack.last == ch { stack.removeLast() }
        else { stack.append(ch) }
    }
    return String(stack)
}
```

<p class="dsa-note">Chain reactions happen automatically: after a pop, the next letter meets the new top.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"abbaca"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Char</th><th>Action</th><th>Stack</th></tr></thead><tbody><tr><td>a</td><td>push</td><td>a</td></tr><tr><td>b</td><td>push</td><td>a b</td></tr><tr><td>b</td><td>pop</td><td>a</td></tr><tr><td>a</td><td>pop</td><td>(empty)</td></tr><tr><td>c</td><td>push</td><td>c</td></tr><tr class="hit"><td>a</td><td>push</td><td>c a → "ca" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Delete until stable</td><td>O(n²)</td><td>O(n)</td><td>Literal reading</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Things that <b>cancel with their neighbour</b>, possibly in chains → stack, compare with the top.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Everything cancels ("") · no pairs · long chains.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1209 Remove All Adjacent Duplicates in String II · <a href="/notes/dsa/stacks/removing-stars-from-a-string/">#2390 Removing Stars From a String</a> · <a href="/notes/dsa/stacks/asteroid-collision/">#735 Asteroid Collision</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>If top == ch pop, else push. O(n).</p></div></div>
