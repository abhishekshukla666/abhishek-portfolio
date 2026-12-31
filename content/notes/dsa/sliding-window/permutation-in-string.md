---
{
 "title": "Permutation in String",
 "lc": 567,
 "difficulty": "Medium",
 "tags": [
  "Window",
  "Never over budget"
 ],
 "chapter": "Sliding Window",
 "chapterNum": "05",
 "chapterSlug": "sliding-window",
 "hue": "blue",
 "subtopic": "Fixed size window",
 "weight": 5,
 "technique": "Spend counts, shrink on overspend",
 "description": "Does s2 contain a permutation of s1 as a substring?",
 "problem": [
  "Does <code>s2</code> contain a permutation of <code>s1</code> as a substring?",
  "Like a shopping list of letters: walk along s2 buying letters; if you ever buy more of a letter than the list allows, give back letters from the left until you're within budget."
 ],
 "constraints": [
  "1 ≤ |s1|, |s2| ≤ 10⁴; lowercase letters.",
  "Same question as Find All Anagrams, but stop at the first hit."
 ],
 "example": "s1 = \"ab\", s2 = \"eidbaooo\" → true\n  (\"ba\")\ns1 = \"ab\", s2 = \"eidboaoo\" → false",
 "exampleNote": "In the second case b and a are separated by o.",
 "approachCount": 3,
 "best": {
  "time": "O(n)",
  "space": "O(1)"
 },
 "prev": {
  "title": "Find All Anagrams in a String",
  "url": "/notes/dsa/sliding-window/find-all-anagrams-in-a-string/"
 },
 "next": {
  "title": "Maximum Points You Can Obtain from Cards",
  "url": "/notes/dsa/sliding-window/maximum-points-you-can-obtain-from-cards/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Sort each window" time="O(n · m log m)" space="O(m)" >}}
<p><b>Idea.</b> a window is a permutation of s1 if the sorted letters match.</p>

<ol><li>Sort s1.</li><li>For each window of length m: sort and compare.</li></ol>

```swift
func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), target = s1.utf8.sorted(), m = target.count
    guard a.count >= m else { return false }
    return (0...(a.count - m)).contains {
        a[$0..<($0 + m)].sorted() == target
    }
}
```

<p class="dsa-note">Same brute force as Find All Anagrams.</p>
{{< /approach >}}

{{< approach n="2" kind="Better" hue="amber" title="Fixed window, compare counts" time="O(26 · n)" space="O(1)" >}}
<p><b>Idea.</b> slide a window of length m with 26 counts and compare to s1's counts.</p>

<ol><li>Entering letter +1, leaving letter −1.</li><li>Counts equal → true.</li></ol>

```swift
func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), m = s1.utf8.count
    var need = [Int](repeating: 0, count: 26), window = need
    for c in s1.utf8 { need[Int(c) - 97] += 1 }
    for i in a.indices {
        window[Int(a[i]) - 97] += 1
        if i >= m { window[Int(a[i - m]) - 97] -= 1 }
        if window == need { return true }
    }
    return false
}
```

<p class="dsa-note">The direct fixed-window answer.</p>
{{< /approach >}}

{{< approach n="3" kind="Optimal" hue="green" title="Spend a budget, shrink on overspend" time="O(n)" space="O(1)" >}}
<p><b>Idea.</b> need[c] is how many more c's the window may take. Take a[r]; while need for that letter is negative, give letters back from the left. A window that never overspends and reaches length m is a permutation.</p>

<ol><li>need[a[r]] −= 1.</li><li>While it's &lt; 0: need[a[l]] += 1; l += 1.</li><li>r − l + 1 == m → true.</li></ol>

```swift
func checkInclusion(_ s1: String, _ s2: String) -> Bool {
    let a = Array(s2.utf8), m = s1.utf8.count
    var need = [Int](repeating: 0, count: 26)
    for c in s1.utf8 { need[Int(c) - 97] += 1 }
    var l = 0
    for r in a.indices {
        let c = Int(a[r]) - 97
        need[c] -= 1
        while need[c] < 0 {  // overspent on c: give back
            need[Int(a[l]) - 97] += 1
            l += 1
        }
        if r - l + 1 == m { return true }
    }
    return false
}
```

<p class="dsa-note">No comparisons at all.</p><p class="dsa-why"><b>Why length m means success:</b> the window never holds more of any letter than s1 has. If it holds m letters in total, it must hold exactly s1's letters.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">s1 = <code>"ab"</code>, s2 = <code>"eidbaooo"</code> · approach 3</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>r</th><th>Letter</th><th>Overspent?</th><th>l after</th><th>Length</th></tr></thead><tbody><tr><td>0</td><td>e</td><td>yes (not in s1)</td><td>1</td><td>0</td></tr><tr><td>1</td><td>i</td><td>yes</td><td>2</td><td>0</td></tr><tr><td>2</td><td>d</td><td>yes</td><td>3</td><td>0</td></tr><tr><td>3</td><td>b</td><td>no</td><td>3</td><td>1</td></tr><tr class="hit"><td>4</td><td>a</td><td>no</td><td>3</td><td>2 = m → true ✓</td></tr></tbody></table></div>

<p class="dsa-note">Letters not in s1 empty the window immediately.</p>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Sort each window</td><td>O(n · m log m)</td><td>O(m)</td><td>Opening answer</td></tr><tr><td><span class="dsa-dot hue-amber"></span>Compare counts</td><td>O(26 · n)</td><td>O(1)</td><td>Direct fixed window</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Budget + shrink</td><td>O(n)</td><td>O(1)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Contains a permutation of p" → spend p's letter budget; <b>shrink on overspend</b>; length |p| means found.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>|s1| &gt; |s2| → false · letters not in s1 reset the window · repeated letters in s1.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/sliding-window/find-all-anagrams-in-a-string/">#438 Find All Anagrams in a String</a> · <a href="/notes/dsa/sliding-window/minimum-window-substring/">#76 Minimum Window Substring</a> · <a href="/notes/dsa/sliding-window/longest-substring-without-repeating-characters/">#3 Longest Substring Without Repeating Characters</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>need = counts of s1. For each r: need[a[r]]−−; while it's < 0, need[a[l]]++, l++. If r − l + 1 == m → true.</p></div></div>
