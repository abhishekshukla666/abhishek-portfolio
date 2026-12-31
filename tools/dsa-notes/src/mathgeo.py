# Topic 34 · Math and Geometry (AlgoMaster AM-600, sub-topic layout). 16 problems.
# Tested in /home/claude/tests/mg_ports.py.

PAL_NUM = {
 "id": "palindrome-number", "lc": 9, "title": "Palindrome Number", "diff": "Easy",
 "tags": ["Digits", "Math"], "tech": "Reverse only the second half of the digits",
 "problem": ["Return true if the integer x reads the same forwards and backwards.",
             "Negatives are never palindromes (the minus sign), and neither is a number ending in 0 other than 0 itself. For the rest, peel digits off the end into a reversed number until it is at least as large as what's left; then the two halves must match (dropping the middle digit for odd lengths). Reversing only half avoids overflow."],
 "bullets": ["−2³¹ ≤ x ≤ 2³¹ − 1. Follow-up: without converting to a string."],
 "example": "121 → true\n-121 → false\n10 → false",
 "example_note": "-121 reads 121- backwards.",
 "approaches": [
  {"title": "Compare with the string reversed", "time": "O(d)", "space": "O(d)",
   "intuition": "the definition, directly on the decimal string.",
   "steps": ["s = String(x).", "s == reversed s."],
   "note": "The follow-up forbids this.",
   "code": """func isPalindrome(_ x: Int) -> Bool {
    let s = Array(String(x))
    return s == s.reversed()
}"""},
  {"title": "Reverse the whole number", "time": "O(d)", "space": "O(1)",
   "intuition": "build the reversed number digit by digit and compare.",
   "steps": ["Negative → false.", "r = r · 10 + x % 10 until x is 0.", "r == original."],
   "note": "Fine with 64-bit Int; could overflow in 32-bit.",
   "code": """func isPalindrome(_ x: Int) -> Bool {
    if x < 0 { return false }
    var n = x, r = 0
    while n > 0 {
        r = r * 10 + n % 10
        n /= 10
    }
    return r == x
}"""},
  {"title": "Reverse half the digits", "time": "O(d)", "space": "O(1)",
   "intuition": "stop when the reversed part catches up with the remaining part. Even length: they're equal. Odd length: drop the middle digit from r.",
   "steps": ["x &lt; 0 or (ends in 0 and x ≠ 0) → false.", "While x &gt; r: move a digit.", "x == r || x == r / 10."],
   "note": "Never overflows, since r never exceeds the half.",
   "code": """func isPalindrome(_ x: Int) -> Bool {
    if x < 0 || (x % 10 == 0 && x != 0) { return false }
    var x = x, r = 0
    while x > r {  // until halves meet
        r = r * 10 + x % 10
        x /= 10
    }
    return x == r || x == r / 10  // r / 10 drops the middle
}"""},
 ],
 "dry": {"intro": "x = 1221 · approach 3",
  "headers": ["x", "r", "x &gt; r?"],
  "rows": [["1221","0","yes"],["122","1","yes"],["12","12","no → 12 == 12 ✓"]],
  "hit": 2},
 "side": [["String", "O(d)", "O(d)", "Quickest to write"],
          ["Full reverse", "O(d)", "O(1)", "64-bit safe"],
          ["Half reverse", "O(d)", "O(1)", "Default answer"]],
 "trigger": "Digit-symmetry checks <b>without strings</b> → % 10 and / 10, reversing only half.",
 "edges": "0 → true · trailing zero → false · negatives → false.",
 "related": "#7 Reverse Integer · #125 Valid Palindrome · #234 Palindrome Linked List",
 "recall": "while x &gt; r: r = r·10 + x%10, x /= 10; x == r || x == r/10.",
}

