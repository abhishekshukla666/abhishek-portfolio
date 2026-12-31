---
{
 "title": "Design a Text Editor",
 "lc": 2296,
 "difficulty": "Hard",
 "tags": [
  "Two stacks",
  "Cursor"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "History and navigation",
 "weight": 8,
 "technique": "Characters left of the cursor on one stack, right of it on another",
 "description": "A text editor with a cursor. addText(text) types at the cursor; deleteText(k) deletes up to k characters to the left and returns how many; cursorLeft(k) / ",
 "problem": [
  "A text editor with a cursor. addText(text) types at the cursor; deleteText(k) deletes up to k characters to the left and returns how many; cursorLeft(k) / cursorRight(k) move up to k and return the last min(10, len) characters left of the cursor.",
  "Every operation happens at the cursor. Split the text there into two stacks: left holds the characters before the cursor (top = just left of it), right holds those after it, reversed. Moving the cursor pops from one and pushes onto the other."
 ],
 "constraints": [
  "Up to 2 · 10⁴ calls; total characters typed ≤ 2 · 10⁴ … k ≤ 40.",
  "Follow-up: each call in O(k)."
 ],
 "example": "addText(\"leetcode\")\ndeleteText(4)  → 4\naddText(\"practice\")\ncursorRight(3) → \"etpractice\"\ncursorLeft(8)  → \"leet\"\ndeleteText(10) → 4\ncursorLeft(2)  → \"\"\ncursorRight(6) → \"practi\"",
 "exampleNote": "cursorRight(3) can't move: nothing is to the right.",
 "approachCount": 2,
 "best": {
  "time": "O(k) per call",
  "space": "O(n)"
 },
 "prev": {
  "title": "Design Browser History",
  "url": "/notes/dsa/data-structure-design/design-browser-history/"
 },
 "next": {
  "title": "LRU Cache",
  "url": "/notes/dsa/data-structure-design/lru-cache/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="One array and a cursor index" time="O(n) per edit" space="O(n)" >}}
<p><b>Idea.</b> keep the text as [Character] and an index. Inserting or deleting in the middle shifts everything after the cursor.</p>

<ol><li>add: insert(contentsOf:at: cur); cur += count.</li><li>delete: removeSubrange(cur − d ..&lt; cur).</li><li>move: clamp cur; return text[max(0, cur − 10) ..&lt; cur].</li></ol>

```swift
class TextEditor {
    private var text: [Character] = [], cur = 0
    func addText(_ s: String) {
        text.insert(contentsOf: s, at: cur); cur += s.count
    }
    func deleteText(_ k: Int) -> Int {
        let d = min(k, cur)
        text.removeSubrange(cur - d..<cur); cur -= d
        return d
    }
    func cursorLeft(_ k: Int) -> String {
        cur = max(0, cur - k); return tail()
    }
    func cursorRight(_ k: Int) -> String {
        cur = min(text.count, cur + k); return tail()
    }
    private func tail() -> String {
        String(text[max(0, cur - 10)..<cur])
    }
}
```

<p class="dsa-note">Fine for short texts; the shifting is the cost.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Two stacks around the cursor" time="O(k) per call" space="O(n)" >}}
<p><b>Idea.</b> typing pushes onto left; deleting pops from left; moving left pops left and pushes right (and vice versa). The answer is the last 10 of left.</p>

<ol><li>add: left += text.</li><li>delete: d = min(k, left.count); removeLast(d).</li><li>left/right: move min(k, count) characters across; return left.suffix(10).</li></ol>

```swift
class TextEditor {
    private var left: [Character] = []   // before the cursor
    private var right: [Character] = []  // after it, reversed
    func addText(_ s: String) { left += s }
    func deleteText(_ k: Int) -> Int {
        let d = min(k, left.count)
        left.removeLast(d)
        return d
    }
    func cursorLeft(_ k: Int) -> String {
        for _ in 0..<min(k, left.count) {
            right.append(left.removeLast())
        }
        return String(left.suffix(10))
    }
    func cursorRight(_ k: Int) -> String {
        for _ in 0..<min(k, right.count) {
            left.append(right.removeLast())
        }
        return String(left.suffix(10))
    }
}
```

<p class="dsa-note">Nothing after the cursor ever shifts.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (right shown in text order)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>left</th><th>right</th><th>Returns</th></tr></thead><tbody><tr><td>add(leetcode)</td><td class=mono>leetcode</td><td class=mono></td><td class=mono></td></tr><tr><td>delete(4)</td><td class=mono>leet</td><td class=mono></td><td class=mono>4</td></tr><tr><td>add(practice)</td><td class=mono>leetpractice</td><td class=mono></td><td class=mono></td></tr><tr><td>right(3)</td><td class=mono>leetpractice</td><td class=mono></td><td class=mono>etpractice</td></tr><tr><td>left(8)</td><td class=mono>leet</td><td class=mono>practice</td><td class=mono>leet</td></tr><tr><td>delete(10)</td><td class=mono></td><td class=mono>practice</td><td class=mono>4</td></tr><tr class="hit"><td>left(2), right(6)</td><td class=mono>practi</td><td class=mono>ce</td><td class=mono>"", practi ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Array + index</td><td>O(n) per edit</td><td>O(n)</td><td>Short texts</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Two stacks</td><td>O(k) per call</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Edits always at a cursor → <b>two stacks</b> (gap buffer): before and after the cursor.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Delete more than exists · move past either end · fewer than 10 characters on the left.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/design-browser-history/">#1472 Design Browser History</a> · #1598 Crawler Log Folder · <a href="/notes/dsa/two-pointers/backspace-string-compare/">#844 Backspace String Compare</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>left/right stacks; type → left; delete → pop left; move → shift between; return left.suffix(10).</p></div></div>
