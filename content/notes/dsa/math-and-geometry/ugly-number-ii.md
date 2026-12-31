---
{
 "title": "Ugly Number II",
 "lc": 264,
 "difficulty": "Medium",
 "tags": [
  "DP",
  "Three pointers",
  "Heap"
 ],
 "chapter": "Math and Geometry",
 "chapterNum": "34",
 "chapterSlug": "math-and-geometry",
 "hue": "blue",
 "subtopic": "Number properties",
 "weight": 10,
 "technique": "Next ugly = min(u[i2]·2, u[i3]·3, u[i5]·5)",
 "description": "Return the n-th ugly number (positive numbers whose only prime factors are 2, 3 and 5), starting 1, 2, 3, 4, 5, 6, 8, …",
 "problem": [
  "Return the n-th ugly number (positive numbers whose only prime factors are 2, 3 and 5), starting 1, 2, 3, 4, 5, 6, 8, …",
  "Every ugly number after 1 is a smaller ugly number times 2, 3 or 5. Keep the sequence and three pointers, one per factor, at the smallest element whose product hasn't been used yet. The next number is the smallest of the three candidates; advance every pointer that produced it, which also removes duplicates like 6 = 2·3 = 3·2."
 ],
 "constraints": [
  "1 ≤ n ≤ 1690."
 ],
 "example": "n = 10 → 12\nn = 1 → 1",
 "exampleNote": "1, 2, 3, 4, 5, 6, 8, 9, 10, 12.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Ugly Number",
  "url": "/notes/dsa/math-and-geometry/ugly-number/"
 },
 "next": {
  "title": "Count Primes",
  "url": "/notes/dsa/math-and-geometry/count-primes/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Test numbers one by one" time="O(answer · log)" space="O(1)" >}}
<p><b>Idea.</b> count upward with the Ugly Number check until n have been found.</p>

<ol><li>x = 0, found = 0.</li><li>x += 1; if ugly(x), found += 1.</li><li>Stop at found == n.</li></ol>

```swift
func nthUglyNumber(_ n: Int) -> Int {
    func ugly(_ x: Int) -> Bool {
        var x = x
        for p in [2, 3, 5] { while x % p == 0 { x /= p } }
        return x == 1
    }
    var x = 0, found = 0
    while found < n {
        x += 1
        if ugly(x) { found += 1 }
    }
    return x
}
```

<p class="dsa-note">The 1690th is 2 123 366 400: far too slow.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Min-heap with a seen set" time="O(n log n)" space="O(n)" >}}
<p><b>Idea.</b> pop the smallest; push its ×2, ×3, ×5 if new. The i-th pop is the i-th ugly number.</p>

<ol><li>Heap = [1].</li><li>n − 1 times: pop x, push 2x, 3x, 5x (skipping seen).</li><li>Return the top.</li></ol>

```swift
func nthUglyNumber(_ n: Int) -> Int {
    var h = Heap<Int> { $0 < $1 }, seen: Set<Int> = [1]
    h.push(1)
    for _ in 1..<n {
        let x = h.pop()!
        for p in [2, 3, 5] where seen.insert(x * p).inserted {
            h.push(x * p)
        }
    }
    return h.top!
}
```

<p class="dsa-note">The seen set stops 6 being pushed twice.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Three pointers" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> i2, i3, i5 point at the next ugly number to multiply by 2, 3, 5. Append the smallest product; advance every pointer that matches it.</p>

<ol><li>u = [1]; i2 = i3 = i5 = 0.</li><li>next = min(u[i2]·2, u[i3]·3, u[i5]·5).</li><li>Advance each pointer whose product == next.</li></ol>

```swift
func nthUglyNumber(_ n: Int) -> Int {
    var u = [1], i2 = 0, i3 = 0, i5 = 0
    while u.count < n {
        let a = u[i2] * 2, b = u[i3] * 3, c = u[i5] * 5
        let next = min(a, b, c)
        u.append(next)
        if next == a { i2 += 1 }  // advance all that match
        if next == b { i3 += 1 }
        if next == c { i5 += 1 }
    }
    return u[n - 1]
}
```

<p class="dsa-note">Like merging three sorted lists derived from u itself.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">n = 10 · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Candidates ×2, ×3, ×5</th><th>next</th><th>Advanced</th></tr></thead><tbody><tr><td>2, 3, 5</td><td>2</td><td>i2</td></tr><tr><td>4, 3, 5</td><td>3</td><td>i3</td></tr><tr><td>4, 6, 5</td><td>4</td><td>i2</td></tr><tr><td>6, 6, 5</td><td>5</td><td>i5</td></tr><tr><td>6, 6, 10</td><td>6</td><td>i2, i3</td></tr><tr><td>8, 9, 10</td><td>8, then 9, 10</td><td>…</td></tr><tr class="hit"><td>12, 12, 15</td><td>12 ✓</td><td>i2, i3</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Test each</td><td>O(ans·log)</td><td>O(1)</td><td>Brute force</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Heap + set</td><td>O(n log n)</td><td>O(n)</td><td>Generalises</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Three pointers</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Generate numbers <b>closed under multiplying by a few factors</b> in order → one pointer per factor.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>n = 1 → 1 · duplicate products (advance all matching pointers).</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/math-and-geometry/ugly-number/">#263 Ugly Number</a> · #313 Super Ugly Number · <a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>next = min(u[i2]·2, u[i3]·3, u[i5]·5); bump all that match.</p></div></div>
