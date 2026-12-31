---
{
 "title": "Design a Food Rating System",
 "lc": 2353,
 "difficulty": "Medium",
 "tags": [
  "Heap per group",
  "Lazy deletion",
  "Hash map"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Complex system design",
 "weight": 15,
 "technique": "Push a fresh entry on every change; skip stale tops",
 "description": "Built from foods, cuisines and ratings. changeRating(food, newRating) updates a rating; highestRated(cuisine) returns the cuisine's highest-rated food, tie",
 "problem": [
  "Built from foods, cuisines and ratings. changeRating(food, newRating) updates a rating; highestRated(cuisine) returns the cuisine's highest-rated food, ties → the lexicographically smaller name.",
  "Each cuisine needs its maximum while ratings change. Keep a max-heap per cuisine and never edit it: on a change, push the new (rating, name). On a query, pop tops whose rating no longer matches the current one."
 ],
 "constraints": [
  "1 ≤ n ≤ 2 · 10⁴; up to 2 · 10⁴ calls; names are unique."
 ],
 "example": "korean:   kimchi 9, bulgogi 7\njapanese: miso 12, sushi 8, ramen 14\ngreek:    moussaka 15\ntop(korean)   → kimchi\ntop(japanese) → ramen\nsushi = 16 → top(japanese) = sushi\nramen = 16 → top(japanese) = ramen",
 "exampleNote": "16 ties; \"ramen\" &lt; \"sushi\".",
 "approachCount": 2,
 "best": {
  "time": "O(log n) amortised",
  "space": "O(n + changes)"
 },
 "prev": {
  "title": "Design Twitter",
  "url": "/notes/dsa/data-structure-design/design-twitter/"
 },
 "next": {
  "title": "Range Module",
  "url": "/notes/dsa/data-structure-design/range-module/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan the cuisine's foods on each query" time="query O(k), change O(1)" space="O(n)" >}}
<p><b>Idea.</b> keep rating and cuisine per food, plus a list of foods per cuisine; a query scans the list.</p>

<ol><li>change: rating[food] = new.</li><li>query: the best (rating desc, name asc) in foodsIn[cuisine].</li></ol>

```swift
class FoodRatings {
    private var rating: [String: Int] = [:]
    private var foodsIn: [String: [String]] = [:]
    init(_ foods: [String], _ cuisines: [String], _ ratings: [Int]) {
        for i in foods.indices {
            rating[foods[i]] = ratings[i]
            foodsIn[cuisines[i], default: []].append(foods[i])
        }
    }
    func changeRating(_ food: String, _ newRating: Int) {
        rating[food] = newRating
    }
    func highestRated(_ cuisine: String) -> String {
        foodsIn[cuisine]!.min { a, b in
            rating[a]! != rating[b]! ? rating[a]! > rating[b]! : a < b
        }!
    }
}
```

<p class="dsa-note">k = foods in that cuisine.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Max-heap per cuisine with lazy deletion" time="O(log n) amortised" space="O(n + changes)" >}}
<p><b>Idea.</b> each change pushes a new (rating, name) and leaves the old entry behind. An entry is stale when its rating differs from rating[name]; queries pop stale tops first.</p>

<ol><li>Order: rating desc, then name asc.</li><li>change: rating[food] = new; push (new, food).</li><li>query: pop while top's rating ≠ rating[name]; return top's name.</li></ol>

```swift
class FoodRatings {
    private var rating: [String: Int] = [:]
    private var cuisineOf: [String: String] = [:]
    private var best: [String: Heap<(Int, String)>] = [:]
    init(_ foods: [String], _ cuisines: [String], _ ratings: [Int]) {
        for i in foods.indices {
            rating[foods[i]] = ratings[i]
            cuisineOf[foods[i]] = cuisines[i]
            push(foods[i])
        }
    }
    func changeRating(_ food: String, _ newRating: Int) {
        rating[food] = newRating
        push(food)  // the old entry is now stale
    }
    func highestRated(_ cuisine: String) -> String {
        while let t = best[cuisine]!.top, t.0 != rating[t.1] {
            best[cuisine]!.pop()  // stale
        }
        return best[cuisine]!.top!.1
    }
    private func push(_ food: String) {
        let c = cuisineOf[food]!
        if best[c] == nil {
            best[c] = Heap { a, b in a.0 != b.0 ? a.0 > b.0 : a.1 < b.1 }
        }
        best[c]!.push((rating[food]!, food))
    }
}
```

<p class="dsa-note">Every entry is popped at most once, so the cost is amortised.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">japanese only · approach 2 (plus one extra change at the end)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Heap (top first)</th><th>Stale popped</th><th>Returns</th></tr></thead><tbody><tr><td>init</td><td>ramen 14, miso 12, sushi 8</td><td></td><td></td></tr><tr><td>sushi = 16</td><td>sushi 16, ramen 14, …</td><td></td><td>top → sushi</td></tr><tr><td>ramen = 16</td><td>ramen 16, sushi 16, ramen 14, …</td><td></td><td>top → ramen</td></tr><tr class="hit"><td>ramen = 5 (extra)</td><td>ramen 16, sushi 16, …</td><td>ramen 16</td><td>top → sushi ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Scan per query</td><td>O(k) query</td><td>O(n)</td><td>Few foods per cuisine</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap + lazy delete</td><td>O(log n) amortised</td><td>O(n + changes)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Max per group under <b>updates</b> without a sorted set → push new versions, <b>validate on read</b>, discard stale.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Rating changed back to an old value (stale entry looks valid, which is fine) · ties by name · one food per cuisine.</p></div><div class="tk hue-blue"><span class="num">Related</span><p>#1845 Seat Reservation Manager · <a href="/notes/dsa/binary-tree/stock-price-fluctuation/">#2034 Stock Price Fluctuation</a> · <a href="/notes/dsa/data-structure-design/max-stack/">#716 Max Stack</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>change → push (new, name); query → pop while top's rating ≠ current; return top.</p></div></div>
