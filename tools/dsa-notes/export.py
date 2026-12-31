"""Export the DSA pattern notes into Hugo content for abhishekshukla.dev.

Usage (from the repo root):  python3 tools/dsa-notes/export.py
Rewrites content/notes/dsa/ and data/dsa.json from the chapter modules in tools/dsa-notes/src/.
"""
import html, importlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "src"))
sys.dont_write_bytecode = True
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent
BUILD = ["arrays_strings", "hashing_freq", "sorting_topic", "twopointers_topic", "sliding_window", "prefix_sum", "kadane",
         "binary_search", "cyclic_sort", "bits_topic", "matrix_topic", "linked_list", "stacks", "queues", "backtracking",
         "divide_conquer", "binary_tree", "tries", "heaps", "intervals", "greedy", "design", "graphs1", "graphs2", "graphs3",
         "dp1", "knapsack", "statemachine", "lis", "stringdp", "griddp", "advdp", "advds", "mathgeo", "strmatch", "advalgo"]

# Every chapter, for the landing page (number, module, name, problem count).
CHAPTERS = [  # (number, name); counts come from the modules
    ("Arrays, hashing and windows", [("01", "Arrays and Strings Basics"), ("02", "Hashing and Frequency Counting"), ("03", "Sorting"),
                                     ("04", "Two Pointers"), ("05", "Sliding Window")]),
    ("Sums, searching and lists", [("06", "Prefix Sum"), ("07", "Kadane's Algorithm"), ("08", "Binary Search"), ("09", "Cyclic Sort"),
                                   ("10", "Bit Manipulation"), ("11", "Matrix"), ("12", "Linked List")]),
    ("Stacks, queues and recursion", [("13", "Stacks"), ("14", "Queues"), ("15", "Backtracking"), ("16", "Divide and Conquer")]),
    ("Trees, heaps, intervals and greedy", [("17", "Binary Tree"), ("18", "Tries"), ("19", "Heaps and Priority Queues"), ("20", "Intervals"),
                                            ("21", "Greedy")]),
    ("Design and graphs", [("22", "Data Structure Design"), ("23", "Graphs I: Traversal"), ("24", "Graphs II: Paths and Connectivity"),
                           ("25", "Graphs III: Advanced")]),
    ("Dynamic programming", [("26", "DP Foundations and 1-D DP"), ("27", "Knapsack"), ("28", "State Machine DP"), ("29", "Longest Increasing Subsequence"),
                             ("30", "String DP"), ("31", "Grid DP"), ("32", "Advanced DP")]),
    ("Math, strings and advanced structures", [("33", "Advanced Data Structures"), ("34", "Math and Geometry"), ("35", "String Matching"),
                                               ("36", "Advanced Algorithms")]),
]

# Site rule: no "revision", "revise", "interview prep", "studying". Reword what the notes say.
WORDING = [(r"\btopic (\d\d)\b", r"chapter \1"), (r"the variants interviewers ask about\), then AM-600's two problem patterns", "the variants worth knowing), then two problem patterns"),
           (r"Interview favourite", "The classic trick"), (r"which interviews usually don't accept", "which the usual statement doesn't allow"),
           (r"interviewers usually ask for more", "but worth knowing how it works underneath"),
           (r"What interviewers grade:", "What matters here:"),
           (r"The answer interviewers expect", "The standard answer"),
           (r"\bDefault answer\b", "Best general choice"), (r"\bInterview default\b", "Best general choice"),
           (r"\bthe answer to give in an interview\b", "the answer worth reaching for"), (r"\binterview\b", "real-world")]
BANNED = re.compile(r"revision|revise|interview|studying|AM-600|AlgoMaster", re.I)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "")).strip("-")


def sentence(s):
    """Sentence case for headings; keeps acronyms (BFS, DP, 0-1) as they are."""
    words = s.split(" ")
    out = [w if (sum(c.isupper() for c in w) > 1 or any(c.isdigit() for c in w)) else w.lower() for w in words]
    out[0] = out[0][:1].upper() + out[0][1:]
    return " ".join(out)


