# Topic 13 · Stacks (AlgoMaster AM-600, sub-topic layout, Dec 2026).
import st_a, st_b

TOPIC = {
    "num": "13",
    "name": "Stacks",
    "slug": "stacks",
    "lead": "A stack answers \"what's the most recent thing still open?\" in O(1). That covers <b>matching</b> brackets, <b>cancelling</b> neighbours, <b>evaluating</b> expressions, and, with a <b>monotonic stack</b>, finding each element's next greater or smaller neighbour in one pass. In Swift, an Array is the stack: <code>append</code>, <code>popLast()</code> (nil when empty) and <code>last</code>.",
    "subtopics": [
        {"name": "Matching and Nesting",
         "spot": "brackets that must close in order, nesting depth, or the fewest fixes to make a string valid.",
         "move": "push openers, pop on closers; with one bracket type, a counter is enough. Unmatched items show up as failed pops or leftovers.",
         "template": """var stack: [Character] = []
for ch in s {
    if let open = pair[ch] {  // closer
        guard stack.popLast() == open
        else { return false }
    } else { stack.append(ch) }
}
return stack.isEmpty""",
         "ids": [p["id"] for p in st_a.MATCHING]},
        {"name": "Cancellation and Simulation",
         "spot": "new items cancel, fight or undo the most recent ones: backspaces, collisions, folders, call logs, k[…] nesting.",
         "move": "compare the incoming item with the top in a while loop; push whatever survives. At a nesting point, push the context and start fresh.",
         "template": """for x in items {
    var alive = true
    while alive, let top = stack.last,
          conflicts(top, x) {
        // pop top, or kill x
    }
    if alive { stack.append(x) }
}""",
         "ids": [p["id"] for p in st_a.CANCEL]},
        {"name": "Expression Evaluation",
         "spot": "evaluate an expression string: postfix tokens, + − * / precedence, or brackets with signs.",
         "move": "an operand stack; apply the previous operator when a number ends; at \"(\" save the outer state.",
         "template": """for t in tokens {
    if let x = Int(t) { stack.append(x) }
    else {
        let b = stack.removeLast()
        let a = stack.removeLast()
        stack.append(apply(t, a, b))
    }
}""",
         "ids": [p["id"] for p in st_a.EXPR]},
        {"name": "Stack Design",
         "spot": "build a queue from stacks, a stack from queues, or a stack with an extra O(1) query.",
         "move": "two containers that pour into each other lazily, or a second stack holding the aggregate per level.",
         "template": """// queue from two stacks
func pop() -> Int {
    if outbox.isEmpty {
        while let x = inbox.popLast() {
            outbox.append(x)
        }
    }
    return outbox.removeLast()
}""",
         "ids": [p["id"] for p in st_a.DESIGN]},
        {"name": "Monotonic Stack",
         "spot": "next / previous greater or smaller element, spans, \"how far until…\", or sums and areas where each element is the min or max.",
         "move": "keep the stack sorted. A new element pops everything it beats; each pop is answered right there (and the new top is the other boundary).",
         "template": """var stack: [Int] = []  // indices
for (j, x) in a.enumerated() {
    while let i = stack.last, a[i] < x {
        stack.removeLast()
        nextGreater[i] = j  // answer i
    }
    stack.append(j)
}""",
         "ids": [p["id"] for p in st_b.MONO]},
    ],
}

_ALL = st_a.MATCHING + st_a.CANCEL + st_a.EXPR + st_a.DESIGN + st_b.MONO
_BY_ID = {p["id"]: p for p in _ALL}
PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
