---
{
 "title": "Design Browser History",
 "lc": 1472,
 "difficulty": "Medium",
 "tags": [
  "Array + pointer",
  "Two stacks"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "History and navigation",
 "weight": 7,
 "technique": "A cursor into the visited list; visiting cuts off the forward part",
 "description": "Start on homepage. visit(url) goes to url and clears the forward history. back(steps) and forward(steps) move up to steps pages and return the current URL.",
 "problem": [
  "Start on homepage. visit(url) goes to url and clears the forward history. back(steps) and forward(steps) move up to steps pages and return the current URL.",
  "Picture the history as one line of pages with a cursor. Back and forward just move the cursor (clamped to the ends). Visiting writes after the cursor and moves the end of the line to the cursor."
 ],
 "constraints": [
  "Up to 5000 calls; 1 ≤ steps ≤ 100."
 ],
 "example": "home \"lc\"; visit g, fb, yt\nback(1) → \"fb\"\nback(1) → \"g\"\nforward(1) → \"fb\"\nvisit(\"in\")\nforward(2) → \"in\"\nback(2) → \"g\"\nback(7) → \"lc\"",
 "exampleNote": "visit(\"in\") throws away \"yt\".",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Insert Delete GetRandom O(1)",
  "url": "/notes/dsa/data-structure-design/insert-delete-getrandom-o-1/"
 },
 "next": {
  "title": "Design a Text Editor",
  "url": "/notes/dsa/data-structure-design/design-a-text-editor/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Two stacks" time="O(steps) per move" space="O(n)" >}}
<p><b>Idea.</b> past holds pages up to the current one (current on top); future holds pages you went back from. Moving shifts pages between the stacks.</p>

<ol><li>visit: push to past; clear future.</li><li>back: move up to steps pages past → future (keep 1).</li><li>forward: move up to steps future → past.</li></ol>

```swift
class BrowserHistory {
    private var past: [String], future: [String] = []
    init(_ homepage: String) { past = [homepage] }  // top = now
    func visit(_ url: String) {
        past.append(url); future.removeAll()
    }
    func back(_ steps: Int) -> String {
        for _ in 0..<steps where past.count > 1 {
            future.append(past.removeLast())
        }
        return past.last!
    }
    func forward(_ steps: Int) -> String {
        for _ in 0..<steps where !future.isEmpty {
            past.append(future.removeLast())
        }
        return past.last!
    }
}
```

<p class="dsa-note">Natural, but each move costs O(steps).</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="One array, a cursor and a last index" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> pages[0…last] is the reachable history and cur is where you are. Back/forward clamp cur; visit writes at cur + 1 (reusing the slot) and sets last = cur.</p>

<ol><li>visit: cur += 1; overwrite or append; last = cur.</li><li>back: cur = max(0, cur − steps).</li><li>forward: cur = min(last, cur + steps).</li></ol>

```swift
class BrowserHistory {
    private var pages: [String], cur = 0, last = 0
    init(_ homepage: String) { pages = [homepage] }
    func visit(_ url: String) {
        cur += 1
        if cur == pages.count { pages.append(url) }
        else { pages[cur] = url }  // reuse a stale slot
        last = cur  // forward history is gone
    }
    func back(_ steps: Int) -> String {
        cur = max(0, cur - steps); return pages[cur]
    }
    func forward(_ steps: Int) -> String {
        cur = min(last, cur + steps); return pages[cur]
    }
}
```

<p class="dsa-note">Slots past last hold stale pages that are simply never read.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>pages</th><th>cur</th><th>last</th><th>Returns</th></tr></thead><tbody><tr><td>visit ×3</td><td>lc g fb yt</td><td>3</td><td>3</td><td></td></tr><tr><td>back(1), back(1)</td><td>lc g fb yt</td><td>1</td><td>3</td><td>fb, g</td></tr><tr><td>forward(1)</td><td>lc g fb yt</td><td>2</td><td>3</td><td>fb</td></tr><tr><td>visit(in)</td><td>lc g fb in</td><td>3</td><td>3</td><td></td></tr><tr><td>forward(2)</td><td></td><td>3</td><td>3</td><td>in</td></tr><tr class="hit"><td>back(2), back(7)</td><td></td><td>1 → 0</td><td>3</td><td>g, lc ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Two stacks</td><td>O(steps)</td><td>O(n)</td><td>Easy to explain</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Array + cursor</td><td>O(1)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Undo/redo or back/forward with "new action clears redo" → <b>array + cursor + end marker</b> (or two stacks).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>back past the homepage · forward past the end · visit after going back.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/design-a-text-editor/">#2296 Design a Text Editor</a> · <a href="/notes/dsa/stacks/min-stack/">#155 Min Stack</a> · #1172 Dinner Plate Stacks</p></div><div class="tk hue-green"><span class="num">In one line</span><p>visit: cur += 1, write, last = cur; back/forward: clamp cur to [0, last].</p></div></div>
