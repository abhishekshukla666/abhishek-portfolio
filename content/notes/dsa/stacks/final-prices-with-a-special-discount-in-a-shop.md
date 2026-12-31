---
{
 "title": "Final Prices With a Special Discount in a Shop",
 "lc": 1475,
 "difficulty": "Easy",
 "tags": [
  "Monotonic stack",
  "Next smaller"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 22,
 "technique": "Next smaller-or-equal to the right",
 "description": "Item i gets a discount equal to prices[j] for the first j > i with prices[j] ≤ prices[i] (none → no discount). Return the final prices.",
 "problem": [
  "Item i gets a discount equal to prices[j] for the first j &gt; i with prices[j] ≤ prices[i] (none → no discount). Return the final prices.",
  "This is \"next smaller or equal element\": the mirror of next greater, so the stack is increasing."
 ],
 "constraints": [
  "1 ≤ n ≤ 500; 1 ≤ prices ≤ 1000."
 ],
 "example": "[8, 4, 6, 2, 3] → [4, 2, 4, 2, 3]\n[1, 2, 3, 4, 5] → [1, 2, 3, 4, 5]\n[10, 1, 1, 6]   → [9, 0, 1, 6]",
 "exampleNote": "Equal counts: the first 1 is discounted by the second 1.",
 "approachCount": 2,
 "best": {
  "time": "O(n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Next Greater Element I",
  "url": "/notes/dsa/stacks/next-greater-element-i/"
 },
 "next": {
  "title": "Daily Temperatures",
  "url": "/notes/dsa/stacks/daily-temperatures/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan right for each item" time="O(n²)" space="O(1) extra" >}}
<p><b>Idea.</b> for each i, find the first later price ≤ it.</p>

<ol><li>For i: first j &gt; i with prices[j] ≤ prices[i].</li><li>Subtract it (or 0).</li></ol>

```swift
func finalPrices(_ prices: [Int]) -> [Int] {
    prices.indices.map { i in
        let d = prices[(i + 1)...].first { $0 <= prices[i] }
        return prices[i] - (d ?? 0)
    }
}
```

<p class="dsa-note">Fine at n = 500.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of indices waiting for a discount" time="O(n)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds items not yet discounted (increasing prices). A price ≤ the top's price is that item's discount.</p>

<ol><li>While prices[top] ≥ p: result[top] −= p; pop.</li><li>Push j.</li></ol>

```swift
func finalPrices(_ prices: [Int]) -> [Int] {
    var result = prices
    var stack: [Int] = []  // indices still undiscounted
    for (j, p) in prices.enumerated() {
        while let i = stack.last, prices[i] >= p {
            result[i] -= p
            stack.removeLast()
        }
        stack.append(j)
    }
    return result
}
```

<p class="dsa-note">Popping on ≥ (not &gt;) is what makes equal prices count.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>[8, 4, 6, 2, 3]</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>j, p</th><th>Discounted</th><th>Stack (prices)</th></tr></thead><tbody><tr><td>0, 8</td><td></td><td>8</td></tr><tr><td>1, 4</td><td>8 → 4</td><td>4</td></tr><tr><td>2, 6</td><td></td><td>4 6</td></tr><tr><td>3, 2</td><td>6 → 4, 4 → 2</td><td>2</td></tr><tr class="hit"><td>4, 3</td><td></td><td>2 3 → [4, 2, 4, 2, 3] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan right</td><td>O(n²)</td><td>O(1)</td><td>Small n</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Increasing stack</td><td>O(n)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"First later value ≤ me" → <b>increasing stack</b>, pop on ≥.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>All increasing (no discounts) · equal prices · single item.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/next-greater-element-i/">#496 Next Greater Element I</a> · <a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a> · <a href="/notes/dsa/stacks/largest-rectangle-in-histogram/">#84 Largest Rectangle in Histogram</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>While prices[top] ≥ p: result[top] −= p, pop; push j.</p></div></div>
