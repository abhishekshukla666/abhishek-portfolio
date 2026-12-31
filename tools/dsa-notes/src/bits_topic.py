# Topic 10 · Bit Manipulation (AlgoMaster AM-600, sub-topic layout, Dec 2026).
# Reuses the tested problems from the earlier Bit Manipulation module.
# Missing Number and Set Mismatch moved to AM-600's Cyclic Sort topic.
import bits

_BY_ID = {p["id"]: p for p in bits.PROBLEMS}

TOPIC = {
    "num": "10",
    "name": "Bit Manipulation",
    "slug": "bits",  # keeps the old checkbox progress
    "lead": "A handful of identities do most of the work: XOR cancels pairs, <code>x &amp; (x − 1)</code> clears the lowest set bit, and a mask isolates the bits you care about. Learn the toolkit below; every problem is a short combination of these moves.",
    "cheat_title": bits.TOPIC["cheat_title"],
    "cheat_mono": True,
    "cheat": bits.TOPIC["cheat"],
    "subtopics": [
        {"name": "XOR Tricks",
         "spot": "everything appears in pairs (or triples) except the one or two values you want.",
         "move": "XOR cancels equal values (x ^ x = 0); for triples, count each bit mod 3; for two singles, split on a differing bit.",
         "template": """var x = 0
for v in nums { x ^= v }  // pairs cancel
return x                  // the single one""",
         "ids": ["single-number", "single-number-ii", "single-number-iii"]},
        {"name": "Bit Counting",
         "spot": "how many bits are set, in one number, in many, or in the difference of two.",
         "move": "x &amp; (x − 1) drops the lowest set bit; reuse smaller answers (bits[i] = bits[i &gt;&gt; 1] + (i &amp; 1)).",
         "template": """var n = x, count = 0
while n != 0 {
    n &= n - 1  // drop the lowest set bit
    count += 1
}""",
         "ids": ["number-of-1-bits", "counting-bits", "hamming-distance"]},
        {"name": "Bit Masking",
         "spot": "test, set, move or combine specific bits: powers of two, reversing, ranges, adding without +.",
         "move": "shifts build masks; AND tests or clears, OR sets, XOR adds without carry.",
         "template": """let isSet = (x >> i) & 1 == 1
x |= 1 << i      // set bit i
x &= ~(1 << i)   // clear bit i""",
         "ids": ["power-of-two", "reverse-bits", "range-bitwise-and", "sum-of-two-integers"]},
    ],
}

PROBLEMS = [_BY_ID[pid] for s in TOPIC["subtopics"] for pid in s["ids"]]
