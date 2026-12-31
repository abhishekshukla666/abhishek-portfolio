---
{
 "title": "Letter Combinations of a Phone Number",
 "lc": 17,
 "difficulty": "Medium",
 "tags": [
  "Backtracking",
  "Cartesian product"
 ],
 "chapter": "Backtracking",
 "chapterNum": "15",
 "chapterSlug": "backtracking",
 "hue": "purple",
 "subtopic": "Permutations",
 "weight": 10,
 "technique": "One letter per digit, every mix",
 "description": "Given digits 2–9, return every string the digits could spell on a phone keypad (2 = abc, …, 9 = wxyz).",
 "problem": [
  "Given digits 2–9, return every string the digits could spell on a phone keypad (2 = abc, …, 9 = wxyz).",
  "One choice per digit: the answer is the Cartesian product of the digits' letter groups."
 ],
 "constraints": [
  "0 ≤ digits ≤ 4.",
  "Empty input → []."
 ],
 "example": "\"23\" → ad ae af bd be bf\n       cd ce cf\n\"\"   → []\n\"2\"  → a b c",
 "exampleNote": "Up to 4⁴ = 256 strings.",
 "approachCount": 2,
 "best": {
  "time": "O(n · 4ⁿ)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Permutations II",
  "url": "/notes/dsa/backtracking/permutations-ii/"
 },
 "next": {
  "title": "Generate Parentheses",
  "url": "/notes/dsa/backtracking/generate-parentheses/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Build level by level" time="O(n · 4ⁿ)" space="O(n · 4ⁿ)" >}}
<p><b>Idea.</b> start with [""]; for each digit, extend every string with each of its letters.</p>

<ol><li>result = [""].</li><li>result = result × letters(digit).</li></ol>

```swift
func letterCombinations(_ digits: String) -> [String] {
    guard !digits.isEmpty else { return [] }
    let keys: [Character: String] = [
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"]
    var result = [""]
    for d in digits {
        result = result.flatMap { p in keys[d]!.map { p + String($0) } }
    }
    return result
}
```

<p class="dsa-note">A breadth-first expansion.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Backtracking over positions" time="O(n · 4ⁿ)" space="O(n)" >}}
<p><b>Idea.</b> position i takes each letter of digits[i] in turn, then recurse on i + 1.</p>

<ol><li>i == n → record.</li><li>For ch in letters: append, recurse, removeLast.</li></ol>

```swift
func letterCombinations(_ digits: String) -> [String] {
    guard !digits.isEmpty else { return [] }
    let keys: [Character: String] = [
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"]
    let d = Array(digits)
    var result: [String] = [], path: [Character] = []
    func backtrack(_ i: Int) {
        if i == d.count { result.append(String(path)); return }
        for ch in keys[d[i]]! {
            path.append(ch)
            backtrack(i + 1)
            path.removeLast()
        }
    }
    backtrack(0)
    return result
}
```

<p class="dsa-note">Only one partial string in memory.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono"><code>"23"</code> · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>i</th><th>path</th><th>Branches</th></tr></thead><tbody><tr><td>0</td><td></td><td>a, b, c</td></tr><tr><td>1</td><td>a</td><td>d, e, f → ad ae af</td></tr><tr><td>1</td><td>b</td><td>→ bd be bf</td></tr><tr class="hit"><td>1</td><td>c</td><td>→ cd ce cf ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Level by level</td><td>O(n · 4ⁿ)</td><td>O(n · 4ⁿ)</td><td>Iterative</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Backtracking</td><td>O(n · 4ⁿ)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>One choice from each of several groups → <b>Cartesian product</b> by backtracking.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Empty string · 7 and 9 have four letters.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/backtracking/generate-parentheses/">#22 Generate Parentheses</a> · <a href="/notes/dsa/backtracking/subsets/">#78 Subsets</a> · #401 Binary Watch</p></div><div class="tk hue-green"><span class="num">In one line</span><p>bt(i): if i == n record; for ch in keys[d[i]] { append; bt(i + 1); remove }.</p></div></div>
