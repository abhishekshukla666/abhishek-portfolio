---
{
 "title": "Hashing and Frequency Counting",
 "layout": "dsa-chapter",
 "chapterNum": "02",
 "hue": "blue",
 "lead": "Trade memory for speed: a Dictionary or Set answers \"seen it?\" and \"how many?\" in O(1) on average. Five sub-topics: build the table, look things up, count, find a canonical key, and use hashing as bookkeeping in bigger designs. Small integer or letter keys? A plain array beats hashing.",
 "subtopics": [
  {
   "name": "Implementation",
   "id": "implementation",
   "count": 1
  },
  {
   "name": "Lookup and complement",
   "id": "lookup-and-complement",
   "count": 6
  },
  {
   "name": "Frequency counting",
   "id": "frequency-counting",
   "count": 9
  },
  {
   "name": "Canonical keys and bijection",
   "id": "canonical-keys-and-bijection",
   "count": 4
  },
  {
   "name": "Hashing in practice",
   "id": "hashing-in-practice",
   "count": 2
  }
 ],
 "count": 22,
 "description": "Trade memory for speed: a Dictionary or Set answers \"seen it?\" and \"how many?\" in O(1) on average. Five sub-topics: build the table, look things up, count,",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Implementation" id="implementation" ids="design-hashmap" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>you're asked to build the hash table itself.</p></div><div><span class="t-label">Core move</span><p>hash the key to a bucket, chain colliding entries, and grow the table when it gets too full.</p></div></div>

```swift {title="Template"}
let b = slot(key)  // hash % capacity
if let i = buckets[b].firstIndex(
    where: { $0.key == key }) {
    buckets[b][i].value = value
} else {
    buckets[b].append((key, value))
}
```
{{< /pattern >}}

{{< pattern n="2" name="Lookup and complement" id="lookup-and-complement" ids="two-sum,contains-duplicate,contains-duplicate-ii,intersection-of-two-arrays-ii,longest-consecutive-sequence,valid-sudoku" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>"have I seen x before?" or "have I seen the partner target − x?".</p></div><div><span class="t-label">Core move</span><p>a Set or Dictionary of what's been seen, checked <b>before</b> inserting the current element.</p></div></div>

```swift {title="Template"}
var seen: [Int: Int] = [:]  // value → i
for (i, x) in nums.enumerated() {
    if let j = seen[target - x] {
        return [j, i]
    }
    seen[x] = i
}
```
{{< /pattern >}}

{{< pattern n="3" name="Frequency counting" id="frequency-counting" ids="valid-anagram,ransom-note,first-unique-character-in-a-string,maximum-number-of-balloons,number-of-good-pairs,longest-palindrome,determine-if-two-strings-are-close,minimum-deletions-to-make-character-frequencies-unique,number-of-good-ways-to-split-a-string" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>the answer depends on <b>how many times</b> each value occurs, not where.</p></div><div><span class="t-label">Core move</span><p>count into a Dictionary (or a 26-slot array for letters), then compare or scan the counts.</p></div></div>

```swift {title="Template"}
var count = [Int](repeating: 0, count: 26)
for c in s.utf8 {
    count[Int(c) - 97] += 1
}
// compare, spend or scan the counts
```
{{< /pattern >}}

{{< pattern n="4" name="Canonical keys and bijection" id="canonical-keys-and-bijection" ids="isomorphic-strings,word-pattern,group-anagrams,group-shifted-strings" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>items that are "the same up to" a reordering or shift, or a required one-to-one mapping.</p></div><div><span class="t-label">Core move</span><p>compute a key the transformation doesn't change and group by it; for a bijection, check both directions.</p></div></div>

```swift {title="Template"}
let groups = Dictionary(grouping: strs) {
    String($0.sorted())  // canonical key
}
return Array(groups.values)
```
{{< /pattern >}}

{{< pattern n="5" name="Hashing in practice" id="hashing-in-practice" ids="encode-and-decode-tinyurl,number-of-matching-subsequences" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>a small system or a batch of queries where maps do the bookkeeping.</p></div><div><span class="t-label">Core move</span><p>maps from IDs to data and back, or buckets keyed by what each item is waiting for.</p></div></div>

```swift {title="Template"}
var codeToURL: [String: String] = [:]
var urlToCode: [String: String] = [:]
// or: waiting[letter] = [items needing it]
```
{{< /pattern >}}
