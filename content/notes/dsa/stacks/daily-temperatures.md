---
{
 "title": "Daily Temperatures",
 "lc": 739,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Distance"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 23,
 "technique": "Stack of indices; answer = j − i",
 "description": "For each day, how many days until a warmer temperature? 0 if none.",
 "problem": [
  "For each day, how many days until a warmer temperature? 0 if none.",
  "Next greater element, but the answer is the distance, so the stack stores indices."
 ],
 "constraints": [
  "1 ≤ n ≤ 10⁵; 30 ≤ t ≤ 100."
 ],
 "example": "[73,74,75,71,69,72,76,73]\n→ [1, 1, 4, 2, 1, 1, 0, 0]",
 "exampleNote": "75 waits 4 days for 76.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1) extra"
 },
 "prev": {
  "title": "Final Prices With a Special Discount in a Shop",
  "url": "/notes/dsa/stacks/final-prices-with-a-special-discount-in-a-shop/"
 },
 "next": {
  "title": "Next Greater Element II",
  "url": "/notes/dsa/stacks/next-greater-element-ii/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan forward from each day" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> for each day, walk right until it's warmer.</p>

<ol><li>First j &gt; i with t[j] &gt; t[i]; answer j − i.</li></ol>

```swift
func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures
    return t.indices.map { i in
        let j = t[(i + 1)...].firstIndex { $0 > t[i] }
        return j.map { $0 - i } ?? 0
    }
}
```

<p class="dsa-note">A falling sequence makes it quadratic.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Decreasing stack of indices" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> days waiting for a warmer day sit on the stack (temperatures decreasing). A warmer day pops each colder day and fills in the distance.</p>

<ol><li>While t[top] &lt; x: answer[top] = j − top; pop.</li><li>Push j.</li></ol>

```swift
func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures
    var answer = [Int](repeating: 0, count: t.count)
    var stack: [Int] = []  // indices waiting for a warmer day
    for (j, x) in t.enumerated() {
        while let i = stack.last, t[i] < x {
            answer[i] = j - i
            stack.removeLast()
        }
        stack.append(j)
    }
    return answer
}
```

<p class="dsa-note">The standard monotonic stack template.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Right to left, jumping with known answers" time="O(n)" space="O(1) extra" >}}
<p><b>Idea.</b> go backwards. To find day i's warmer day, start at i + 1; if it isn't warmer, jump straight to its warmer day using answer[j], skipping everything in between.</p>

<ol><li>j = i + 1.</li><li>While t[j] ≤ t[i]: answer[j] == 0 → none; else j += answer[j].</li><li>answer[i] = j − i.</li></ol>

```swift
func dailyTemperatures(_ temperatures: [Int]) -> [Int] {
    let t = temperatures, n = t.count
    var answer = [Int](repeating: 0, count: n)
    for i in stride(from: n - 2, through: 0, by: -1) {
        var j = i + 1
        while j < n && t[j] <= t[i] {
            if answer[j] == 0 { j = n; break }  // none warmer
            j += answer[j]  // jump to j's warmer day
        }
        if j < n { answer[i] = j - i }
    }
    return answer
}
```

<p class="dsa-note">The jumps use the output array as the only memory.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[73,74,75,71,69,72,76,73]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j, t</th><th>Answered</th><th>Stack (temps)</th></tr></thead><tbody><tr><td>0, 73</td><td class=mono></td><td class=mono>73</td></tr><tr><td>1, 74</td><td class=mono>73: 1</td><td class=mono>74</td></tr><tr><td>2, 75</td><td class=mono>74: 1</td><td class=mono>75</td></tr><tr><td>3–4</td><td class=mono></td><td class=mono>75 71 69</td></tr><tr><td>5, 72</td><td class=mono>69: 1, 71: 2</td><td class=mono>75 72</td></tr><tr class="hit"><td>6, 76</td><td class=mono>72: 1, 75: 4</td><td class=mono>76</td></tr><tr><td>7, 73</td><td class=mono></td><td class=mono>76 73 → rest 0 ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan forward</td><td>O(n²)</td><td>O(1)</td><td>Small n</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backward jumps</td><td>O(n)</td><td>O(1) extra</td><td>Space trick</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"How long until something bigger" → <b>stack of indices</b>, answer j − i on pop.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Strictly decreasing (all 0) · equal temperatures (not warmer) · n = 1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/next-greater-element-i/">#496 Next Greater Element I</a> · <a href="/notes/dsa/stacks/online-stock-span/">#901 Online Stock Span</a> · <a href="/notes/dsa/stacks/number-of-visible-people-in-a-queue/">#1944 Number of Visible People in a Queue</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>While t[top] &lt; t[j]: answer[top] = j − top, pop; push j.</p></div></div>