def clean(s):
    s = s or ""
    for a, b in WORDING:
        s = re.sub(a, b, s)
    if BANNED.search(s):
        print("  wording to check:", BANNED.search(s).group(), "→", s[:80])
    return s


def yq(s):  # YAML/JSON-safe string
    return json.dumps(s, ensure_ascii=False)


def kinds(n):
    return {1: ["Optimal"], 2: ["Brute force", "Optimal"], 3: ["Brute force", "Better", "Optimal"]}.get(n, ["Approach"] * n)


def table(headers, rows, hit=None, mono=False, cls=""):
    th = "".join(f"<th>{clean(h)}</th>" for h in headers)
    body = ""
    for i, r in enumerate(rows):
        rc = ' class="hit"' if hit is not None and i == hit else ""
        tds = "".join(f'<td{" class=mono" if mono and j else ""}>{clean(c)}</td>' for j, c in enumerate(r))
        body += f"<tr{rc}>{tds}</tr>"
    return f'<div class="tbl dsa-tbl {cls}"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def link_related(text, index, here):
    """#3 Longest Substring… → link when that problem has a page on the site."""
    def sub(m):
        lc, title = int(m.group(1)), m.group(2).strip()
        url = index.get(lc)
        return f'<a href="{url}">#{lc} {title}</a>' if url and url != here else f"#{lc} {title}"
    return re.sub(r"#(\d+)\s+([^·]*[^·\s])", sub, clean(text))


TIER_HUE = [(r"brute|naive", "coral"), (r"better", "amber"), (r"optimal", "green")]


def tier_hue(k):
    for pat, h in TIER_HUE:
        if re.search(pat, k, re.I):
            return h
    return "blue"


def approach_block(i, a, k):
    steps = "".join(f"<li>{clean(s)}</li>" for s in a.get("steps", []))
    why = f'<p class="dsa-why">{clean(a["why"])}</p>' if a.get("why") else ""
    note = f'<p class="dsa-note">{clean(a["note"])}</p>' if a.get("note") else ""
    return (f'{{{{< approach n="{i}" kind={yq(k)} hue="{tier_hue(k)}" title={yq(clean(a["title"]))} time={yq(a["time"])} space={yq(a["space"])} >}}}}\n'
            f'<p><b>Idea.</b> {clean(a["intuition"])}</p>\n\n<ol>{steps}</ol>\n\n'
            f'```swift\n{a["code"]}\n```\n\n{note}{why}\n'
            "{{< /approach >}}\n")


