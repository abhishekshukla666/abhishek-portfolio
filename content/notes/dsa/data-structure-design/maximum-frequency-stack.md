---
{
 "title": "Maximum Frequency Stack",
 "lc": 895,
 "difficulty": "Hard",
 "tags": [
  "Stack of stacks",
  "Hash map",
  "Heap"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Frequency structures",
 "weight": 11,
 "technique": "group[f] = values in the order they reached count f",
 "description": "push(val) adds val; pop() removes and returns the most frequent value in the stack. Ties go to the value closest to the top (pushed most recently).",
 "problem": [
  "push(val) adds val; pop() removes and returns the most frequent value in the stack. Ties go to the value closest to the top (pushed most recently).",
  "When a value is pushed for the f-th time, put it on stack number f. The highest-numbered non-empty stack holds the most frequent values, newest on top. Popping from it is exactly the rule."
 ],
 "constraints": [
  "Up to 2 · 10⁴ calls; pop only when the stack is non-empty."
 ],
 "example": "push 5, 7, 5, 7, 4, 5\npop() → 5\npop() → 7\npop() → 5\npop() → 4",
 "exampleNote": "After the first pop, 5 and 7 tie at 2; 7 was pushed more recently.",
 "approachCount": 3,
 "best": {
  "time": "O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "LFU Cache",
  "url": "/notes/dsa/data-structure-design/lfu-cache/"
 },
 "next": {
  "title": "Max Stack",
  "url": "/notes/dsa/data-structure-design/max-stack/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan for the most frequent, most recent" time="push O(1), pop O(n)" space="O(n)" >}}
<p><b>Idea.</b> keep the stack and counts. To pop, find the top count, then the last position holding a value with that count.</p>

<ol><li>top = max count.</li><li>i = last index whose value has count top.</li><li>Remove stack[i]; decrement its count.</li></ol>

```swift
class FreqStack {
    private var stack: [Int] = [], freq: [Int: Int] = [:]
    func push(_ val: Int) {
        stack.append(val); freq[val, default: 0] += 1
    }
    func pop() -> Int {
        let top = freq.values.max()!
        let i = stack.lastIndex { freq[$0] == top }!  // newest
        let val = stack.remove(at: i)
        freq[val]! -= 1
        return val
    }
}
```

<p class="dsa-note">The last such index is the newest copy of the winning value.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Max-heap of (count, push order, value)" time="O(log n)" space="O(n)" >}}
<p><b>Idea.</b> each push records the value with its count at that moment and a sequence number. The heap top is the highest count, newest push.</p>

<ol><li>push: freq += 1; seq += 1; push (freq, seq, val).</li><li>pop: take the top; freq −= 1.</li></ol>

```swift
class FreqStack {
    private var h = Heap<(Int, Int, Int)> { $0 > $1 }  // f, seq, v
    private var freq: [Int: Int] = [:], seq = 0
    func push(_ val: Int) {
        freq[val, default: 0] += 1; seq += 1
        h.push((freq[val]!, seq, val))
    }
    func pop() -> Int {
        let val = h.pop()!.2
        freq[val]! -= 1
        return val
    }
}
```

<p class="dsa-note">Each copy is its own heap entry, so no lazy deletion is needed.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Stack of stacks by frequency" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> group[f] lists values in the order they reached count f. Pop from the last group; drop the group when it empties.</p>

<ol><li>push: f = freq + 1; append group if needed; group[f].append(val).</li><li>pop: val = group.last.removeLast(); freq −= 1.</li><li>Empty last group → remove it.</li></ol>

```swift
class FreqStack {
    private var freq: [Int: Int] = [:]
    private var group: [[Int]] = [[]]  // group[f]: reached count f
    func push(_ val: Int) {
        let f = freq[val, default: 0] + 1
        freq[val] = f
        if f == group.count { group.append([]) }
        group[f].append(val)
    }
    func pop() -> Int {
        let val = group[group.count - 1].removeLast()
        freq[val]! -= 1
        if group[group.count - 1].isEmpty { group.removeLast() }
        return val
    }
}
```

<p class="dsa-note">A value with count 3 sits in groups 1, 2 and 3 at once; that's intended.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">push 5, 7, 5, 7, 4, 5 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>group[1]</th><th>group[2]</th><th>group[3]</th><th>Pop</th></tr></thead><tbody><tr><td>after pushes</td><td>5 7 4</td><td>5 7</td><td>5</td><td></td></tr><tr><td>pop</td><td>5 7 4</td><td>5 7</td><td></td><td>5</td></tr><tr><td>pop</td><td>5 7 4</td><td>5</td><td></td><td>7</td></tr><tr><td>pop</td><td>5 7 4</td><td></td><td></td><td>5</td></tr><tr class="hit"><td>pop</td><td>5 7</td><td></td><td></td><td>4 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan</td><td>O(n) pop</td><td>O(n)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Max-heap</td><td>O(log n)</td><td>O(n)</td><td>Generic</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack of stacks</td><td>O(1)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Pop by frequency, ties by recency → <b>one stack per frequency level</b> (the f-th copy goes on stack f).</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All values distinct (behaves like a stack) · one value repeated · ties.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/lfu-cache/">#460 LFU Cache</a> · <a href="/notes/dsa/data-structure-design/max-stack/">#716 Max Stack</a> · <a href="/notes/dsa/stacks/min-stack/">#155 Min Stack</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>group[f] gets the f-th copy; pop from the last group; drop it when empty.</p></div></div>
