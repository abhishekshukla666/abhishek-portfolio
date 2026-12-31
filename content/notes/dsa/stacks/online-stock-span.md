---
{
 "title": "Online Stock Span",
 "lc": 901,
 "difficulty": "Medium",
 "tags": [
  "Monotonic stack",
  "Design",
  "Online"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Monotonic stack",
 "weight": 25,
 "technique": "Absorb smaller days' spans",
 "description": "next(price) returns today's span: the number of consecutive days, ending today, whose price was ≤ today's.",
 "problem": [
  "next(price) returns today's span: the number of consecutive days, ending today, whose price was ≤ today's.",
  "Once a day is beaten, it never matters again by itself: fold its span into today's and forget it."
 ],
 "constraints": [
  "1 ≤ price ≤ 10⁵; up to 10⁴ calls."
 ],
 "example": "prices 100 80 60 70 60 75 85\nspans    1  1  1  2  1  4  6",
 "exampleNote": "75 covers 60, 70, 60 and itself.",
 "approachCount": 2,
 "best": {
  "time": "Amortised O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Next Greater Element II",
  "url": "/notes/dsa/stacks/next-greater-element-ii/"
 },
 "next": {
  "title": "Buildings With an Ocean View",
  "url": "/notes/dsa/stacks/buildings-with-an-ocean-view/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Store all prices, count backwards" time="O(n) per call" space="O(n)" >}}
<p><b>Idea.</b> walk back from today while prices are ≤ today's.</p>

<ol><li>Append price.</li><li>Count back while ≤ price.</li></ol>

```swift
class StockSpanner {
    private var prices: [Int] = []
    func next(_ price: Int) -> Int {
        prices.append(price)
        var span = 0
        for p in prices.reversed() {
            if p > price { break }
            span += 1
        }
        return span
    }
}
```

<p class="dsa-note">A rising series makes every call scan everything.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack of (price, span)" time="Amortised O(1)" space="O(n)" >}}
<p><b>Idea.</b> the stack holds strictly decreasing prices, each with how many days it already covers. Today pops every price ≤ it and adds their spans to its own.</p>

<ol><li>span = 1.</li><li>While top.price ≤ price: span += pop.span.</li><li>Push (price, span).</li></ol>

```swift
class StockSpanner {
    private var stack: [(price: Int, span: Int)] = []
    func next(_ price: Int) -> Int {
        var span = 1
        while let top = stack.last, top.price <= price {
            span += top.span  // absorb the beaten days
            stack.removeLast()
        }
        stack.append((price, span))
        return span
    }
}
```

<p class="dsa-note">Each day is pushed and popped once in total.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>price</th><th>Absorbed</th><th>span</th><th>Stack</th></tr></thead><tbody><tr><td>100, 80, 60</td><td></td><td>1, 1, 1</td><td>100 80 60</td></tr><tr><td>70</td><td>60 (1)</td><td>2</td><td>100 80 70</td></tr><tr><td>60</td><td></td><td>1</td><td>… 70 60</td></tr><tr><td>75</td><td>60 (1), 70 (2)</td><td>4</td><td>100 80 75</td></tr><tr class="hit"><td>85</td><td>75 (4), 80 (1)</td><td>6 ✓</td><td>100 85</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Count back</td><td>O(n) / call</td><td>O(n)</td><td>Simple</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>(price, span) stack</td><td>O(1) amortised</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Streaming "how far back until something bigger" → <b>stack that stores spans</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Equal prices (≤ counts) · always rising · always falling.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/stacks/daily-temperatures/">#739 Daily Temperatures</a> · <a href="/notes/dsa/stacks/min-stack/">#155 Min Stack</a> · <a href="/notes/dsa/stacks/next-greater-element-i/">#496 Next Greater Element I</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>span = 1; while top.price ≤ price: span += pop.span; push (price, span).</p></div></div>