def problem_md(p, ch, sub_name, weight, index, prev_next):
    url = f"/notes/dsa/{ch['slug']}/{slug(p['title'])}/"
    primer = "impl" in p  # Sorting primer: one algorithm, its complexity and its variants
    A = [p["impl"]] if primer else p["approaches"]
    names = ["Implementation"] if primer else [a.get("tier") or k for a, k in zip(A, kinds(len(A)))]
    out = ["## Approaches {#approaches}\n" if not primer else "## Implementation {#approaches}\n"]
    for i, (a, k) in enumerate(zip(A, names), 1):
        out.append(approach_block(i, a, k))
    if primer and p.get("variants"):
        out.append("## Variants {#variants}\n")
        for v in p["variants"]:
            code = f'\n```swift\n{v["code"]}\n```\n' if v.get("code") else ""
            out.append(f'<div class="card dsa-variant"><h3 class="t-h3">{clean(v["name"])}</h3><p>{clean(v["text"])}</p></div>\n{code}\n')
    d = p["dry"]
    out.append("## Dry run {#dry-run}\n")
    out.append(f'<p class="t-mono">{clean(d["intro"])}</p>\n')
    if isinstance(d.get("legend"), list):
        out.append('<p class="dsa-tbl dsa-legend">' + " ".join(f'<span class="c {c}">&nbsp;</span> {clean(t)}' for c, t in d["legend"]) + "</p>\n")
    out.append(table(d["headers"], d["rows"], d.get("hit"), d.get("mono"), cls="dry") + "\n")
    if d.get("note"):
        out.append(f'<p class="dsa-note">{clean(d["note"])}</p>\n')
    if primer:
        c = p["cx"]
        out.append("## Complexity {#comparison}\n")
        out.append(table(["Best", "Average", "Worst", "Space", "Stable", "In place"],
                         [[c["best"], c["avg"], c["worst"], c["space"], c["stable"], c["inplace"]]], cls="cmp") + "\n")
        if c.get("note"):
            out.append(f'<p class="dsa-note">{clean(c["note"])}</p>\n')
    else:
        out.append("## Comparison {#comparison}\n")
        side = [[f'<span class="dsa-dot hue-{tier_hue(k)}"></span>{r[0]}'] + list(r[1:]) for r, k in zip(p["side"], names + ["Approach"] * 9)]
        heads = p.get("side_headers") or ["Approach", "Time", "Space", "Use when"]
        out.append(table(heads, side, len(side) - 1, cls="cmp") + "\n")
    out.append("## Pattern {#pattern}\n")
    rows = [("Spot it", "purple", clean(p["trigger"])), ("Edge cases", "amber", clean(p["edges"])),
            ("Related", "blue", link_related(p["related"], index, url)), ("In one line", "green", clean(p["recall"]))]
    out.append('<div class="dsa-facts">' + "".join(f'<div class="tk hue-{h}"><span class="num">{k}</span><p>{v}</p></div>' for k, h, v in rows) + "</div>\n")

    ex = p["example"]
    fm = {
        "title": p["title"], "lc": p.get("lc"), "difficulty": p["diff"], "tags": ([p["badge"]] if p.get("badge") else []) + p["tags"],
        "chapter": ch["name"], "chapterNum": ch["num"], "chapterSlug": ch["slug"], "hue": ch["hue"], "subtopic": sentence(sub_name) if sub_name else "",
        "weight": weight, "technique": clean(p["tech"]),
        "description": re.sub(r"<[^>]+>", "", html.unescape(clean(p["problem"][0])))[:155],
        "problem": [clean(x) for x in p["problem"]], "constraints": [clean(x) for x in p.get("bullets", [])],
        "example": ex, "exampleNote": clean(p.get("example_note", "")),
        "approachCount": len(A), "best": {"time": p["cx"]["avg"] if primer else A[-1]["time"], "space": A[-1]["space"]},
        "prev": prev_next[0], "next": prev_next[1],
    }
    return "---\n" + json.dumps(fm, ensure_ascii=False, indent=1) + "\n---\n\n" + "\n".join(out)


def hue_of(num):
    for gi, (_, chs) in enumerate(CHAPTERS):
        if any(n == num for n, _ in chs):
            return HUES[gi]
    return "blue"


GLOBAL_INDEX = {}  # LeetCode number -> page, across all chapters (first chapter wins)


