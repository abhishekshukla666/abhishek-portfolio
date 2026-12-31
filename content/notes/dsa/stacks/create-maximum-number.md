---
{
 "title": "Create Maximum Number",
 "lc": 321,
 "difficulty": "Hard",
 "tags": [
  "Monotonic stack",
  "Greedy merge"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 40,
 "technique": "Best i from one, k − i from the other, merge",
 "description": "Pick k digits in total from two digit arrays, keeping each array's relative order, to form the largest possible number. Return its digits.",
 "problem": [
  "Pick k digits in total from two digit arrays, keeping each array's relative order, to form the largest possible number. Return its digits.",
  "Split k into i digits from nums1 and k − i from nums2. Each part is \"largest subsequence of length t\" (a monotonic stack), then merge the two greedily. Try every split."
 ],
 "constraints": [
  "m, n ≤ 500; k ≤ m + n."
 ],
 "example": "nums1 = [3, 4, 6, 5]\nnums2 = [9, 1, 2, 5, 8, 3]\nk = 5 → [9, 8, 6, 5, 3]",
 "exampleNote": "2 digits from nums1 (6 5) and 3 from nums2 (9 8 3).",
 "approachCount": 2,
 "best": {
  "time": "O(k · (m + n)²) worst",
  "space": "O(m + n)"
 },
 "prev": {
  "title": "Number of Visible People in a Queue",
  "url": "/notes/dsa/stacks/number-of-visible-people-in-a-queue/"
 },
 "next": null
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Splits + window-max picking" time="O(k · (m + n) · k)" space="O(k)" >}}
<p><b>Idea.</b> to pick t digits, choose each digit as the largest one that still leaves enough digits after it. Merge by always taking from the lexicographically larger remainder.</p>

<ol><li>For each position: max in nums[start … count − remaining].</li><li>Merge: compare the remaining slices.</li><li>Keep the best over all splits.</li></ol>

```swift
func maxNumber(_ nums1: [Int], _ nums2: [Int],
               _ k: Int) -> [Int] {
    func pick(_ nums: [Int], _ t: Int) -> [Int] {
        var out: [Int] = [], start = 0
        for remaining in stride(from: t, to: 0, by: -1) {
            var best = start  // leftmost max in the window
            for j in start...(nums.count - remaining)
            where nums[j] > nums[best] { best = j }
            out.append(nums[best]); start = best + 1
        }
        return out
    }
    func merge(_ a: [Int], _ b: [Int]) -> [Int] {
        var a = a[...], b = b[...], out: [Int] = []
        while !a.isEmpty || !b.isEmpty {
            if a.lexicographicallyPrecedes(b) {
                out.append(b.removeFirst())
            } else {
                out.append(a.removeFirst())
            }
        }
        return out
    }
    var best: [Int] = []
    for i in max(0, k - nums2.count)...min(k, nums1.count) {
        let c = merge(pick(nums1, i), pick(nums2, k - i))
        if best.lexicographicallyPrecedes(c) { best = c }
    }
    return best
}
```

<p class="dsa-note">Picking rescans a window for every digit.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Splits + monotonic-stack picking" time="O(k · (m + n)²) worst" space="O(m + n)" >}}
<p><b>Idea.</b> the largest subsequence of length t is Remove K Digits in reverse: pop smaller digits while you may still drop (count − t of them).</p>

<ol><li>pick: while drop &gt; 0 and top &lt; x: pop.</li><li>Take the first t.</li><li>Same merge and loop over splits.</li></ol>

```swift
func maxNumber(_ nums1: [Int], _ nums2: [Int],
               _ k: Int) -> [Int] {
    func pick(_ nums: [Int], _ t: Int) -> [Int] {
        var stack: [Int] = [], drop = nums.count - t
        for x in nums {
            while drop > 0, let top = stack.last, top < x {
                stack.removeLast(); drop -= 1
            }
            stack.append(x)
        }
        return Array(stack.prefix(t))
    }
    func merge(_ a: [Int], _ b: [Int]) -> [Int] {
        var a = a[...], b = b[...], out: [Int] = []
        while !a.isEmpty || !b.isEmpty {
            // take from whichever remainder is larger
            if a.lexicographicallyPrecedes(b) {
                out.append(b.removeFirst())
            } else {
                out.append(a.removeFirst())
            }
        }
        return out
    }
    var best: [Int] = []
    for i in max(0, k - nums2.count)...min(k, nums1.count) {
        let c = merge(pick(nums1, i), pick(nums2, k - i))
        if best.lexicographicallyPrecedes(c) { best = c }
    }
    return best
}
```

<p class="dsa-note">Picking becomes O(n); the merge's slice comparisons dominate.</p><p class="dsa-why"><b>Why compare whole remainders in merge:</b> with equal front digits, the side whose following digits are larger must go first. [6, 7] and [6, 0, 4] merge to [6, 7, 6, 0, 4], not [6, 6, 7, 0, 4].</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example, split i = 2 · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Step</th><th>Result</th></tr></thead><tbody><tr><td>pick(nums1, 2)</td><td class=mono>drop 2: 3 popped by 4, 4 popped by 6 → [6, 5]</td></tr><tr><td>pick(nums2, 3)</td><td class=mono>drop 3: 1, 2, 5 popped → [9, 8, 3]</td></tr><tr><td>merge</td><td class=mono>[9, 8, 6, 5, 3]</td></tr><tr class="hit"><td>Other splits</td><td class=mono>none larger → [9, 8, 6, 5, 3] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Window max</td><td>Slower picks</td><td>O(k)</td><td>Clear greedy</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Stack picks</td><td>Faster picks</td><td>O(m + n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Largest number from two sequences keeping order → <b>try every split</b>, <b>stack-pick</b> each side, <b>merge by remainders</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>k = m + n (take all) · equal digits at the merge · one array empty.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/remove-k-digits/">#402 Remove K Digits</a> · <a href="/notes/dsa/stacks/remove-duplicate-letters/">#316 Remove Duplicate Letters</a> · <a href="/notes/dsa/queues/find-the-most-competitive-subsequence/">#1673 Find the Most Competitive Subsequence</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>For each i: merge(pick(nums1, i), pick(nums2, k − i)); pick = stack dropping smaller digits; merge by comparing slices.</p></div></div>
