---
{
 "title": "Data Structure Design",
 "layout": "dsa-chapter",
 "chapterNum": "22",
 "hue": "amber",
 "lead": "Design problems ask for a class whose operations each hit a time target. Write down every operation with its required cost, then pick one structure per job and link them: a <b>hash map</b> for lookup, a <b>doubly linked list</b> for O(1) reordering, an <b>array</b> for random access, a <b>heap</b> for \"best so far\", <b>binary search</b> over append-only history for \"as of time t\". When two structures hold the same items, delete lazily with ids instead of searching. <code>Heap&lt;T&gt;</code> is the struct from chapter 19; linked-list nodes use <code>weak var prev</code> to avoid reference cycles.",
 "subtopics": [
  {
   "name": "Rate limiting and counters",
   "id": "rate-limiting-and-counters",
   "count": 2
  },
  {
   "name": "Key-Value stores",
   "id": "key-value-stores",
   "count": 3
  },
  {
   "name": "Randomized design",
   "id": "randomized-design",
   "count": 1
  },
  {
   "name": "History and navigation",
   "id": "history-and-navigation",
   "count": 2
  },
  {
   "name": "Cache design",
   "id": "cache-design",
   "count": 2
  },
  {
   "name": "Frequency structures",
   "id": "frequency-structures",
   "count": 3
  },
  {
   "name": "Complex system design",
   "id": "complex-system-design",
   "count": 5
  }
 ],
 "count": 18,
 "description": "Design problems ask for a class whose operations each hit a time target. Write down every operation with its required cost, then pick one structure per job",
 "cascade": {
  "layout": "dsa-problem"
 }
}
---

{{< pattern n="1" name="Rate limiting and counters" id="rate-limiting-and-counters" ids="logger-rate-limiter,design-hit-counter" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>"once per T seconds", "hits in the last T seconds".</p></div><div><span class="t-label">Core move</span><p>store the next allowed time per key, or a queue of timestamps whose expired front is dropped.</p></div></div>

```swift {title="Template"}
var q: [Int] = [], head = 0
func record(_ t: Int) { q.append(t) }
func count(at t: Int) -> Int {
    while head < q.count,
          q[head] <= t - window {
        head += 1  // expired
    }
    return q.count - head
}
```
{{< /pattern >}}

{{< pattern n="2" name="Key-Value stores" id="key-value-stores" ids="time-based-key-value-store,snapshot-array,encode-and-decode-strings" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>values that change over time and are read "as of" a version, or data that must survive a round trip.</p></div><div><span class="t-label">Core move</span><p>append (version, value) per key, then binary-search the last version ≤ the query; frame strings with their length.</p></div></div>

```swift {title="Template"}
// last entry with time <= t
var lo = 0, hi = h.count
while lo < hi {
    let mid = (lo + hi) / 2
    if h[mid].time <= t { lo = mid + 1 }
    else { hi = mid }
}
let ans = lo == 0 ? nil : h[lo - 1]
```
{{< /pattern >}}

{{< pattern n="3" name="Randomized design" id="randomized-design" ids="insert-delete-getrandom-o-1" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>O(1) insert and delete plus a uniformly random element.</p></div><div><span class="t-label">Core move</span><p>array for the elements, map from value to index, delete by moving the last element into the hole.</p></div></div>

```swift {title="Template"}
let i = pos[val]!, last = vals.last!
vals[i] = last; pos[last] = i
vals.removeLast(); pos[val] = nil
vals.randomElement()  // O(1)
```
{{< /pattern >}}

{{< pattern n="4" name="History and navigation" id="history-and-navigation" ids="design-browser-history,design-a-text-editor" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>back/forward, undo/redo, or edits at a cursor.</p></div><div><span class="t-label">Core move</span><p>an array with a cursor and an end marker, or two stacks split at the cursor.</p></div></div>

```swift {title="Template"}
var left: [Character] = []   // before
var right: [Character] = []  // after, reversed
// move the cursor left by one:
right.append(left.removeLast())
// type at the cursor:
left.append(c)
```
{{< /pattern >}}

{{< pattern n="5" name="Cache design" id="cache-design" ids="lru-cache,lfu-cache" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>fixed capacity with eviction by recency (LRU) or by use count (LFU), all O(1).</p></div><div><span class="t-label">Core move</span><p>hash map from key to a node in a doubly linked list; move nodes to the front on use and evict from the back.</p></div></div>

```swift {title="Template"}
// sentinels: head.next = newest
func unlink(_ n: Node) {
    n.prev?.next = n.next
    n.next?.prev = n.prev
}
func pushFront(_ n: Node) {
    n.next = head.next; n.prev = head
    head.next?.prev = n; head.next = n
}
```
{{< /pattern >}}

{{< pattern n="6" name="Frequency structures" id="frequency-structures" ids="maximum-frequency-stack,max-stack,all-o-one-data-structure" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>pop or report by count, with ties broken by recency, under ±1 updates.</p></div><div><span class="t-label">Core move</span><p>group items by count (a stack or bucket per count), or keep two structures and delete lazily by id.</p></div></div>

```swift {title="Template"}
// f-th copy of val goes on stack f
let f = freq[val, default: 0] + 1
freq[val] = f
if f == group.count { group.append([]) }
group[f].append(val)
// pop: group.last!.removeLast()
```
{{< /pattern >}}

{{< pattern n="7" name="Complex system design" id="complex-system-design" ids="design-twitter,design-a-food-rating-system,range-module,design-search-autocomplete-system,design-in-memory-file-system" >}}
<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>several entities with relationships (users, foods, files, ranges) and a query that ranks or aggregates them.</p></div><div><span class="t-label">Core move</span><p>a dictionary per relationship, plus a heap, trie or sorted array for the ranking query; validate lazily on read.</p></div></div>

```swift {title="Template"}
// lazy heap: push new versions,
// skip stale tops when reading
while let t = h.top,
      t.version != current[t.key] {
    h.pop()
}
let best = h.top
```
{{< /pattern >}}