def chapter(mod):
    T = mod.TOPIC
    ch = {"num": T["num"], "name": T["name"], "slug": slug(T["name"]), "hue": hue_of(T["num"])}
    root = SITE / "content/notes/dsa" / ch["slug"]
    root.mkdir(parents=True, exist_ok=True)
    byid = {p["id"]: p for p in mod.PROBLEMS}
    order = [(s["name"], pid) for s in T.get("subtopics", [{"name": "", "ids": [p["id"] for p in mod.PROBLEMS]}]) for pid in s["ids"]]
    us = {pid: slug(byid[pid]["title"]) for _, pid in order}  # URL slug = LeetCode-style title slug
    index = dict(GLOBAL_INDEX)  # related links may point to any chapter; this chapter's own pages win
    index.update({byid[pid]["lc"]: f"/notes/dsa/{ch['slug']}/{us[pid]}/" for _, pid in order if byid[pid].get("lc")})
    for w, (sname, pid) in enumerate(order, 1):
        prev = order[w - 2][1] if w > 1 else None
        nxt = order[w][1] if w < len(order) else None
        pn = [dict(title=byid[x]["title"], url=f"/notes/dsa/{ch['slug']}/{us[x]}/") if x else None for x in (prev, nxt)]
        (root / f"{us[pid]}.md").write_text(problem_md(byid[pid], ch, sname, w, index, pn))
    # chapter page: lead + one block per sub-topic
    body = []
    for i, s in enumerate(T.get("subtopics", []), 1):
        body.append(f'{{{{< pattern n="{i}" name={yq(sentence(s["name"]))} id="{slug(s["name"])}" ids="{",".join(us[x] for x in s["ids"])}" >}}}}\n'
                    f'<div class="dsa-pat-grid"><div><span class="t-label">Spot it</span><p>{clean(s["spot"])}</p></div>'
                    f'<div><span class="t-label">Core move</span><p>{clean(s["move"])}</p></div></div>\n\n'
                    f'```swift {{title="Template"}}\n{s["template"]}\n```\n{{{{< /pattern >}}}}\n')
    if not T.get("subtopics"):      # LIS, Grid DP, String Matching: one "at a glance" block listing every problem
        c, name = T.get("cheat"), T.get("cheat_title") or T["name"]
        inner = (table(c["headers"], c["rows"], cls="cmp") + "\n" + (f'<p class="dsa-note">{clean(c["note"])}</p>\n' if c.get("note") else "")) if c else ""
        body.append(f'{{{{< pattern n="1" name={yq(sentence(name))} id="{slug(name)}" ids="{",".join(us[pid] for _, pid in order)}" >}}}}\n'
                    f'{inner}{{{{< /pattern >}}}}\n')
        T = dict(T, subtopics=[{"name": name, "ids": [pid for _, pid in order]}])
    fm = {"title": T["name"], "layout": "dsa-chapter", "chapterNum": T["num"], "hue": ch["hue"], "lead": clean(T["lead"]),
          "subtopics": [dict(name=sentence(s["name"]), id=slug(s["name"]), count=len(s["ids"])) for s in T.get("subtopics", [])],
          "count": len(order), "description": re.sub(r"<[^>]+>", "", html.unescape(clean(T["lead"])))[:155],
          "cascade": {"layout": "dsa-problem"}}
    (root / "_index.md").write_text("---\n" + json.dumps(fm, ensure_ascii=False, indent=1) + "\n---\n\n" + "\n".join(body))
    return ch


HUES = ["blue", "teal", "purple", "green", "amber", "coral", "blue"]  # one per chapter group, in order
KIND_HUE = {"Brute force": "coral", "Better": "amber", "Optimal": "green", "Approach": "blue"}


def main():
    import shutil
    shutil.rmtree(SITE / "content/notes/dsa", ignore_errors=True)
    mods = [importlib.import_module(m) for m in BUILD]
    for mod in mods:  # every problem's page, so related links can cross chapters
        cs = slug(mod.TOPIC["name"])
        for p in mod.PROBLEMS:
            if p.get("lc"):
                GLOBAL_INDEX.setdefault(p["lc"], f"/notes/dsa/{cs}/{slug(p['title'])}/")
    built, counts = {}, {}
    for mod in mods:
        built[mod.TOPIC["num"]] = chapter(mod)
        counts[mod.TOPIC["num"]] = len(mod.PROBLEMS)
    parts = []
    for gi, (pname, chs) in enumerate(CHAPTERS):
        parts.append({"name": pname, "hue": HUES[gi], "chapters": [
            {"num": n, "name": nm, "count": counts.get(n, 0), "slug": slug(nm), "built": n in built} for n, nm in chs]})
    (SITE / "data/dsa.json").write_text(json.dumps({"parts": parts}, ensure_ascii=False, indent=1))
    home = {"title": "Data structures & algorithms", "layout": "dsa-home",
            "description": f"{len(built)} patterns and {sum(counts.values())} problems, each worked up to three ways in Swift, "
                           "with a traced example and the clue that points to the pattern."}
    (SITE / "content/notes/dsa/_index.md").write_text("---\n" + json.dumps(home, indent=1) + "\n---\n")
    print("exported", list(built))


main()
