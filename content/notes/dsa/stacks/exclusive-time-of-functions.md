---
{
 "title": "Exclusive Time of Functions",
 "lc": 636,
 "difficulty": "Medium",
 "tags": [
  "Stack",
  "Call stack",
  "Timestamps"
 ],
 "chapter": "Stacks",
 "chapterNum": "13",
 "chapterSlug": "stacks",
 "hue": "purple",
 "subtopic": "Cancellation and simulation",
 "weight": 13,
 "technique": "Bill the running function since prev",
 "description": "A single-threaded CPU runs n functions. Logs \"id:start:t\" (start at the beginning of time t) and \"id:end:t\" (end at the end of t). Return each function's e",
 "problem": [
  "A single-threaded CPU runs n functions. Logs \"id:start:t\" (start at the beginning of time t) and \"id:end:t\" (end at the end of t). Return each function's exclusive time: time spent running itself, not its callees.",
  "The stack is the real call stack: the function on top is the one running."
 ],
 "constraints": [
  "1 ≤ n ≤ 100; 2 ≤ logs ≤ 500.",
  "Logs are valid and sorted by time; recursion is allowed."
 ],
 "example": "n = 2\n[\"0:start:0\", \"1:start:2\",\n \"1:end:5\",   \"0:end:6\"]\n→ [3, 4]",
 "exampleNote": "0 runs at times 0, 1 and 6; 1 runs at 2…5.",
 "approachCount": 2,
 "best": {
  "time": "O(logs)",
  "space": "O(logs)"
 },
 "prev": {
  "title": "Validate Stack Sequences",
  "url": "/notes/dsa/stacks/validate-stack-sequences/"
 },
 "next": {
  "title": "Decode String",
  "url": "/notes/dsa/stacks/decode-string/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Paint every time unit" time="O(total time)" space="O(n)" >}}
<p><b>Idea.</b> between log events, give each time unit to whichever function is on top of the stack.</p>

<ol><li>until = t for start, t + 1 for end.</li><li>Bill units [t, until) to the top (or skip if idle).</li><li>Push or pop.</li></ol>

```swift
func exclusiveTime(_ n: Int, _ logs: [String]) -> [Int] {
    var result = [Int](repeating: 0, count: n)
    var stack: [Int] = [], t = 0  // t: next unit to bill
    for log in logs {
        let p = log.split(separator: ":")
        let id = Int(p[0])!, time = Int(p[2])!
        let until = p[1] == "start" ? time : time + 1
        if let top = stack.last {
            while t < until { result[top] += 1; t += 1 }
        } else {
            t = until  // CPU idle
        }
        if p[1] == "start" { stack.append(id) }
        else { stack.removeLast() }
    }
    return result
}
```

<p class="dsa-note">Fine for small timestamps; they can reach 10⁹.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="Stack + previous timestamp" time="O(logs)" space="O(logs)" >}}
<p><b>Idea.</b> prev = the first time unit not yet billed. A start bills time − prev to the function that was running; an end bills time − prev + 1 to the function ending, and prev moves to time + 1.</p>

<ol><li>start: top += time − prev; push; prev = time.</li><li>end: pop += time − prev + 1; prev = time + 1.</li></ol>

```swift
func exclusiveTime(_ n: Int, _ logs: [String]) -> [Int] {
    var result = [Int](repeating: 0, count: n)
    var stack: [Int] = [], prev = 0  // first unbilled unit
    for log in logs {
        let parts = log.split(separator: ":")
        let id = Int(parts[0])!, time = Int(parts[2])!
        if parts[1] == "start" {
            if let top = stack.last { result[top] += time - prev }
            stack.append(id)
            prev = time
        } else {
            result[stack.removeLast()] += time - prev + 1
            prev = time + 1
        }
    }
    return result
}
```

<p class="dsa-note">The + 1 is because an end covers its whole time unit.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">the example · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Log</th><th>Billed</th><th>Stack</th><th>prev</th></tr></thead><tbody><tr><td>0:start:0</td><td></td><td>0</td><td>0</td></tr><tr><td>1:start:2</td><td>0 += 2 − 0</td><td>0 1</td><td>2</td></tr><tr><td>1:end:5</td><td>1 += 5 − 2 + 1 = 4</td><td>0</td><td>6</td></tr><tr class="hit"><td>0:end:6</td><td>0 += 6 − 6 + 1</td><td></td><td>7 → [3, 4] ✓</td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Paint units</td><td>O(time)</td><td>O(n)</td><td>Small timestamps</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>prev timestamp</td><td>O(logs)</td><td>O(logs)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Nested start / end events → a <b>call stack</b>; bill the gap since the last event to the top.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Recursion (same id twice) · start and end at the same t · idle gaps.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/data-structure-design/design-browser-history/">#1472 Design Browser History</a> · <a href="/notes/dsa/stacks/decode-string/">#394 Decode String</a></p></div><div class="tk hue-green"><span class="num">In one line</span><p>start: top += t − prev, push, prev = t; end: pop += t − prev + 1, prev = t + 1.</p></div></div>
