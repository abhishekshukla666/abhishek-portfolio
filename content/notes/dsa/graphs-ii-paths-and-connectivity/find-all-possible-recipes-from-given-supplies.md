---
{
 "title": "Find All Possible Recipes from Given Supplies",
 "lc": 2115,
 "difficulty": "Medium",
 "tags": [
  "Topological sort",
  "Hash map"
 ],
 "chapter": "Graphs II: Paths and Connectivity",
 "chapterNum": "24",
 "chapterSlug": "graphs-ii-paths-and-connectivity",
 "hue": "amber",
 "subtopic": "Topological sort",
 "weight": 3,
 "technique": "Ingredients unlock recipes; recipes become ingredients",
 "description": "recipes[i] needs every string in ingredients[i]. You start with unlimited supplies, and a recipe you can make becomes an ingredient too. Return all recipes",
 "problem": [
  "recipes[i] needs every string in ingredients[i]. You start with unlimited supplies, and a recipe you can make becomes an ingredient too. Return all recipes you can make, in any order.",
  "Each recipe waits for a number of ingredients. Treat supplies as the starting queue: whenever an item becomes available, every recipe using it has one fewer missing ingredient, and a recipe with none missing is made and becomes available itself."
 ],
 "constraints": [
  "1 ≤ recipes ≤ 100; ingredient lists ≤ 100; names are unique."
 ],
 "example": "recipes = [bread, sandwich, burger]\nbread:    yeast, flour\nsandwich: bread, meat\nburger:   sandwich, meat, bread\nsupplies = [yeast, flour, meat]\n→ [bread, sandwich, burger]",
 "exampleNote": "A recipe stuck in a cycle with another recipe is never made.",
 "approachCount": 2,
 "best": {
  "time": "O(R + I + S)",
  "space": "O(R + I)"
 },
 "prev": {
  "title": "Parallel Courses",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/parallel-courses/"
 },
 "next": {
  "title": "Course Schedule IV",
  "url": "/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-iv/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Repeat passes until nothing new is made" time="O(R² · I)" space="O(R + S)" >}}
<p><b>Idea.</b> keep a set of what you have; sweep over the recipes making any whose ingredients are all available. Stop when a sweep makes nothing.</p>

<ol><li>have = Set(supplies).</li><li>Sweep: unmade recipe with all ingredients in have → make it.</li><li>Repeat until no progress.</li></ol>

```swift
func findAllRecipes(_ recipes: [String], _ ingredients: [[String]],
                    _ supplies: [String]) -> [String] {
    var have = Set(supplies), out: [String] = []
    var made = [Bool](repeating: false, count: recipes.count)
    var progress = true
    while progress {
        progress = false
        for i in recipes.indices
        where !made[i] && ingredients[i].allSatisfy(have.contains) {
            made[i] = true; have.insert(recipes[i])
            out.append(recipes[i]); progress = true
        }
    }
    return out
}
```

<p class="dsa-note">Up to R sweeps of R recipes.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Kahn: count missing ingredients" time="O(R + I + S)" space="O(R + I)" >}}
<p><b>Idea.</b> need[i] = number of ingredients recipe i still lacks; usedBy[x] = recipes needing x. Pop available items from a queue seeded with the supplies; when a recipe's need hits 0 it's made and queued.</p>

<ol><li>need[i] = ingredients[i].count; usedBy[x].append(i).</li><li>Queue supplies; pop x → need[i] −= 1 for i in usedBy[x].</li><li>need 0 → output, queue the recipe.</li></ol>

```swift
func findAllRecipes(_ recipes: [String], _ ingredients: [[String]],
                    _ supplies: [String]) -> [String] {
    var need = ingredients.map(\.count)  // still missing
    var usedBy: [String: [Int]] = [:]
    for (i, list) in ingredients.enumerated() {
        for x in list { usedBy[x, default: []].append(i) }
    }
    var q = supplies, head = 0, out: [String] = []
    while head < q.count {
        let x = q[head]; head += 1
        for i in usedBy[x] ?? [] {
            need[i] -= 1
            if need[i] == 0 { out.append(recipes[i]); q.append(recipes[i]) }
        }
    }
    return out
}
```

<p class="dsa-note">Each ingredient link is processed once.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2 (need: bread 2, sandwich 2, burger 3)</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Pop</th><th>Needs after</th><th>Made</th></tr></thead><tbody><tr><td>yeast, flour</td><td>bread 0</td><td>bread</td></tr><tr><td>meat</td><td>sandwich 1, burger 2</td><td></td></tr><tr><td>bread</td><td>sandwich 0, burger 1</td><td>sandwich</td></tr><tr class="hit"><td>sandwich</td><td>burger 0</td><td>burger ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Repeated passes</td><td>O(R² · I)</td><td>O(R + S)</td><td>Small input</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Kahn on needs</td><td>O(R + I + S)</td><td>O(R + I)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Items become available once <b>all</b> their inputs are → count missing inputs and run <b>Kahn</b> from what you start with.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Recipes depending on each other in a cycle · ingredient never supplied · duplicate supply names.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-ii/">#210 Course Schedule II</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/find-eventual-safe-states/">#802 Find Eventual Safe States</a> · <a href="/notes/dsa/graphs-ii-paths-and-connectivity/course-schedule-iv/">#1462 Course Schedule IV</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>need[i] = missing count; BFS from supplies; need 0 → make and enqueue.</p></div></div>
