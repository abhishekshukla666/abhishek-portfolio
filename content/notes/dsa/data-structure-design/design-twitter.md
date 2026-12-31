---
{
 "title": "Design Twitter",
 "lc": 355,
 "difficulty": "Medium",
 "tags": [
  "Hash map",
  "Heap",
  "K-way merge"
 ],
 "chapter": "Data Structure Design",
 "chapterNum": "22",
 "chapterSlug": "data-structure-design",
 "hue": "amber",
 "subtopic": "Complex system design",
 "weight": 14,
 "technique": "Merge followees' newest-first tweet lists",
 "description": "postTweet(user, tweetId), follow(a, b), unfollow(a, b), and getNewsFeed(user): the 10 most recent tweet ids from the user and everyone they follow, newest ",
 "problem": [
  "postTweet(user, tweetId), follow(a, b), unfollow(a, b), and getNewsFeed(user): the 10 most recent tweet ids from the user and everyone they follow, newest first.",
  "Each user's tweets are already in time order. The feed is the first 10 items of a merge of those lists, newest first, so a max-heap seeded with each list's newest tweet gives a k-way merge that stops after 10."
 ],
 "constraints": [
  "1 ≤ userId, followerId, followeeId ≤ 500; up to 3 · 10⁴ calls.",
  "A user never follows themselves; tweet ids are unique."
 ],
 "example": "postTweet(1, 5)\ngetNewsFeed(1) → [5]\nfollow(1, 2)\npostTweet(2, 6)\ngetNewsFeed(1) → [6, 5]\nunfollow(1, 2)\ngetNewsFeed(1) → [5]",
 "exampleNote": "A global counter gives every tweet a time.",
 "approachCount": 2,
 "best": {
  "time": "feed O(f + 10 log f)",
  "space": "O(f)"
 },
 "prev": {
  "title": "All O`one Data Structure",
  "url": "/notes/dsa/data-structure-design/all-o-one-data-structure/"
 },
 "next": {
  "title": "Design a Food Rating System",
  "url": "/notes/dsa/data-structure-design/design-a-food-rating-system/"
 }
}
---

## Approaches {#approaches}

{{< approach n="1" kind="Brute force" hue="coral" title="Gather every relevant tweet and sort" time="feed O(T log T)" space="O(all tweets)" >}}
<p><b>Idea.</b> collect all tweets of the user and their followees, sort by time descending, take 10.</p>

<ol><li>post: time += 1; append (time, id) to the user's list.</li><li>follow / unfollow: update a set.</li><li>feed: flatMap, sort by time desc, prefix 10.</li></ol>

```swift
class Twitter {
    private var tweets: [Int: [(time: Int, id: Int)]] = [:]
    private var follows: [Int: Set<Int>] = [:]
    private var time = 0
    func postTweet(_ userId: Int, _ tweetId: Int) {
        time += 1
        tweets[userId, default: []].append((time, tweetId))
    }
    func getNewsFeed(_ userId: Int) -> [Int] {
        follows[userId, default: []].union([userId])
            .flatMap { tweets[$0] ?? [] }
            .sorted { $0.time > $1.time }
            .prefix(10).map { $0.id }
    }
    func follow(_ followerId: Int, _ followeeId: Int) {
        guard followerId != followeeId else { return }
        follows[followerId, default: []].insert(followeeId)
    }
    func unfollow(_ followerId: Int, _ followeeId: Int) {
        follows[followerId]?.remove(followeeId)
    }
}
```

<p class="dsa-note">T = tweets of those users; sorts far more than 10 tweets.</p>
{{< /approach >}}

{{< approach n="2" kind="Optimal" hue="green" title="K-way merge with a max-heap" time="feed O(f + 10 log f)" space="O(f)" >}}
<p><b>Idea.</b> push each followed user's newest tweet as (time, user, index). Pop the newest, add it to the feed, push the same user's previous tweet. Stop at 10.</p>

<ol><li>Seed with the last tweet of each user in followees ∪ {user}.</li><li>Pop → feed; push (user, index − 1) if any.</li><li>Stop at 10 or when the heap is empty.</li></ol>

```swift
func getNewsFeed(_ userId: Int) -> [Int] {
    var h = Heap<(Int, Int, Int)> { $0.0 > $1.0 }  // (time, u, i)
    for u in follows[userId, default: []].union([userId]) {
        if let list = tweets[u], let last = list.last {
            h.push((last.time, u, list.count - 1))
        }
    }
    var feed: [Int] = []
    while feed.count < 10, let t = h.pop() {
        let (u, i) = (t.1, t.2)
        feed.append(tweets[u]![i].id)
        if i > 0 { h.push((tweets[u]![i - 1].time, u, i - 1)) }
    }
    return feed
}
```

<p class="dsa-note">f = number of followees. Only getNewsFeed changes; the rest is as in approach 1.</p>
{{< /approach >}}

## Dry run {#dry-run}

<p class="t-mono">user 1 follows 2; tweets 1: [(1, t5)], 2: [(2, t6)] · approach 2</p>

<div class="tbl dsa-tbl dry"><table><thead><tr><th>Heap (time, user, i)</th><th>Pop</th><th>Feed</th><th>Push</th></tr></thead><tbody><tr><td>(2, 2, 0) (1, 1, 0)</td><td>(2, 2, 0)</td><td>[6]</td><td>none (i = 0)</td></tr><tr><td>(1, 1, 0)</td><td>(1, 1, 0)</td><td>[6, 5]</td><td>none</td></tr><tr class="hit"><td>empty</td><td></td><td>[6, 5] ✓</td><td></td></tr></tbody></table></div>

## Comparison {#comparison}

<div class="tbl dsa-tbl cmp"><table><thead><tr><th>Approach</th><th>Time</th><th>Space</th><th>Use when</th></tr></thead><tbody><tr><td><span class="dsa-dot hue-coral"></span>Gather + sort</td><td>O(T log T)</td><td>O(T)</td><td>Few tweets</td></tr><tr class="hit"><td><span class="dsa-dot hue-green"></span>Heap merge</td><td>O(f + 10 log f)</td><td>O(f)</td><td>Best general choice</td></tr></tbody></table></div>

## Pattern {#pattern}

<div class="dsa-facts"><div class="tk hue-purple"><span class="num">Spot it</span><p>Top k newest across many per-user timelines → <b>k-way merge with a heap</b>, stop after k.</p></div><div class="tk hue-amber"><span class="num">Edge cases</span><p>Unfollow someone not followed · user with no tweets · fewer than 10 tweets in total.</p></div><div class="tk hue-blue"><span class="num">Related</span><p><a href="/notes/dsa/heaps-and-priority-queues/merge-k-sorted-lists/">#23 Merge k Sorted Lists</a> · <a href="/notes/dsa/heaps-and-priority-queues/find-k-pairs-with-smallest-sums/">#373 Find K Pairs with Smallest Sums</a> · #1797 Design Authentication Manager</p></div><div class="tk hue-green"><span class="num">In one line</span><p>seed newest tweet per user; pop → feed, push that user's previous; stop at 10.</p></div></div>
