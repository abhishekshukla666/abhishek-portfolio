---
{
 "title": "Time Based Key-Value Store",
 "lc": 981,
 "difficulty": "Medium",
 "tags": [
  "Hash map",
  "Binary search"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Key-Value stores",
 "weight": 3,
 "technique": "Per-key history in time order; search the last ts ≤ query",
 "description": "set(key, value, timestamp) stores a value; get(key, timestamp) returns the value set at the largest timestamp_prev ≤ timestamp, or \"\" if none. Timestamps p",
 "problem": [
  "set(key, value, timestamp) stores a value; get(key, timestamp) returns the value set at the largest timestamp_prev ≤ timestamp, or \"\" if none. Timestamps passed to set strictly increase.",
  "Each key keeps a list of (time, value) that's sorted for free, because times only increase. get is \"last entry with time ≤ t\", a binary search."
 ],
 "constraints": [
  "1 ≤ timestamp ≤ 10⁷; up to 2 · 10⁵ calls."
 ],
 "example": "set(\"foo\", \"bar\", 1)\nget(\"foo\", 1) → \"bar\"\nget(\"foo\", 3) → \"bar\"\nset(\"foo\", \"bar2\", 4)\nget(\"foo\", 4) → \"bar2\"\nget(\"foo\", 5) → \"bar2\"",
 "exampleNote": "get(\"foo\", 0) would return \"\".",
 "approachCount": 2,
 "best": {
  "time": "set O(1), get O(log n)",
  "space": "O(n)"
 },
 "prev": {
  "title": "Design Hit Counter",
  "url": "/notes/dsa/data-structure-design/design-hit-counter/"
 },
 "next": {
  "title": "Snapshot Array",
  "url": "/notes/dsa/data-structure-design/snapshot-array/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Scan the history backwards" time="set O(1), get O(n)" space="O(n)" >}}
<p><b>Idea.</b> walk the key's list from the newest entry until one is at or before t.</p>

<ol><li>set: append (t, v).</li><li>get: last entry with time ≤ t, else "".</li></ol>

```swift
class TimeMap {
    private var m: [String: [(time: Int, value: String)]] = [:]
    func set(_ key: String, _ value: String, _ timestamp: Int) {
        m[key, default: []].append((timestamp, value))
    }
    func get(_ key: String, _ timestamp: Int) -> String {
        m[key]?.last { $0.time <= timestamp }?.value ?? ""
    }
}
```

<p class="dsa-note">Slow when a key has a long history.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Binary search the history" time="set O(1), get O(log n)" space="O(n)" >}}
<p><b>Idea.</b> find the first entry with time &gt; t; the answer is the one before it.</p>

<ol><li>lo = first index with time &gt; t.</li><li>lo == 0 → ""; else history[lo − 1].value.</li></ol>

```swift
class TimeMap {
    private var m: [String: [(time: Int, value: String)]] = [:]
    func set(_ key: String, _ value: String, _ timestamp: Int) {
        m[key, default: []].append((timestamp, value))
    }
    func get(_ key: String, _ timestamp: Int) -> String {
        guard let h = m[key] else { return "" }
        var lo = 0, hi = h.count  // first entry with time > t
        while lo < hi {
            let mid = (lo + hi) / 2
            if h[mid].time <= timestamp { lo = mid + 1 } else { hi = mid }
        }
        return lo == 0 ? "" : h[lo - 1].value
    }
}
```

<p class="dsa-note">Upper-bound search, the same as bisect_right.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">get("foo", 3), history [(1, bar), (4, bar2)] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>lo</th><th>hi</th><th>mid</th><th>h[mid].time ≤ 3?</th><th>Move</th></tr></thead><tbody><tr><td>0</td><td>2</td><td>1</td><td>4, no</td><td>hi = 1</td></tr><tr><td>0</td><td>1</td><td>0</td><td>1, yes</td><td>lo = 1</td></tr><tr class="hit"><td>1</td><td>1</td><td></td><td></td><td>h[0] = "bar" ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Backward scan</td><td>O(n) get</td><td>O(n)</td><td>Few versions</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Binary search</td><td>O(log n) get</td><td>O(n)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>"Value as of time t" with increasing writes → per-key <b>append-only history + upper-bound binary search</b>.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Query before the first set → "" · unknown key · query exactly at a set time.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/snapshot-array/">#1146 Snapshot Array</a> · <a href="/notes/dsa/binary-tree/stock-price-fluctuation/">#2034 Stock Price Fluctuation</a> · <a href="/notes/dsa/binary-search/binary-search/">#704 Binary Search</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>append (t, v); get = upper bound on time, return the entry before it.</p></div></div>
