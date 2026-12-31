---
{
 "title": "All O`one Data Structure",
 "lc": 432,
 "difficulty": "Hard",
 "tags": [
  "Doubly linked list",
  "Hash map",
  "Buckets"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Frequency structures",
 "weight": 13,
 "technique": "Buckets of keys by count, kept in ascending order",
 "description": "inc(key) adds 1 to a key's count (starting at 0); dec(key) subtracts 1 and removes the key at 0. getMaxKey and getMinKey return any key with the highest or",
 "problem": [
  "inc(key) adds 1 to a key's count (starting at 0); dec(key) subtracts 1 and removes the key at 0. getMaxKey and getMinKey return any key with the highest or lowest count, or \"\". All four must be O(1).",
  "Counts only change by 1, so a key only ever moves to a neighbouring bucket. Keep a doubly linked list of buckets (count, set of keys) in ascending count; the first and last buckets give the min and max."
 ],
 "constraints": [
  "Keys are lowercase, up to 10 letters; up to 5 · 10⁴ calls.",
  "dec is only called on keys that exist."
 ],
 "example": "inc(\"hello\"); inc(\"hello\")\ngetMaxKey() → \"hello\"\ngetMinKey() → \"hello\"\ninc(\"leet\")\ngetMaxKey() → \"hello\"\ngetMinKey() → \"leet\"",
 "exampleNote": "Buckets after: [1: leet] ⇄ [2: hello].",
 "approachCount": 2,
 "best": {
  "time": "O(1)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Max Stack",
  "url": "/notes/dsa/data-structure-design/max-stack/"
 },
 "next": {
  "title": "Design Twitter",
  "url": "/notes/dsa/data-structure-design/design-twitter/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Dictionary of counts; scan for max and min" time="inc/dec O(1), get O(n)" space="O(n)" >}}
<p><b>Idea.</b> counts are easy to keep; finding the extremes needs a scan.</p>

<ol><li>inc / dec the count; delete at 0.</li><li>getMaxKey / getMinKey: max or min by value.</li></ol>

```swift
class AllOne {
    private var count: [String: Int] = [:]
    func inc(_ key: String) { count[key, default: 0] += 1 }
    func dec(_ key: String) {
        count[key]! -= 1
        if count[key] == 0 { count[key] = nil }
    }
    func getMaxKey() -> String {
        count.max { $0.value < $1.value }?.key ?? ""
    }
    func getMinKey() -> String {
        count.min { $0.value < $1.value }?.key ?? ""
    }
}
```

<p class="dsa-note">Fails the O(1) requirement for the getters.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Linked list of count buckets" time="O(1)" space="O(n)" >}}
<p><b>Idea.</b> bucketOf[key] points at its bucket. inc moves the key to the next bucket (creating count + 1 right after if missing); dec moves it to the previous one (creating count − 1 if missing) or drops it at 1. Empty buckets are unlinked.</p>

<ol><li>inc: cur = bucketOf[key] ?? head; ensure bucket cur + 1 after it; move key.</li><li>dec: count 1 → forget key; else ensure bucket cur − 1 before it; move key.</li><li>Leave the old bucket; unlink it if empty.</li></ol>

```swift
final class Bucket {
    let count: Int
    var keys: Set<String> = []
    var next: Bucket?
    weak var prev: Bucket?
    init(_ count: Int) { self.count = count }
}

class AllOne {
    private let head = Bucket(0), tail = Bucket(0)  // sentinels
    private var bucketOf: [String: Bucket] = [:]
    init() { head.next = tail; tail.prev = head }

    func inc(_ key: String) {
        let cur = bucketOf[key] ?? head
        var dest = cur.next!
        if dest === tail || dest.count != cur.count + 1 {
            dest = insert(Bucket(cur.count + 1), after: cur)
        }
        dest.keys.insert(key); bucketOf[key] = dest
        if cur !== head { leave(cur, key) }
    }
    func dec(_ key: String) {
        guard let cur = bucketOf[key] else { return }
        if cur.count == 1 {
            bucketOf[key] = nil
        } else {
            var dest = cur.prev!
            if dest === head || dest.count != cur.count - 1 {
                dest = insert(Bucket(cur.count - 1), after: cur.prev!)
            }
            dest.keys.insert(key); bucketOf[key] = dest
        }
        leave(cur, key)
    }
    func getMaxKey() -> String {
        tail.prev === head ? "" : tail.prev!.keys.first!
    }
    func getMinKey() -> String {
        head.next === tail ? "" : head.next!.keys.first!
    }

    private func insert(_ b: Bucket, after p: Bucket) -> Bucket {
        b.prev = p; b.next = p.next
        p.next?.prev = b; p.next = b
        return b
    }
    private func leave(_ b: Bucket, _ key: String) {
        b.keys.remove(key)
        if b.keys.isEmpty {  // unlink an empty bucket
            b.prev?.next = b.next; b.next?.prev = b.prev
        }
    }
}
```

<p class="dsa-note">Sentinel head (count 0) and tail keep the list edits uniform.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Call</th><th>Buckets (count: keys)</th><th>Returns</th></tr></thead><tbody><tr><td>inc(hello)</td><td>[1: hello]</td><td></td></tr><tr><td>inc(hello)</td><td>[2: hello]  (bucket 1 unlinked)</td><td></td></tr><tr><td>getMax / getMin</td><td>[2: hello]</td><td>hello, hello</td></tr><tr><td>inc(leet)</td><td>[1: leet] ⇄ [2: hello]</td><td></td></tr><tr class="hit"><td>getMax / getMin</td><td></td><td>hello, leet ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Counts + scan</td><td>O(n) getters</td><td>O(n)</td><td>Brute force</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Bucket list</td><td>O(1)</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Counts that change by ±1 with O(1) min/max → <b>ordered list of count buckets</b> + key → bucket map.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>dec to 0 removes the key · empty structure → "" · many keys in one bucket.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/lfu-cache/">#460 LFU Cache</a> · <a href="/notes/dsa/data-structure-design/lru-cache/">#146 LRU Cache</a> · <a href="/notes/dsa/data-structure-design/maximum-frequency-stack/">#895 Maximum Frequency Stack</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>bucket list ascending; inc → next bucket (create count + 1), dec → previous (create count − 1); unlink empties.</p></div></div>