PLUS_ONE = {
 "id": "plus-one", "lc": 66, "title": "Plus One", "diff": "Easy",
 "tags": ["Digits", "Carry"], "tech": "Trailing 9s become 0; the first non-9 gets +1",
 "problem": ["digits is a large integer, most significant digit first. Add one and return the resulting digits.",
             "Adding one changes only the trailing run of 9s (each becomes 0) and the digit just before them (which goes up by 1). If every digit was 9, the answer is 1 followed by zeros."],
 "bullets": ["1 ≤ digits.length ≤ 100; no leading zeros except the number 0."],
 "example": "[1, 2, 3] → [1, 2, 4]\n[9, 9] → [1, 0, 0]\n[4, 3, 2, 1] → [4, 3, 2, 2]",
 "example_note": "Up to 100 digits: too big for Int, so work on the array.",
 "approaches": [
  {"title": "Schoolbook addition with a carry", "time": "O(n)", "space": "O(n)",
   "intuition": "add 1 at the end and carry leftwards like on paper.",
   "steps": ["carry = 1.", "From the right: sum = d + carry; d = sum % 10; carry = sum / 10.", "Leftover carry → prepend 1."],
   "note": "Generalises to adding any number.",
   "code": """func plusOne(_ digits: [Int]) -> [Int] {
    var d = digits, carry = 1
    for i in stride(from: d.count - 1, through: 0, by: -1) {
        let sum = d[i] + carry
        d[i] = sum % 10
        carry = sum / 10
    }
    return carry > 0 ? [1] + d : d
}"""},
  {"title": "Stop at the first non-9", "time": "O(n)", "space": "O(1) usually",
   "intuition": "walk from the right: a digit below 9 just increments and we're done; a 9 becomes 0 and we keep going.",
   "steps": ["d[i] &lt; 9 → d[i] += 1, return.", "Else d[i] = 0.", "All 9s → [1] + zeros."],
   "note": "Most inputs return after one step.",
   "code": """func plusOne(_ digits: [Int]) -> [Int] {
    var d = digits
    for i in stride(from: d.count - 1, through: 0, by: -1) {
        if d[i] < 9 {
            d[i] += 1
            return d  // no further carry
        }
        d[i] = 0
    }
    return [1] + d  // all nines
}"""},
 ],
 "dry": {"intro": "[1, 2, 9] and [9, 9] · approach 2",
  "headers": ["Input", "Steps", "Result"],
  "rows": [["[1, 2, 9]","9 → 0, then 2 → 3","[1, 3, 0]"],["[9, 9]","9 → 0, 9 → 0, all nines","[1, 0, 0] ✓"]],
  "hit": 1},
 "side": [["Carry loop", "O(n)", "O(n)", "General addition"],
          ["First non-9", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Arithmetic on <b>digit arrays</b> → carry from the right; special-case all 9s.",
 "edges": "[0] → [1] · all 9s grows the array · a single digit.",
 "related": "#67 Add Binary · #415 Add Strings · #43 Multiply Strings",
 "recall": "from right: &lt; 9 → +1 and return; else 0; all 9s → [1] + d.",
}

ROMAN = {
 "id": "roman-to-integer", "lc": 13, "title": "Roman to Integer", "diff": "Easy",
 "tags": ["Strings", "Lookup"], "tech": "A smaller symbol before a larger one is subtracted",
 "problem": ["Convert a Roman numeral (I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000) to an integer.",
             "Symbols are normally added. The six subtractive pairs (IV, IX, XL, XC, CD, CM) place a smaller symbol right before a larger one. So a symbol is subtracted exactly when the next symbol is larger."],
 "bullets": ["1 ≤ length ≤ 15; a valid numeral in 1 … 3999."],
 "example": "\"III\" → 3\n\"LVIII\" → 58\n\"MCMXCIV\" → 1994",
 "example_note": "1994 = M + CM + XC + IV.",
 "approaches": [
  {"title": "Match two-letter pairs first", "time": "O(n)", "space": "O(1)",
   "intuition": "at each position, if the next two letters are a subtractive pair, take its value and skip two; otherwise take one symbol.",
   "steps": ["Table of the 6 pairs.", "Pair matches → add, i += 2.", "Else add the single symbol."],
   "note": "Mirrors how the numeral is written.",
   "code": """func romanToInt(_ s: String) -> Int {
    let one: [Character: Int] = ["I": 1, "V": 5, "X": 10, "L": 50,
                                 "C": 100, "D": 500, "M": 1000]
    let two = ["IV": 4, "IX": 9, "XL": 40, "XC": 90,
               "CD": 400, "CM": 900]
    let c = Array(s)
    var i = 0, total = 0
    while i < c.count {
        if i + 1 < c.count, let v = two[String(c[i...i + 1])] {
            total += v
            i += 2
        } else {
            total += one[c[i]]!
            i += 1
        }
    }
    return total
}"""},
  {"title": "Subtract when the next is larger", "time": "O(n)", "space": "O(1)",
   "intuition": "one pass, one table: subtract the value if the following symbol is bigger, else add it.",
   "steps": ["v = value(c[i]).", "Next value &gt; v → total −= v; else total += v."],
   "note": "No pair table needed.",
   "code": """func romanToInt(_ s: String) -> Int {
    let value: [Character: Int] = ["I": 1, "V": 5, "X": 10, "L": 50,
                                   "C": 100, "D": 500, "M": 1000]
    let v = s.map { value[$0]! }
    var total = 0
    for i in v.indices {
        if i + 1 < v.count && v[i + 1] > v[i] { total -= v[i] }
        else { total += v[i] }  // smaller before larger subtracts
    }
    return total
}"""},
 ],
 "dry": {"intro": "\"MCMXCIV\" · approach 2",
  "headers": ["Symbol", "Next", "Action", "Total"],
  "rows": [["M","C","+1000","1000"],["C","M","−100","900"],["M","X","+1000","1900"],["X","C","−10","1890"],["C","I","+100","1990"],["I","V","−1","1989"],["V","—","+5","1994 ✓"]],
  "hit": 6},
 "side": [["Pairs first", "O(n)", "O(1)", "Mirrors the rules"],
          ["Look ahead", "O(n)", "O(1)", "Default answer"]],
 "trigger": "Symbol systems where <b>order changes the sign</b> → compare each value with the next.",
 "edges": "Single symbol · \"MMMCMXCIX\" = 3999 · only additive symbols.",
 "related": "#12 Integer to Roman · #168 Excel Sheet Column Title · #171 Excel Sheet Column Number",
 "recall": "next &gt; current → subtract, else add.",
}

EXCEL = {
 "id": "excel-sheet-column-title", "lc": 168, "title": "Excel Sheet Column Title", "diff": "Easy",
 "tags": ["Base conversion", "Bijective base 26"], "tech": "Subtract 1 before each % 26: there is no zero digit",
 "problem": ["Given a column number, return its Excel title: 1 → A, 26 → Z, 27 → AA, 28 → AB, …",
             "It looks like base 26, but the digits run 1 … 26 (A … Z) with no zero. Subtracting 1 before each step shifts them to 0 … 25, so n % 26 gives the letter and n / 26 the rest."],
 "bullets": ["1 ≤ columnNumber ≤ 2³¹ − 1."],
 "example": "1 → \"A\"\n28 → \"AB\"\n701 → \"ZY\"",
 "example_note": "701 = 26 · 26 + 25 → Z (26), Y (25).",
 "approaches": [
  {"title": "Skip whole lengths, then plain base 26", "time": "O(log n)", "space": "O(log n)",
   "intuition": "there are 26 titles of length 1, 26² of length 2, … Find the length L, then the offset inside that block is an ordinary L-digit base-26 number with A = 0.",
   "steps": ["Grow L while n is beyond the first 26 + 26² + … titles.", "k = offset inside the block.", "Write k in base 26 with L digits."],
   "note": "Explains why the −1 trick works.",
   "code": """func convertToTitle(_ columnNumber: Int) -> String {
    var length = 1, first = 1, block = 26  // first number of each length
    while columnNumber >= first + block {
        first += block
        block *= 26
        length += 1
    }
    var k = columnNumber - first, out: [Character] = []
    for _ in 0..<length {
        out.append(Character(UnicodeScalar(65 + k % 26)!))
        k /= 26
    }
    return String(out.reversed())
}"""},
  {"title": "Subtract 1, then % 26", "time": "O(log n)", "space": "O(log n)",
   "intuition": "n − 1 turns the 1 … 26 digit into 0 … 25. Take the letter, divide, repeat.",
   "steps": ["n −= 1.", "letter = A + n % 26; n /= 26.", "Repeat while n &gt; 0; reverse."],
   "note": "Forgetting the −1 turns 26 into \"A@\".",
   "code": """func convertToTitle(_ columnNumber: Int) -> String {
    var n = columnNumber, out: [Character] = []
    while n > 0 {
        n -= 1  // digits are 1…26, not 0…25
        out.append(Character(UnicodeScalar(65 + n % 26)!))
        n /= 26
    }
    return String(out.reversed())
}"""},
 ],
 "dry": {"intro": "701 · approach 2",
  "headers": ["n before", "n − 1", "% 26", "Letter", "n after"],
  "rows": [["701","700","24","Y","26"],["26","25","25","Z","0 → \"ZY\" ✓"]],
  "hit": 1},
 "side": [["Block offset", "O(log n)", "O(log n)", "Explains the system"],
          ["−1 then % 26", "O(log n)", "O(log n)", "Default answer"]],
 "trigger": "Base conversion with digits <b>1 … k (no zero)</b> → subtract 1 before taking % k.",
 "edges": "26 → Z · 27 → AA · 2³¹ − 1 → FXSHRXW.",
 "related": "#171 Excel Sheet Column Number · #13 Roman to Integer · #504 Base 7",
 "recall": "while n &gt; 0: n −= 1; letter n % 26; n /= 26; reverse.",
}

GCD_STRINGS = {
 "id": "gcd-of-strings", "lc": 1071, "title": "Greatest Common Divisor of Strings", "diff": "Easy",
 "tags": ["Strings", "GCD"], "tech": "A common divisor exists iff a + b == b + a; its length is gcd(|a|, |b|)",
 "problem": ["t divides s if s is t repeated some number of times. Return the longest string that divides both str1 and str2.",
             "If both are repeats of some t, then str1 + str2 and str2 + str1 are the same string (both are t repeated). Conversely, if they're equal, both strings are repeats of a common block, and the longest such block has length gcd(|str1|, |str2|)."],
 "bullets": ["1 ≤ lengths ≤ 1000; uppercase letters."],
 "example": "\"ABCABC\", \"ABC\" → \"ABC\"\n\"ABABAB\", \"ABAB\" → \"AB\"\n\"LEET\", \"CODE\" → \"\"",
 "example_note": "Second: gcd(6, 4) = 2.",
 "approaches": [
  {"title": "Try each length from the largest", "time": "O(min · (n + m))", "space": "O(n + m)",
   "intuition": "a candidate must be a prefix whose length divides both lengths. Test from the longest down.",
   "steps": ["For L = min length down to 1, dividing both lengths.", "prefix repeated reproduces both → return it.", "Else \"\"."],
   "note": "Clear and fast enough at length 1000.",
   "code": """func gcdOfStrings(_ str1: String, _ str2: String) -> String {
    let a = Array(str1), b = Array(str2)
    for L in stride(from: min(a.count, b.count), through: 1, by: -1)
        where a.count % L == 0 && b.count % L == 0 {
        let t = Array(a[0..<L])
        func tiles(_ s: [Character]) -> Bool {  // s = t repeated?
            s.indices.allSatisfy { s[$0] == t[$0 % L] }
        }
        if tiles(a) && tiles(b) { return String(t) }
    }
    return ""
}"""},
  {"title": "Concatenation test + gcd of lengths", "time": "O(n + m)", "space": "O(n + m)",
   "intuition": "str1 + str2 == str2 + str1 decides existence; the prefix of length gcd(|str1|, |str2|) is the answer.",
   "steps": ["Unequal concatenations → \"\".", "g = gcd(n, m) with Euclid.", "Return the first g characters."],
   "note": "Euclid's algorithm: gcd(a, b) = gcd(b, a % b).",
   "code": """func gcdOfStrings(_ str1: String, _ str2: String) -> String {
    guard str1 + str2 == str2 + str1 else { return "" }
    func gcd(_ a: Int, _ b: Int) -> Int { b == 0 ? a : gcd(b, a % b) }
    let g = gcd(str1.count, str2.count)
    return String(str1.prefix(g))
}"""},
 ],
 "dry": {"intro": "\"ABABAB\", \"ABAB\" · approach 2",
  "headers": ["Step", "Value"],
  "rows": [["a + b","ABABABABAB"],["b + a","ABABABABAB (equal)"],["gcd(6, 4)","gcd(4, 2) = gcd(2, 0) = 2"],["prefix","\"AB\" ✓"]],
  "hit": 3},
 "side": [["Try lengths", "O(min·(n+m))", "O(n+m)", "Shows the definition"],
          ["Concat + gcd", "O(n+m)", "O(n+m)", "Default answer"]],
 "trigger": "Common <b>repeating block</b> of two strings → a + b == b + a, then gcd of lengths.",
 "edges": "No common block → \"\" · identical strings → the string · one a repeat of the other.",
 "related": "#459 Repeated Substring Pattern · #914 X of a Kind in a Deck · #1979 GCD of Array",
 "recall": "a + b == b + a ? prefix(gcd(|a|, |b|)) : \"\".",
}

REVERSE_INT = {
 "id": "reverse-integer", "lc": 7, "title": "Reverse Integer", "diff": "Medium",
 "tags": ["Digits", "Overflow"], "tech": "Check for overflow before r · 10 + d",
 "problem": ["Reverse the digits of a signed 32-bit integer x. If the result leaves [−2³¹, 2³¹ − 1], return 0. Assume you can't store 64-bit integers.",
             "Pop digits with x % 10 and push them onto r with r · 10 + d. Swift's % keeps the sign of x, so negatives work without special cases. The only danger is overflow, which can be detected before the push by comparing r with Int32.max / 10."],
 "bullets": ["−2³¹ ≤ x ≤ 2³¹ − 1."],
 "example": "123 → 321\n-123 → -321\n120 → 21\n1534236469 → 0",
 "example_note": "Last: 9646324351 doesn't fit in 32 bits.",
 "approaches": [
  {"title": "Reverse in 64 bits, then range-check", "time": "O(d)", "space": "O(1)",
   "intuition": "Swift's Int is 64-bit, so the reversed value can't overflow it; just check the 32-bit range at the end.",
   "steps": ["r = r · 10 + x % 10; x /= 10.", "Return r if it fits in Int32, else 0."],
   "note": "Violates the problem's \"no 64-bit\" assumption, but simple.",
   "code": """func reverse(_ x: Int) -> Int {
    var x = x, r = 0
    while x != 0 {
        r = r * 10 + x % 10  // % keeps the sign
        x /= 10
    }
    return Int(Int32.min)...Int(Int32.max) ~= r ? r : 0
}"""},
  {"title": "Overflow check before each push", "time": "O(d)", "space": "O(1)",
   "intuition": "r · 10 + d overflows exactly when r &gt; max / 10, or r == max / 10 and d &gt; 7 (max = 2147483647). The negative side mirrors with −8.",
   "steps": ["d = x % 10; x /= 10.", "Would overflow → 0.", "r = r · 10 + d."],
   "note": "Works with Int32 throughout.",
   "code": """func reverse(_ x: Int) -> Int {
    let hi = Int(Int32.max), lo = Int(Int32.min)
    var x = x, r = 0
    while x != 0 {
        let d = x % 10
        x /= 10
        if r > hi / 10 || (r == hi / 10 && d > 7) { return 0 }
        if r < lo / 10 || (r == lo / 10 && d < -8) { return 0 }
        r = r * 10 + d  // safe now
    }
    return r
}"""},
 ],
 "dry": {"intro": "x = -123 · approach 2",
  "headers": ["x", "d", "r after"],
  "rows": [["-123","-3","-3"],["-12","-2","-32"],["-1","-1","-321 ✓"]],
  "hit": 2},
 "side": [["64-bit + check", "O(d)", "O(1)", "When Int is 64-bit"],
          ["Pre-push check", "O(d)", "O(1)", "Default answer"]],
 "trigger": "Building a number digit by digit under a <b>fixed-width limit</b> → test r against max / 10 before multiplying.",
 "edges": "Trailing zeros vanish · Int32.min → 0 · single digit.",
 "related": "#9 Palindrome Number · #8 String to Integer (atoi) · #190 Reverse Bits",
 "recall": "d = x % 10; overflow if r &gt; max/10 or (== and d &gt; 7); r = r·10 + d.",
}

MULTIPLY = {
 "id": "multiply-strings", "lc": 43, "title": "Multiply Strings", "diff": "Medium",
 "tags": ["Big numbers", "Schoolbook multiplication"], "tech": "Digit i × digit j lands in positions i + j and i + j + 1",
 "problem": ["num1 and num2 are non-negative integers as strings. Return their product as a string, without converting them to integers directly.",
             "Long multiplication by hand: each pair of digits multiplies into a two-digit number. The product of num1[i] and num2[j] belongs at positions i + j (tens) and i + j + 1 (units) of an n + m digit result. Add into an array, carrying as you go, then strip leading zeros."],
 "bullets": ["1 ≤ lengths ≤ 200; digits only; no leading zeros except \"0\"."],
 "example": "\"2\", \"3\" → \"6\"\n\"123\", \"456\" → \"56088\"",
 "example_note": "A 3-digit × 3-digit product has at most 6 digits.",
 "approaches": [
  {"title": "Add shifted partial products", "time": "O(n · m)", "space": "O(n + m)",
   "intuition": "multiply num1 by each digit of num2 (with a carry), shift by that digit's position, and add into a running total.",
   "steps": ["For each digit of num2 from the right: partial = num1 × digit.", "Append k zeros (k = position).", "total = add(total, partial)."],
   "note": "Two helpers: string × digit and string + string.",
   "code": """func multiply(_ num1: String, _ num2: String) -> String {
    if num1 == "0" || num2 == "0" { return "0" }
    let a = num1.reversed().map { Int($0.asciiValue! - 48) }
    var total: [Int] = []  // little-endian digits
    for (k, ch) in num2.reversed().enumerated() {
        let d = Int(ch.asciiValue! - 48)
        var part = [Int](repeating: 0, count: k), carry = 0
        for x in a {  // a × d, shifted by k
            let p = x * d + carry
            part.append(p % 10)
            carry = p / 10
        }
        if carry > 0 { part.append(carry) }
        var sum: [Int] = []
        carry = 0
        for i in 0..<max(total.count, part.count) {  // total += part
            let s = (i < total.count ? total[i] : 0)
                  + (i < part.count ? part[i] : 0) + carry
            sum.append(s % 10)
            carry = s / 10
        }
        if carry > 0 { sum.append(carry) }
        total = sum
    }
    return String(total.reversed().map { Character(String($0)) })
}"""},
  {"title": "One result array, positions i + j", "time": "O(n · m)", "space": "O(n + m)",
   "intuition": "for every pair, add the product plus what's already at i + j + 1; keep the units digit there and push the tens to i + j.",
   "steps": ["res = n + m zeros.", "p = a[i] · b[j] + res[i + j + 1]; res[i + j + 1] = p % 10; res[i + j] += p / 10.", "Skip leading zeros."],
   "note": "res[i + j] may briefly exceed 9; a later step normalises it.",
   "code": """func multiply(_ num1: String, _ num2: String) -> String {
    if num1 == "0" || num2 == "0" { return "0" }
    let a = num1.map { Int($0.asciiValue! - 48) }
    let b = num2.map { Int($0.asciiValue! - 48) }
    var res = [Int](repeating: 0, count: a.count + b.count)
    for i in stride(from: a.count - 1, through: 0, by: -1) {
        for j in stride(from: b.count - 1, through: 0, by: -1) {
            let p = a[i] * b[j] + res[i + j + 1]
            res[i + j + 1] = p % 10  // units
            res[i + j] += p / 10  // tens carried left
        }
    }
    let digits = res.drop { $0 == 0 }  // at most one leading zero
    return String(digits.map { Character(String($0)) })
}"""},
 ],
 "dry": {"intro": "\"123\" × \"456\" · approach 2 (res after each i)",
  "headers": ["i (digit)", "res", "Meaning"],
  "rows": [["2 (3)","0 0 1 3 6 8","3 × 456 = 1368"],["1 (2)","0 1 0 4 8 8","+ 9120 = 10488"],["0 (1)","0 5 6 0 8 8","+ 45600 = 56088 ✓"]],
  "hit": 2},
 "side": [["Shifted partials", "O(nm)", "O(n+m)", "Mirrors paper method"],
          ["Position array", "O(nm)", "O(n+m)", "Default answer"]],
 "trigger": "Arithmetic on numbers <b>too big for Int</b> → digit arrays; product digits land at i + j and i + j + 1.",
 "edges": "Either \"0\" → \"0\" · single digits · result with no leading carry.",
 "related": "#415 Add Strings · #66 Plus One · #67 Add Binary",
 "recall": "p = a[i]·b[j] + res[i+j+1]; res[i+j+1] = p%10; res[i+j] += p/10.",
}

TRAILING_ZEROS = {
 "id": "factorial-trailing-zeroes", "lc": 172, "title": "Factorial Trailing Zeroes", "diff": "Medium",
 "tags": ["Math", "Prime factors"], "tech": "Count factors of 5: n/5 + n/25 + n/125 + …",
 "problem": ["Return the number of trailing zeros in n!.",
             "Each trailing zero is a factor 10 = 2 · 5. Factors of 2 are far more common than 5s, so count the 5s. Every multiple of 5 gives one, every multiple of 25 one more, every multiple of 125 another, and so on."],
 "bullets": ["0 ≤ n ≤ 10⁴. Follow-up: O(log n)."],
 "example": "3 → 0\n5 → 1\n25 → 6",
 "example_note": "25! has 5, 10, 15, 20 (one 5 each) and 25 (two).",
 "approaches": [
  {"title": "Count 5s in each multiple of 5", "time": "O(n)", "space": "O(1)",
   "intuition": "for every multiple of 5 up to n, divide out 5s and count them.",
   "steps": ["For i = 5, 10, … ≤ n.", "While i % 5 == 0: count, i /= 5."],
   "note": "Computing n! itself overflows almost immediately.",
   "code": """func trailingZeroes(_ n: Int) -> Int {
    var count = 0
    for i in stride(from: 5, through: n, by: 5) {
        var x = i
        while x % 5 == 0 {  // each factor 5 pairs with a 2
            count += 1
            x /= 5
        }
    }
    return count
}"""},
  {"title": "Sum of n / 5ᵏ", "time": "O(log n)", "space": "O(1)",
   "intuition": "⌊n/5⌋ multiples of 5, ⌊n/25⌋ of 25 (each adds one more), … Dividing n by 5 repeatedly adds all of them.",
   "steps": ["n /= 5; count += n.", "Repeat until n is 0."],
   "note": "Legendre's formula for the exponent of 5 in n!.",
   "code": """func trailingZeroes(_ n: Int) -> Int {
    var n = n, count = 0
    while n > 0 {
        n /= 5
        count += n  // multiples of 5, 25, 125, …
    }
    return count
}"""},
 ],
 "dry": {"intro": "n = 100 · approach 2",
  "headers": ["n after / 5", "count"],
  "rows": [["20","20"],["4","24"],["0","24 ✓"]],
  "hit": 2},
 "side": [["Per multiple", "O(n)", "O(1)", "Shows the idea"],
          ["Sum n / 5ᵏ", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Trailing zeros or a prime's power in <b>n!</b> → Legendre: Σ ⌊n / pᵏ⌋.",
 "edges": "n = 0 → 0 · n &lt; 5 → 0 · powers of 5 add extra.",
 "related": "#793 Preimage Size of Factorial Zeroes · #204 Count Primes · #263 Ugly Number",
 "recall": "while n &gt; 0: n /= 5; count += n.",
}

UGLY = {
 "id": "ugly-number", "lc": 263, "title": "Ugly Number", "diff": "Easy",
 "tags": ["Math", "Prime factors"], "tech": "Divide out 2, 3 and 5; ugly iff 1 remains",
 "problem": ["An ugly number is a positive integer whose only prime factors are 2, 3 and 5. Return true if n is ugly.",
             "Remove every factor 2, then 3, then 5. If anything other than 1 is left, it has another prime factor. Zero and negatives are not ugly."],
 "bullets": ["−2³¹ ≤ n ≤ 2³¹ − 1."],
 "example": "6 → true\n1 → true\n14 → false",
 "example_note": "1 has no prime factors, so it counts. 14 = 2 · 7.",
 "approaches": [
  {"title": "Check every prime factor", "time": "O(√n)", "space": "O(1)",
   "intuition": "factor n by trial division and reject if any prime factor exceeds 5.",
   "steps": ["n ≤ 0 → false.", "For d = 2, 3, …, d² ≤ n: divide out d; d &gt; 5 → false.", "Leftover n &gt; 5 → false."],
   "note": "Works for any \"allowed primes\" set.",
   "code": """func isUgly(_ n: Int) -> Bool {
    if n <= 0 { return false }
    var n = n, d = 2
    while d * d <= n {
        while n % d == 0 {
            if d > 5 { return false }  // a bigger prime factor
            n /= d
        }
        d += 1
    }
    return n <= 5  // leftover is 1 or a prime
}"""},
  {"title": "Divide out 2, 3, 5", "time": "O(log n)", "space": "O(1)",
   "intuition": "only three divisors matter.",
   "steps": ["n ≤ 0 → false.", "For p in [2, 3, 5]: while divisible, divide.", "Return n == 1."],
   "note": "Each division at least halves n.",
   "code": """func isUgly(_ n: Int) -> Bool {
    if n <= 0 { return false }
    var n = n
    for p in [2, 3, 5] {
        while n % p == 0 { n /= p }
    }
    return n == 1
}"""},
 ],
 "dry": {"intro": "n = 300 and 14 · approach 2",
  "headers": ["n", "After 2s", "After 3s", "After 5s", "Ugly?"],
  "rows": [["300","75","25","1","yes ✓"],["14","7","7","7","no"]],
  "hit": 0},
 "side": [["Trial division", "O(√n)", "O(1)", "Any prime set"],
          ["Divide 2, 3, 5", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Is n built only from <b>a few given primes</b> → divide them out and check for 1.",
 "edges": "0 and negatives → false · 1 → true · a large prime → false.",
 "related": "#264 Ugly Number II · #313 Super Ugly Number · #1201 Ugly Number III",
 "recall": "for p in 2, 3, 5: while n % p == 0: n /= p; return n == 1.",
}

UGLY2 = {
 "id": "ugly-number-ii", "lc": 264, "title": "Ugly Number II", "diff": "Medium",
 "tags": ["DP", "Three pointers", "Heap"], "tech": "Next ugly = min(u[i2]·2, u[i3]·3, u[i5]·5)",
 "problem": ["Return the n-th ugly number (positive numbers whose only prime factors are 2, 3 and 5), starting 1, 2, 3, 4, 5, 6, 8, …",
             "Every ugly number after 1 is a smaller ugly number times 2, 3 or 5. Keep the sequence and three pointers, one per factor, at the smallest element whose product hasn't been used yet. The next number is the smallest of the three candidates; advance every pointer that produced it, which also removes duplicates like 6 = 2·3 = 3·2."],
 "bullets": ["1 ≤ n ≤ 1690."],
 "example": "n = 10 → 12\nn = 1 → 1",
 "example_note": "1, 2, 3, 4, 5, 6, 8, 9, 10, 12.",
 "approaches": [
  {"title": "Test numbers one by one", "time": "O(answer · log)", "space": "O(1)",
   "intuition": "count upward with the Ugly Number check until n have been found.",
   "steps": ["x = 0, found = 0.", "x += 1; if ugly(x), found += 1.", "Stop at found == n."],
   "note": "The 1690th is 2 123 366 400: far too slow.",
   "code": """func nthUglyNumber(_ n: Int) -> Int {
    func ugly(_ x: Int) -> Bool {
        var x = x
        for p in [2, 3, 5] { while x % p == 0 { x /= p } }
        return x == 1
    }
    var x = 0, found = 0
    while found < n {
        x += 1
        if ugly(x) { found += 1 }
    }
    return x
}"""},
  {"title": "Min-heap with a seen set", "time": "O(n log n)", "space": "O(n)",
   "intuition": "pop the smallest; push its ×2, ×3, ×5 if new. The i-th pop is the i-th ugly number.",
   "steps": ["Heap = [1].", "n − 1 times: pop x, push 2x, 3x, 5x (skipping seen).", "Return the top."],
   "note": "The seen set stops 6 being pushed twice.",
   "code": """func nthUglyNumber(_ n: Int) -> Int {
    var h = Heap<Int> { $0 < $1 }, seen: Set<Int> = [1]
    h.push(1)
    for _ in 1..<n {
        let x = h.pop()!
        for p in [2, 3, 5] where seen.insert(x * p).inserted {
            h.push(x * p)
        }
    }
    return h.top!
}"""},
  {"title": "Three pointers", "time": "O(n)", "space": "O(n)",
   "intuition": "i2, i3, i5 point at the next ugly number to multiply by 2, 3, 5. Append the smallest product; advance every pointer that matches it.",
   "steps": ["u = [1]; i2 = i3 = i5 = 0.", "next = min(u[i2]·2, u[i3]·3, u[i5]·5).", "Advance each pointer whose product == next."],
   "note": "Like merging three sorted lists derived from u itself.",
   "code": """func nthUglyNumber(_ n: Int) -> Int {
    var u = [1], i2 = 0, i3 = 0, i5 = 0
    while u.count < n {
        let a = u[i2] * 2, b = u[i3] * 3, c = u[i5] * 5
        let next = min(a, b, c)
        u.append(next)
        if next == a { i2 += 1 }  // advance all that match
        if next == b { i3 += 1 }
        if next == c { i5 += 1 }
    }
    return u[n - 1]
}"""},
 ],
 "dry": {"intro": "n = 10 · approach 3",
  "headers": ["Candidates ×2, ×3, ×5", "next", "Advanced"],
  "rows": [["2, 3, 5","2","i2"],["4, 3, 5","3","i3"],["4, 6, 5","4","i2"],["6, 6, 5","5","i5"],["6, 6, 10","6","i2, i3"],["8, 9, 10","8, then 9, 10","…"],["12, 12, 15","12 ✓","i2, i3"]],
  "hit": 6},
 "side": [["Test each", "O(ans·log)", "O(1)", "Brute force"],
          ["Heap + set", "O(n log n)", "O(n)", "Generalises"],
          ["Three pointers", "O(n)", "O(n)", "Default answer"]],
 "trigger": "Generate numbers <b>closed under multiplying by a few factors</b> in order → one pointer per factor.",
 "edges": "n = 1 → 1 · duplicate products (advance all matching pointers).",
 "related": "#263 Ugly Number · #313 Super Ugly Number · #23 Merge k Sorted Lists",
 "recall": "next = min(u[i2]·2, u[i3]·3, u[i5]·5); bump all that match.",
}

COUNT_PRIMES = {
 "id": "count-primes", "lc": 204, "title": "Count Primes", "diff": "Medium",
 "tags": ["Sieve of Eratosthenes"], "tech": "Cross out multiples of each prime, starting at p²",
 "problem": ["Return the number of primes strictly less than n.",
             "Testing every number separately repeats the same divisions. The sieve marks all composites at once: for each prime p, cross out p², p² + p, … Starting at p² is enough because smaller multiples k·p (k &lt; p) were already crossed out by k's prime factors. Stop once p² ≥ n."],
 "bullets": ["0 ≤ n ≤ 5 · 10⁶."],
 "example": "10 → 4\n0 → 0\n1 → 0",
 "example_note": "2, 3, 5, 7.",
 "approaches": [
  {"title": "Trial division for each number", "time": "O(n√n)", "space": "O(1)",
   "intuition": "x is prime if no d with d² ≤ x divides it.",
   "steps": ["For x in 2 ..&lt; n.", "Check divisors up to √x.", "Count the primes."],
   "note": "About 10¹⁰ operations at n = 5 · 10⁶.",
   "code": """func countPrimes(_ n: Int) -> Int {
    func isPrime(_ x: Int) -> Bool {
        var d = 2
        while d * d <= x {
            if x % d == 0 { return false }
            d += 1
        }
        return true
    }
    return n < 3 ? 0 : (2..<n).filter(isPrime).count
}"""},
  {"title": "Sieve of Eratosthenes", "time": "O(n log log n)", "space": "O(n)",
   "intuition": "one Boolean per number; every still-unmarked p with p² &lt; n is prime and crosses out its multiples from p².",
   "steps": ["isPrime = true for 2 ..&lt; n.", "For p while p² &lt; n: if isPrime[p], mark p², p² + p, ….", "Count the trues."],
   "note": "The classic answer; a bit array would save memory.",
   "code": """func countPrimes(_ n: Int) -> Int {
    if n < 3 { return 0 }
    var isPrime = [Bool](repeating: true, count: n)
    isPrime[0] = false
    isPrime[1] = false
    var p = 2
    while p * p < n {
        if isPrime[p] {
            for m in stride(from: p * p, to: n, by: p) {
                isPrime[m] = false  // smaller multiples already done
            }
        }
        p += 1
    }
    return isPrime.filter { $0 }.count
}"""},
 ],
 "dry": {"intro": "n = 20 · approach 2",
  "headers": ["p", "Crossed out"],
  "rows": [["2","4 6 8 10 12 14 16 18"],["3","9 (12) 15 (18)"],["4","not prime, skip"],["5","25 ≥ 20, stop"],["left","2 3 5 7 11 13 17 19 → 8 ✓"]],
  "hit": 4},
 "side": [["Trial division", "O(n√n)", "O(1)", "Small n"],
          ["Sieve", "O(n log log n)", "O(n)", "Default answer"]],
 "trigger": "Many prime questions <b>up to n</b> → sieve once, then look up.",
 "edges": "n ≤ 2 → 0 · \"less than n\" excludes n itself · large n memory.",
 "related": "#263 Ugly Number · #2523 Closest Prime Numbers in Range · #172 Factorial Trailing Zeroes",
 "recall": "for p while p² &lt; n: if prime, cross out p², p² + p, …",
}

GOOD_NUMBERS = {
 "id": "count-good-numbers", "lc": 1922, "title": "Count Good Numbers", "diff": "Medium",
 "tags": ["Fast exponentiation", "Modular arithmetic"], "tech": "5^(even slots) · 4^(odd slots) mod 10⁹ + 7",
 "problem": ["A digit string is good if digits at even indices are even (0, 2, 4, 6, 8) and digits at odd indices are prime (2, 3, 5, 7). Return the number of good strings of length n, modulo 10⁹ + 7.",
             "Positions are independent: ⌈n/2⌉ even positions with 5 choices and ⌊n/2⌋ odd positions with 4 choices. The answer is 5^⌈n/2⌉ · 4^⌊n/2⌋. Since n reaches 10¹⁵, compute the powers by repeated squaring."],
 "bullets": ["1 ≤ n ≤ 10¹⁵."],
 "example": "n = 1 → 5\nn = 4 → 400\nn = 50 → 564908303",
 "example_note": "n = 4: 5 · 4 · 5 · 4.",
 "approaches": [
  {"title": "Multiply slot by slot", "time": "O(n)", "space": "O(1)",
   "intuition": "walk the positions multiplying 5 or 4, taking the remainder each time.",
   "steps": ["r = 1.", "Even index × 5, odd × 4, mod 10⁹ + 7."],
   "note": "10¹⁵ steps: far too slow, but obviously correct.",
   "code": """func countGoodNumbers(_ n: Int) -> Int {
    let mod = 1_000_000_007
    var r = 1
    for i in 0..<n {
        r = r * (i % 2 == 0 ? 5 : 4) % mod  // even slot: 5 choices
    }
    return r
}"""},
  {"title": "Fast power", "time": "O(log n)", "space": "O(1)",
   "intuition": "bᵉ: square b and halve e each step; multiply into the result when the low bit of e is 1.",
   "steps": ["pow(5, (n + 1) / 2) · pow(4, n / 2).", "pow: while e &gt; 0, use the low bit, square, shift.", "Reduce mod at every multiplication."],
   "note": "Products stay below (10⁹)², which fits in Int64.",
   "code": """func countGoodNumbers(_ n: Int) -> Int {
    let mod = 1_000_000_007
    func power(_ b: Int, _ e: Int) -> Int {
        var b = b % mod, e = e, r = 1
        while e > 0 {
            if e & 1 == 1 { r = r * b % mod }  // use this bit
            b = b * b % mod
            e >>= 1
        }
        return r
    }
    return power(5, (n + 1) / 2) * power(4, n / 2) % mod
}"""},
 ],
 "dry": {"intro": "power(5, 5) inside n = 10 · approach 2",
  "headers": ["e (binary)", "Low bit", "r", "b"],
  "rows": [["101","1","5","25"],["10","0","5","625"],["1","1","3125 ✓","…"]],
  "hit": 2},
 "side": [["Slot loop", "O(n)", "O(1)", "Brute force"],
          ["Fast power", "O(log n)", "O(1)", "Default answer"]],
 "trigger": "Counting with <b>independent positions</b> and huge n → product of choices via modular fast power.",
 "edges": "n = 1 → 5 · odd n has one extra even slot · reduce mod after every multiply.",
 "related": "#50 Pow(x, n) · #372 Super Pow · #1012 Numbers With Repeated Digits",
 "recall": "5^⌈n/2⌉ · 4^⌊n/2⌋ with square-and-multiply.",
}

VALID_SQUARE = {
 "id": "valid-square", "lc": 593, "title": "Valid Square", "diff": "Medium",
 "tags": ["Geometry", "Distances"], "tech": "Six squared distances: four equal sides, two equal diagonals = 2 · side",
 "problem": ["Given four points in any order, return true if they form a square with positive side length.",
             "Among the six pairwise distances of a square, the four sides are equal and the two diagonals are equal and longer (diagonal² = 2 · side²). Using squared distances keeps everything in integers. Any two distinct values, with no zero, is enough."],
 "bullets": ["−10⁴ ≤ coordinates ≤ 10⁴."],
 "example": "[0,0], [1,1], [1,0], [0,1] → true\n[0,0], [1,1], [1,0], [0,12] → false",
 "example_note": "The points can come in any order.",
 "approaches": [
  {"title": "Sort the six squared distances", "time": "O(1)", "space": "O(1)",
   "intuition": "sorted, a square gives s, s, s, s, d, d with s &gt; 0 and d = 2s.",
   "steps": ["Compute all 6 squared distances.", "Sort.", "Check d[0] &gt; 0, d[0] == d[3], d[4] == d[5] == 2 · d[0]."],
   "note": "The 2s check rules out a rhombus.",
   "code": """func validSquare(_ p1: [Int], _ p2: [Int],
                 _ p3: [Int], _ p4: [Int]) -> Bool {
    let p = [p1, p2, p3, p4]
    func d2(_ a: [Int], _ b: [Int]) -> Int {
        (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])
    }
    var d: [Int] = []
    for i in 0..<4 { for j in i + 1..<4 { d.append(d2(p[i], p[j])) } }
    d.sort()
    return d[0] > 0 && d[0] == d[3] && d[4] == d[5] && d[4] == 2 * d[0]
}"""},
  {"title": "Set of distances", "time": "O(1)", "space": "O(1)",
   "intuition": "for four points, exactly two distinct non-zero distances already forces a square.",
   "steps": ["Insert the 6 squared distances into a set.", "No 0 and exactly 2 values → true."],
   "note": "Shorter, but relies on a geometry fact worth remembering.",
   "code": """func validSquare(_ p1: [Int], _ p2: [Int],
                 _ p3: [Int], _ p4: [Int]) -> Bool {
    let p = [p1, p2, p3, p4]
    var seen = Set<Int>()
    for i in 0..<4 {
        for j in i + 1..<4 {
            let dx = p[i][0] - p[j][0], dy = p[i][1] - p[j][1]
            seen.insert(dx * dx + dy * dy)
        }
    }
    return !seen.contains(0) && seen.count == 2  // side, diagonal
}"""},
 ],
 "dry": {"intro": "[0,0], [1,1], [1,0], [0,1] · approach 1",
  "headers": ["Pair", "Squared distance"],
  "rows": [["(0,0)–(1,1)","2"],["(0,0)–(1,0), (0,0)–(0,1)","1, 1"],["(1,1)–(1,0), (1,1)–(0,1)","1, 1"],["(1,0)–(0,1)","2"],["sorted","1 1 1 1 2 2 → true ✓"]],
  "hit": 4},
 "side": [["Sorted distances", "O(1)", "O(1)", "Explicit checks"],
          ["Distance set", "O(1)", "O(1)", "Shortest"]],
 "trigger": "Shape tests on a <b>few points</b> → compare squared pairwise distances (integers, no square roots).",
 "edges": "Duplicate points → false · rhombus (equal sides, unequal diagonals) · rotated squares.",
 "related": "#939 Minimum Area Rectangle · #963 Minimum Area Rectangle II · #1232 Check If It Is a Straight Line",
 "recall": "6 squared distances: 4 equal sides &gt; 0, 2 diagonals = 2 · side.",
}

MIN_RECT = {
 "id": "minimum-area-rectangle", "lc": 939, "title": "Minimum Area Rectangle", "diff": "Medium",
 "tags": ["Geometry", "Hash set"], "tech": "Two points as a diagonal + set lookup of the other two corners",
 "problem": ["Given distinct points, return the minimum area of a rectangle with sides parallel to the axes whose four corners are all in the set, or 0 if none exists.",
             "An axis-aligned rectangle is fixed by one diagonal: (x1, y1) and (x2, y2) with x1 ≠ x2 and y1 ≠ y2 need (x1, y2) and (x2, y1) as well. Check every pair against a hash set. Alternatively, sweep columns left to right remembering, for each pair of y-values, the last column where both appeared."],
 "bullets": ["1 ≤ n ≤ 500; 0 ≤ coordinates ≤ 4 · 10⁴; points are distinct."],
 "example": "[[1,1],[1,3],[3,1],[3,3],[2,2]] → 4\n[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2",
 "example_note": "Second: x = 3 and x = 4 share y-values 1 and 3.",
 "approaches": [
  {"title": "Every pair as a diagonal", "time": "O(n²)", "space": "O(n)",
   "intuition": "two points with different x and y define a rectangle; it exists if the other two corners are in the set.",
   "steps": ["Put points in a set (key x · 40001 + y).", "For each pair with x and y both different: check the two corners.", "Keep the smallest area."],
   "note": "Each rectangle is found twice (both diagonals); harmless.",
   "code": """func minAreaRect(_ points: [[Int]]) -> Int {
    func key(_ x: Int, _ y: Int) -> Int { x * 40_001 + y }
    let set = Set(points.map { key($0[0], $0[1]) })
    var best = Int.max
    for i in points.indices {
        for j in i + 1..<points.count {
            let (x1, y1) = (points[i][0], points[i][1])
            let (x2, y2) = (points[j][0], points[j][1])
            if x1 == x2 || y1 == y2 { continue }  // not a diagonal
            if set.contains(key(x1, y2)) && set.contains(key(x2, y1)) {
                best = min(best, abs(x1 - x2) * abs(y1 - y2))
            }
        }
    }
    return best == .max ? 0 : best
}"""},
  {"title": "Column sweep with y-pairs", "time": "O(n² ) worst", "space": "O(n²)",
   "intuition": "group points by x. Walking columns in order, every pair (y1, y2) in a column that appeared in an earlier column closes a rectangle whose width is the gap to the last such column.",
   "steps": ["Columns sorted by x, each with sorted y's.", "For each pair (y1, y2): if seen at column x′, area = (x − x′)(y2 − y1).", "Record last[y1, y2] = x."],
   "note": "Only the most recent column can give the narrowest rectangle for that pair.",
   "code": """func minAreaRect(_ points: [[Int]]) -> Int {
    var cols: [Int: [Int]] = [:]
    for p in points { cols[p[0], default: []].append(p[1]) }
    var last: [Int: Int] = [:], best = Int.max  // y-pair → last x
    for x in cols.keys.sorted() {
        let ys = cols[x]!.sorted()
        for i in ys.indices {
            for j in i + 1..<ys.count {
                let pair = ys[i] * 40_001 + ys[j]
                if let px = last[pair] {
                    best = min(best, (x - px) * (ys[j] - ys[i]))
                }
                last[pair] = x
            }
        }
    }
    return best == .max ? 0 : best
}"""},
 ],
 "dry": {"intro": "[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] · approach 2",
  "headers": ["Column x", "Pairs", "Seen before?", "Area"],
  "rows": [["1","(1, 3)","no","—"],["3","(1, 3)","at x = 1","2 · 2 = 4"],["4","(1, 3)","at x = 3","1 · 2 = 2 ✓"]],
  "hit": 2},
 "side": [["Diagonal pairs", "O(n²)", "O(n)", "Default answer"],
          ["Column sweep", "O(n²) worst", "O(n²)", "Many shared columns"]],
 "trigger": "Axis-aligned rectangles from a point set → a <b>diagonal pair + hash lookup</b> of the other corners.",
 "edges": "No rectangle → 0 · collinear points · many points in one column.",
 "related": "#963 Minimum Area Rectangle II · #593 Valid Square · #149 Max Points on a Line",
 "recall": "pair with x1≠x2, y1≠y2; corners (x1, y2), (x2, y1) in set → area.",
}

MIN_RECT2 = {
 "id": "minimum-area-rectangle-ii", "lc": 963, "title": "Minimum Area Rectangle II", "diff": "Medium",
 "tags": ["Geometry", "Hash map"], "tech": "Rectangle diagonals share a midpoint and a length",
 "problem": ["Same as Minimum Area Rectangle, but the sides need not be parallel to the axes. Return the minimum area (answers within 10⁻⁵ are accepted), or 0.",
             "A quadrilateral is a rectangle exactly when its two diagonals have the same midpoint and the same length. Group every pair of points by (sum of x, sum of y, squared length): any two pairs in a group are the diagonals of a rectangle. Its sides are the distances from one diagonal's end to the other diagonal's ends."],
 "bullets": ["1 ≤ n ≤ 50; 0 ≤ coordinates ≤ 4 · 10⁴; distinct points."],
 "example": "[[1,2],[2,1],[1,0],[0,1]] → 2.0\n[[0,1],[2,1],[1,1],[1,0],[2,0]] → 1.0\n[[0,3],[1,2],[3,1],[1,3],[2,1]] → 0",
 "example_note": "First: a square of side √2 rotated 45°.",
 "approaches": [
  {"title": "Right angle + fourth corner", "time": "O(n³)", "space": "O(n)",
   "intuition": "pick a corner a and two others b, c. If ab ⊥ ac (dot product 0), the fourth corner is b + c − a; check the set.",
   "steps": ["For each ordered triple (a, b, c).", "Dot product of b − a and c − a is 0.", "d = b + c − a in set → area = |ab| · |ac|."],
   "note": "n ≤ 50 makes O(n³) fine.",
   "code": """func minAreaFreeRect(_ points: [[Int]]) -> Double {
    let set = Set(points.map { $0[0] * 80_001 + $0[1] })
    var best = Double.infinity
    for a in points {
        for b in points where b != a {
            for c in points where c != a && c != b {
                let (ux, uy) = (b[0] - a[0], b[1] - a[1])
                let (vx, vy) = (c[0] - a[0], c[1] - a[1])
                if ux * vx + uy * vy != 0 { continue }  // not 90°
                let dx = b[0] + c[0] - a[0], dy = b[1] + c[1] - a[1]
                if dx < 0 || dy < 0 || !set.contains(dx * 80_001 + dy) {
                    continue
                }
                let area = (Double(ux * ux + uy * uy)
                            * Double(vx * vx + vy * vy)).squareRoot()
                best = min(best, area)
            }
        }
    }
    return best == .infinity ? 0 : best
}"""},
  {"title": "Group diagonals by midpoint and length", "time": "O(n² + pairs per group²)", "space": "O(n²)",
   "intuition": "key = (x1 + x2, y1 + y2, squared length). Two pairs (a, b) and (c, ·) in a group form a rectangle with sides |ac| and |bc|.",
   "steps": ["Group all pairs by the key.", "For every two pairs in a group: area = |a − c| · |b − c|.", "Keep the minimum."],
   "note": "Using sums instead of midpoints keeps the key in integers.",
   "code": """func minAreaFreeRect(_ points: [[Int]]) -> Double {
    struct Key: Hashable { let sx: Int, sy: Int, len: Int }
    func d2(_ a: [Int], _ b: [Int]) -> Int {
        (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])
    }
    var groups: [Key: [([Int], [Int])]] = [:]
    for i in points.indices {
        for j in i + 1..<points.count {
            let a = points[i], b = points[j]
            let k = Key(sx: a[0] + b[0], sy: a[1] + b[1], len: d2(a, b))
            groups[k, default: []].append((a, b))
        }
    }
    var best = Double.infinity
    for pairs in groups.values where pairs.count > 1 {
        for i in pairs.indices {
            for j in i + 1..<pairs.count {
                let (a, b) = pairs[i], c = pairs[j].0
                let area = (Double(d2(a, c)) * Double(d2(b, c))).squareRoot()
                best = min(best, area)
            }
        }
    }
    return best == .infinity ? 0 : best
}"""},
 ],
 "dry": {"intro": "[[1,2],[2,1],[1,0],[0,1]] · approach 2",
  "headers": ["Pair", "Key (sx, sy, len²)"],
  "rows": [["(1,2)–(1,0)","(2, 2, 4)"],["(2,1)–(0,1)","(2, 2, 4) · same group"],["other pairs","unique keys"],["area","√(2 · 2) = 2.0 ✓"]],
  "hit": 3},
 "side": [["Right-angle triples", "O(n³)", "O(n)", "Small n"],
          ["Diagonal groups", "O(n² + …)", "O(n²)", "Default answer"]],
 "trigger": "Rectangles in <b>any orientation</b> → diagonals with equal midpoint and equal length.",
 "edges": "No rectangle → 0 · squares count · floating-point output.",
 "related": "#939 Minimum Area Rectangle · #593 Valid Square · #149 Max Points on a Line",
 "recall": "group pairs by (x1+x2, y1+y2, len²); area = |ac| · |bc|.",
}

MAX_POINTS = {
 "id": "max-points-on-a-line", "lc": 149, "title": "Max Points on a Line", "diff": "Hard",
 "tags": ["Geometry", "Hash map", "GCD"], "tech": "Fix an anchor; count reduced slopes (dx, dy) / gcd",
 "problem": ["Given distinct points, return the maximum number of them that lie on one straight line.",
             "Fix one point as an anchor. Every other point lies on a line through it described by its direction (dx, dy). Reduce the direction by the gcd and fix its sign so equal lines get equal keys; the most common key, plus the anchor, is the best line through that anchor. Integers avoid floating-point slope errors."],
 "bullets": ["1 ≤ n ≤ 300; −10⁴ ≤ coordinates ≤ 10⁴; points are distinct."],
 "example": "[[1,1],[2,2],[3,3]] → 3\n[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] → 4",
 "example_note": "Second: (3,2), (4,1), (2,3), (1,4) on x + y = 5.",
 "approaches": [
  {"title": "Each pair defines a line; count with cross products", "time": "O(n³)", "space": "O(1)",
   "intuition": "for points a, b, a third point p is on line ab when the cross product (b − a) × (p − a) is 0.",
   "steps": ["n ≤ 2 → n.", "For each pair, count points with zero cross product.", "Keep the maximum."],
   "note": "Exact integer test; 27 million checks at n = 300.",
   "code": """func maxPoints(_ points: [[Int]]) -> Int {
    let n = points.count
    if n <= 2 { return n }
    var best = 2
    for i in 0..<n {
        for j in i + 1..<n {
            let (a, b) = (points[i], points[j])
            let count = points.filter { p in  // collinear with a, b
                (b[0] - a[0]) * (p[1] - a[1])
                    == (b[1] - a[1]) * (p[0] - a[0])
            }.count
            best = max(best, count)
        }
    }
    return best
}"""},
  {"title": "Anchor + slope map", "time": "O(n² log C)", "space": "O(n)",
   "intuition": "for anchor i, map each later point to its reduced direction. Normalise the sign (dx &gt; 0, or dx = 0 and dy &gt; 0) so opposite directions match.",
   "steps": ["For each anchor, fresh map.", "g = gcd(|dx|, |dy|); reduce; fix sign; count.", "best = max(best, count + 1)."],
   "note": "Only later points are needed: earlier ones were anchors already.",
   "code": """func maxPoints(_ points: [[Int]]) -> Int {
    func gcd(_ a: Int, _ b: Int) -> Int { b == 0 ? a : gcd(b, a % b) }
    var best = 1
    for i in points.indices {
        var count: [Int: Int] = [:]
        for j in i + 1..<points.count {
            var dx = points[j][0] - points[i][0]
            var dy = points[j][1] - points[i][1]
            let g = gcd(abs(dx), abs(dy))
            dx /= g; dy /= g
            if dx < 0 || (dx == 0 && dy < 0) { dx = -dx; dy = -dy }
            let key = dx * 100_000 + dy  // |dy| < 50 000
            count[key, default: 0] += 1
            best = max(best, count[key]! + 1)  // + the anchor
        }
    }
    return best
}"""},
 ],
 "dry": {"intro": "[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] · approach 2",
  "headers": ["Anchor", "Slope counts (dx, dy)", "Best + 1"],
  "rows": [["(1,1)","(2,1): 2 · others 1","3"],["(3,2)","(1,−1): 3 · (2,1): 1","4 ✓"],["(5,3), (4,1), …","at most 2","≤ 3"]],
  "hit": 1},
 "side": [["Pairs + cross product", "O(n³)", "O(1)", "Simple, exact"],
          ["Anchor + slopes", "O(n² log C)", "O(n)", "Default answer"]],
 "trigger": "Collinearity among many points → <b>anchor + reduced (dx, dy)</b> keys; no floating slopes.",
 "edges": "n ≤ 2 → n · vertical lines (dx = 0) · negative directions.",
 "related": "#1232 Check If It Is a Straight Line · #939 Minimum Area Rectangle · #2280 Minimum Lines to Represent a Line Chart",
 "recall": "per anchor: (dx, dy) / gcd, sign-fixed, count; best = max + 1.",
}

BASICS = [PAL_NUM, PLUS_ONE, ROMAN, EXCEL, GCD_STRINGS, REVERSE_INT, MULTIPLY, TRAILING_ZEROS]
PROPS = [UGLY, UGLY2, COUNT_PRIMES, GOOD_NUMBERS]
GEO = [VALID_SQUARE, MIN_RECT, MIN_RECT2, MAX_POINTS]

TOPIC = {
    "num": "34",
    "name": "Math and Geometry",
    "slug": "mathgeo",
    "lead": "Math problems reward knowing a few tools well: <b>digit peeling</b> with % 10 and / 10, <b>carries</b> on digit arrays, <b>gcd</b> (Euclid), <b>prime factors</b> and the sieve, and <b>fast power</b> under a modulus. Geometry problems on integer points stay exact by using <b>squared distances</b>, cross products and gcd-reduced directions instead of square roots and floating slopes. <code>Heap&lt;T&gt;</code> is the struct from topic 19.",
    "subtopics": [
        {"name": "Number Basics",
         "spot": "digits of a number or a numeral system: reverse, add one, convert bases, multiply big numbers, count factors.",
         "move": "peel digits from the right (% 10, / 10), carry leftwards, and check overflow before multiplying.",
         "template": """var x = x, r = 0
while x != 0 {
    let d = x % 10  // last digit
    x /= 10
    if r > limit / 10 { return 0 }
    r = r * 10 + d
}
return r""",
         "ids": [p["id"] for p in BASICS]},
        {"name": "Number Properties",
         "spot": "primes, allowed prime factors, ordered numbers built from factors, huge counts modulo 10⁹ + 7.",
         "move": "divide factors out, sieve multiples from p², merge with one pointer per factor, square-and-multiply for powers.",
         "template": """func power(_ b: Int, _ e: Int) -> Int {
    var b = b % mod, e = e, r = 1
    while e > 0 {
        if e & 1 == 1 { r = r * b % mod }
        b = b * b % mod
        e >>= 1
    }
    return r
}""",
         "ids": [p["id"] for p in PROPS]},
        {"name": "Geometry",
         "spot": "integer points: squares, rectangles (axis-aligned or rotated), collinear points.",
         "move": "compare squared distances, hash points for corner lookups, group pairs by shared properties, reduce directions by gcd.",
         "template": """func d2(_ a: [Int], _ b: [Int]) -> Int {
    let dx = a[0] - b[0]
    let dy = a[1] - b[1]
    return dx * dx + dy * dy  // no sqrt
}
// collinear: (b - a) × (p - a) == 0""",
         "ids": [p["id"] for p in GEO]},
    ],
}

PROBLEMS = BASICS + PROPS + GEO
