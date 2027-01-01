"""OPERATION FORWARD DEPLOYED, Week 3 problem bank, DRAFT (Vision, problem foundry).
Calendar week Nov 30 to Dec 6: strings mastery, lists mastery, loops in depth, a first look
at two pointers, and API-consume tasks (given JSON, extract and transform). Python only.
Each entry: session, tags (primary first), statement, time bar, reference solution,
hand-written examples and hidden test inputs. tools/build.py turns this into the posted
queue and the box-only hidden test files. BOX ONLY: this file holds the reference solutions."""
import json

RAISES = "__raises__ValueError"
P = []


def add(day, tags, title, bar, text, ref, examples, hidden):
    P.append(dict(id="W3-%02d" % (len(P) + 1), day=day, tags=tags, title=title, bar=bar,
                  text=text.strip(), fn=ref.__name__, ref=ref,
                  examples=examples, hidden=hidden))


# ---------------------------------------------------------------- session 1: strings
def caesar(text, k):
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - 97 + k) % 26 + 97))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + k) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


add(1, ["strings", "loops"], "Shift cipher", 10, """
Write `caesar(text, k)`. Return `text` with every letter a to z and A to Z moved `k` places along the alphabet, wrapping round from z back to a. Lowercase stays lowercase and uppercase stays uppercase. Every other character is left as it is. `k` is any whole number and can be negative or larger than 26.
""", caesar,
    [(("abc xyz", 3), "def abc"), (("Hello, World!", -1), "Gdkkn, Vnqkc!")],
    [("", 5), ("z", 1), ("Z", 27), ("a", -27), ("abc", 0), ("abc", 26), ("Mixed Case 123!", 13),
     ("xyz", -52), ("The quick brown fox", 7), ("A-z", 25)])


def headline(text):
    small = ("a", "an", "the", "of", "and", "in", "on")
    out = []
    for i, w in enumerate(text.split()):
        w = w.lower()
        if i > 0 and w in small:
            out.append(w)
        else:
            out.append(w[0].upper() + w[1:])
    return " ".join(out)


add(1, ["strings", "lists"], "Headline case", 10, """
Write `headline(text)`. Split the text on whitespace and join the words back with one space. Each word is lowercased and then its first character is uppercased, except these small words, which stay fully lowercase: a, an, the, of, and, in, on. The first word of the result always gets its first character uppercased, small word or not.
""", headline,
    [(("the lord OF the rings",), "The Lord of the Rings"), (("  a tale  of two cities ",), "A Tale of Two Cities"), (("",), "")],
    [("AND",), ("war and peace",), ("ON the road",), ("in",), ("man in the high castle",),
     ("the the THE",), ("o'neil and sons",), ("x\ty\nan z",), ("of mice and men",),
     ("anna and the king",), ("   ",)])


def common_prefix(words):
    if not words:
        return ""
    p = words[0]
    for w in words[1:]:
        i = 0
        while i < len(p) and i < len(w) and p[i] == w[i]:
            i += 1
        p = p[:i]
    return p


add(1, ["strings", "loops"], "Longest common prefix", 8, """
Write `common_prefix(words)`. `words` is a list of strings. Return the longest string that every word starts with. Case matters. Return an empty string when the words share no start, and for an empty list.
""", common_prefix,
    [((["flower", "flow", "flight"],), "fl"), ((["dog", "car"],), ""), ((["solo"],), "solo"), (([],), "")],
    [(["", ""],), (["a", ""],), (["abc", "abc", "abc"],), (["abc", "ab", "a"],), (["Abc", "abc"],),
     (["prefix", "pre", "prefab", "prelude"],), (["x", "xy", "xyz"],),
     (["inter view", "inter net", "inter"],), (["ab", "ba"],),
     (["abc", "xbc"],), (["cat", "cot", "cut"],), (["a1b", "a2b"],)])


# ---------------------------------------------------------------- session 2: strings
def expand(code):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    out = []
    i, n = 0, len(code)
    while i < n:
        ch = code[i]
        if ch not in letters:
            raise ValueError("expected a letter at %d" % i)
        j = i + 1
        while j < n and code[j] in digits:
            j += 1
        if j == i + 1:
            raise ValueError("letter with no count at %d" % i)
        out.append(ch * int(code[i + 1:j]))
        i = j
    return "".join(out)


add(2, ["strings", "loops", "errors"], "Expand counted letters", 12, """
Write `expand(code)`. `code` is a run of pairs, each pair being one letter (a to z or A to Z) followed by a count written as one or more digits. Return the string with each letter repeated count times, in order. A count can have several digits and can be 0, which adds nothing. An empty `code` returns an empty string. Raise ValueError when `code` does not fit that shape: a letter with no count after it, a count with no letter before it, or any other character.
""", expand,
    [(("a3b1c2",), "aaabcc"), (("x10",), "xxxxxxxxxx"), (("a0b2",), "bb"), (("ab2",), RAISES), (("",), "")],
    [("3a",), ("a",), ("a1",), ("Z2z2",), ("a1 b1",), ("a01",), ("q12r0s1",), ("a2-",), ("a2b",),
     ("m1n1o1",), ("a-1",)])


def wrap(text, width):
    lines = []
    cur = ""
    for w in text.split():
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


add(2, ["strings", "lists", "loops"], "Wrap words into lines", 12, """
Write `wrap(text, width)`. Split the text on whitespace into words and pack them into lines, in order. Words on one line are joined by one space. Put each word on the current line if the line would still be at most `width` characters long; otherwise start a new line with it. A word longer than `width` sits on a line of its own, uncut. Return the list of lines; no line is empty. `width` is a whole number, 1 or more.
""", wrap,
    [(("the quick brown fox", 10), ["the quick", "brown fox"]), (("a bb ccc", 1), ["a", "bb", "ccc"]), (("", 5), [])],
    [("one", 3), ("one two", 7), ("one two", 6), ("aa bb cc dd", 5), ("  spaced   out  words ", 12),
     ("supercalifragilistic is long", 6), ("a b c d e f", 3), ("x", 100), ("to be or not to be", 5),
     ("   ", 4)])


def snake_to_camel(name):
    parts = [p for p in name.split("_") if p]
    if not parts:
        return ""
    return parts[0].lower() + "".join(p[0].upper() + p[1:].lower() for p in parts[1:])


add(2, ["strings", "lists"], "Snake case to camel case", 8, """
Write `snake_to_camel(name)`. Split `name` at underscores and drop the empty pieces (from leading, trailing or doubled underscores). The first piece is lowercased. Every later piece is lowercased and then has its first character uppercased. Return the pieces joined with nothing between them. Return an empty string when no piece is left.
""", snake_to_camel,
    [(("user_first_name",), "userFirstName"), (("__init__",), "init"), (("HTTP_status_CODE",), "httpStatusCode"), (("",), "")],
    [("_",), ("a",), ("A",), ("a_b_c",), ("already",), ("two__under",), ("trailing_",), ("x_1_y2",),
     ("MiXeD_cAsE",), ("_lead_and_trail_",), ("_x",), ("__a_b",), ("_ID",)])


# ---------------------------------------------------------------- session 3: lists
def running_max(nums):
    out = []
    for x in nums:
        if not out or x > out[-1]:
            out.append(x)
        else:
            out.append(out[-1])
    return out


add(3, ["lists", "loops"], "Running maximum", 6, """
Write `running_max(nums)`. `nums` is a list of whole numbers. Return a new list of the same length where the item at each position is the largest number seen from the start of `nums` up to and including that position.
""", running_max,
    [(([3, 1, 4, 1, 5],), [3, 3, 4, 4, 5]), (([],), [])],
    [([7],), ([-3, -5, -1],), ([1, 2, 3],), ([3, 2, 1],), ([0, 0, 0],), ([2, 9, 9, 1, 10],),
     ([-1],), ([5, -5, 5, 6, -6],), ([-2, -2],), ([-5, 3],), ([-10, -20, -5, -30],)])


def interleave(a, b):
    out = []
    for i in range(max(len(a), len(b))):
        if i < len(a):
            out.append(a[i])
        if i < len(b):
            out.append(b[i])
    return out


add(3, ["lists", "loops"], "Interleave two lists", 8, """
Write `interleave(a, b)`. Return a new list that takes items in turn: the first of `a`, the first of `b`, the second of `a`, the second of `b`, and so on. When one list runs out, the rest of the other follows in order. Neither argument is changed.
""", interleave,
    [(([1, 2, 3], ["a", "b"]), [1, "a", 2, "b", 3]), (([], [9]), [9])],
    [([], []), ([1], []), ([1, 2], [3, 4]), ([1], [2, 3, 4, 5]), ([1, 2, 3, 4], [5]), (["x"], ["x"]),
     ([[1], [2]], [[3]]), ([0, 0], [0, 0, 0])])


def split_on(items, sep):
    out = [[]]
    for x in items:
        if x == sep:
            out.append([])
        else:
            out[-1].append(x)
    return out


add(3, ["lists", "loops"], "Split a list at a marker", 10, """
Write `split_on(items, sep)`. Cut the list into pieces at every item equal to `sep`, the way a string is cut at a separator: the marker items are dropped, and the pieces are returned as a list of lists in order. Two markers side by side, or a marker at either end, give an empty piece there. A list with no marker comes back as one piece, so an empty list returns a list holding one empty list.
""", split_on,
    [(([1, 0, 2, 3, 0, 4], 0), [[1], [2, 3], [4]]), (([0, 5, 0], 0), [[], [5], []]), (([], 0), [[]])],
    [([1, 2, 3], 0), ([0], 0), ([0, 0], 0), (["a", "-", "b", "-", "-", "c"], "-"), ([1, 2], 2),
     ([2, 1], 2), (["x"], "x"), ([3, 3, 3], 3), (["a", "b"], "")])


# ---------------------------------------------------------------- session 4: loops
def steps_to_one(n):
    if n < 1:
        raise ValueError("n must be 1 or more")
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


add(4, ["loops", "errors"], "Steps to one", 6, """
Write `steps_to_one(n)`. `n` is a whole number. Repeat this step until the number is 1: if it is even, halve it; if it is odd, multiply it by 3 and add 1. Return how many steps were taken (0 when `n` is already 1). Raise ValueError when `n` is less than 1.
""", steps_to_one,
    [((6,), 8), ((1,), 0), ((0,), RAISES)],
    [(2,), (3,), (7,), (27,), (16,), (-4,), (97,), (1000,), (9,), (-1,), (-100,)])


def pascal_rows(n):
    rows = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows


add(4, ["loops", "lists"], "Triangle rows", 10, """
Write `pascal_rows(n)`. Return the first `n` rows of this triangle as a list of lists. Row 1 is [1]. Each later row is one item longer than the row above it, starts and ends with 1, and every item in between is the sum of the two items above it (the one at the same position in the row above and the one just before that). `n` is a whole number, 0 or more.
""", pascal_rows,
    [((4,), [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]), ((0,), [])],
    [(1,), (2,), (3,), (5,), (6,), (10,), (15,), (8,)])


def primes_up_to(n):
    out = []
    for c in range(2, n + 1):
        is_prime = True
        for p in out:
            if p * p > c:
                break
            if c % p == 0:
                is_prime = False
                break
        if is_prime:
            out.append(c)
    return out


add(4, ["loops", "lists"], "Primes up to n", 10, """
Write `primes_up_to(n)`. Return the list, in rising order, of every prime number from 2 up to and including `n`. A prime is a whole number above 1 that only 1 and itself divide evenly. Return an empty list when `n` is below 2. The grader caps each case at 5 seconds and `n` goes up to 20000.
""", primes_up_to,
    [((10,), [2, 3, 5, 7]), ((2,), [2]), ((1,), [])],
    [(0,), (-5,), (3,), (4,), (30,), (97,), (100,), (49,), (121,), (1000,), (20000,)])


# ---------------------------------------------------------------- session 5: two pointers
def is_palindrome(text):
    keep = "abcdefghijklmnopqrstuvwxyz0123456789"
    i, j = 0, len(text) - 1
    while i < j:
        if text[i].lower() not in keep:
            i += 1
        elif text[j].lower() not in keep:
            j -= 1
        elif text[i].lower() != text[j].lower():
            return False
        else:
            i += 1
            j -= 1
    return True


add(5, ["strings", "loops"], "Palindrome, letters and digits only", 8, """
Write `is_palindrome(text)`. Return True when the text reads the same forwards and backwards, counting only the letters a to z (in either case, and case does not matter) and the digits 0 to 9. Every other character is skipped. A text with nothing left to compare is a palindrome.
""", is_palindrome,
    [(("A man, a plan, a canal: Panama",), True), (("race a car",), False), (("",), True), (("?!",), True)],
    [("a",), ("ab",), ("Aa",), ("0P",), ("1b1",), ("No 'x' in Nixon",), ("ab_a",), ("abca",),
     ("12 21",), ("12 31",), ("Was it a car or a cat I saw?",), (".,a",), ("ab, c",)])


def longest_within(nums, limit):
    best = lo = total = 0
    for hi, x in enumerate(nums):
        total += x
        while total > limit:
            total -= nums[lo]
            lo += 1
        if hi - lo + 1 > best:
            best = hi - lo + 1
    return best


add(5, ["lists", "loops"], "Longest stretch within a limit", 10, """
Write `longest_within(nums, limit)`. `nums` is a list of whole numbers, none below 0, and `limit` is a whole number, 0 or more. Return the length of the longest stretch of neighbouring items whose sum is at most `limit`. Return 0 when no single item fits, and for an empty list. The list can hold 200000 numbers and the grader caps each case at 5 seconds, so trying every start and every end is too slow.
""", longest_within,
    [(([1, 2, 3, 4], 5), 2), (([5, 1, 1, 1, 9, 1], 3), 3), (([7], 3), 0), (([], 4), 0)],
    [([0, 0, 0], 0), ([3], 3), ([4, 4, 4], 3), ([1, 1, 1, 1], 10), ([2, 0, 0, 2, 0, 0, 0, 2], 2),
     ([9, 1, 1, 9], 2), ([1, 2, 3], 0), ([0, 5, 0, 0], 0), ([3, 1, 2, 1, 1, 4], 4),
     ([1] * 200000, 100000), ([2, 1] * 100000, 150001)])


def sorted_common(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return out


add(5, ["lists", "loops"], "Common items of two sorted lists", 10, """
Write `sorted_common(a, b)`. Both arguments are lists of whole numbers already in rising order, and each can hold repeats. Return a rising list of the numbers found in both. A number that appears more than once in both lists is returned as many times as the list with fewer copies of it has: 2 three times in one list and twice in the other gives two 2s.
""", sorted_common,
    [(([1, 2, 2, 3], [2, 2, 2, 4]), [2, 2]), (([1, 3], [2, 4]), []), (([], [1]), [])],
    [([], []), ([1], [1]), ([1, 1, 1], [1]), ([1, 2, 3], [1, 2, 3]), ([-3, -1, 0], [-1, 0, 5]),
     ([1, 5, 9], [2, 5, 5, 9, 9]), ([4, 4, 4, 4], [4, 4]), ([1, 2], [3, 4]), ([0, 7, 7, 8], [7, 8, 8]),
     ([3, 3], [3, 3]), ([1, 1, 2, 2], [1, 1, 2, 2, 2]), ([5, 5, 5], [5, 5, 5])])


# ---------------------------------------------------------------- session 6: API responses, extract
def active_handles(payload):
    out = set()
    for u in payload.get("users", []):
        if u.get("active") is True and u.get("handle"):
            out.add(u["handle"].lower())
    return sorted(out)


add(6, ["json", "dicts", "sets", "sorting"], "Active handles from a user list", 8, """
Write `active_handles(payload)`. `payload` is a dict already parsed from an API response. It may hold a "users" key with a list of user dicts. A user may have a "handle" (a string) and an "active" flag (True or False), plus other keys you can ignore. Return a sorted list, with no repeats, of the lowercased handles of the users whose "active" is True. Skip a user with no "active" key, no "handle" key or an empty handle. Return an empty list when there is no "users" key.
""", active_handles,
    [(({"users": [{"handle": "Bo", "active": True}, {"handle": "ann", "active": False}, {"handle": "Cy"}]},), ["bo"]), (({},), [])],
    [({"users": []},),
     ({"users": [{"handle": "B", "active": True}, {"handle": "b", "active": True}, {"handle": "a", "active": True}]},),
     ({"users": [{"active": True}]},),
     ({"users": [{"handle": "", "active": True}, {"handle": "z", "active": True}]},),
     ({"total": 3},),
     ({"users": [{"handle": "Zed", "active": True, "id": 9}, {"handle": "amy", "active": True}, {"handle": "Mo", "active": False}], "next": None},),
     ({"users": [{"handle": "x", "active": False}]},),
     ({"users": [{"id": 1}, {"handle": "Q", "active": True}]},),
     ({"users": [{"handle": "Al", "active": True}, {"handle": "AL", "active": True}, {"handle": "al", "active": True}]},),
     ({"users": [{"handle": "Bo", "active": True}, {"handle": "bo", "active": True}, {"handle": "cy", "active": True}]},),
     ({"users": [{"handle": "DEE", "active": True}, {"handle": "Dee", "active": False}, {"handle": "dee", "active": True}, {"handle": "eve", "active": True}]},)])


def collect_items(pages, start):
    out = []
    seen = set()
    tok = start
    while tok is not None:
        if tok in seen or tok not in pages:
            raise ValueError("bad page token %r" % (tok,))
        seen.add(tok)
        page = pages[tok]
        out.extend(page.get("items", []))
        tok = page.get("next")
    return out


add(6, ["json", "loops", "dicts", "errors"], "Follow the pages", 12, """
Write `collect_items(pages, start)`. An API hands out its results a page at a time. `pages` is a dict of page token (a string) to page, and each page is a dict that may hold "items" (a list) and "next" (the token of the page after it, or None). Begin at the page whose token is `start` and keep following "next", collecting every item in order into one list, until a page has "next" of None or no "next" key. A page with no "items" key adds nothing. Raise ValueError when a token (including `start`) is not in `pages`, or when the walk comes back to a page it has already read.
""", collect_items,
    [(({"p1": {"items": [1, 2], "next": "p2"}, "p2": {"items": [3], "next": None}}, "p1"), [1, 2, 3]),
     (({"p1": {"items": [1], "next": "p9"}}, "p1"), RAISES),
     (({"a": {"items": [], "next": "a"}}, "a"), RAISES)],
    [({"a": {"items": [5]}}, "a"), ({"a": {"next": None}}, "a"), ({}, "a"),
     ({"a": {"items": [1], "next": "b"}, "b": {"items": [2], "next": "c"}, "c": {"items": [3], "next": "a"}}, "a"),
     ({"a": {"items": [1], "next": "b"}, "b": {"items": [2]}, "z": {"items": [9], "next": "a"}}, "z"),
     ({"x": {"items": ["u", "v"], "next": "y"}, "y": {"items": [], "next": "w"}, "w": {"items": ["t"], "next": None}}, "x"),
     ({"one": {"items": [[1, 2]], "next": "two"}, "two": {"items": [[3]]}}, "two"),
     ({"a": {"items": [1], "next": "b"}, "b": {"items": [2], "next": "b"}}, "a"),
     ({"a": {"items": [1], "next": "b"}, "b": {"items": [2]}}, "b"),
     ({"p": {"items": [1], "next": "q"}}, "p"),
     ({"a": {"items": ["x"], "next": "b"}, "b": {"items": ["y"], "next": "gone"}}, "a"),
     ({"m": {"items": [], "next": "n"}, "n": {"items": [0], "next": "o"}}, "m")])


def order_totals(body):
    data = json.loads(body)
    if not isinstance(data, dict) or not isinstance(data.get("orders"), list):
        raise ValueError("no orders list")
    out = {}
    for o in data["orders"]:
        out[o["id"]] = sum(ln["qty"] * ln["unit_cents"] for ln in o.get("lines", []))
    return out


add(6, ["json", "dicts", "errors"], "Order totals from a response body", 12, """
Write `order_totals(body)`. `body` is the text of an API response. Parsed as JSON it should be an object with an "orders" key holding a list. Each order has an "id" (a string, unique) and may have "lines", a list of objects each with "qty" and "unit_cents" (whole numbers). Return a dict of order id to that order's total in cents (qty times unit_cents, summed over its lines). An order with no "lines" key or an empty list totals 0. Raise ValueError when the text is not valid JSON, when the top level is not an object, or when "orders" is missing or is not a list.
""", order_totals,
    [(('{"orders": [{"id": "A1", "lines": [{"sku": "pen", "qty": 2, "unit_cents": 350}, {"sku": "ink", "qty": 1, "unit_cents": 99}]}, {"id": "B2", "lines": []}]}',), {"A1": 799, "B2": 0}),
     (('{"orders": 5}',), RAISES), (("not json",), RAISES)],
    [('{"orders": []}',), ("[]",), ("{}",), ('{"orders": [{"id": "x"}]}',),
     ('{"orders": [{"id": "x", "lines": [{"sku": "a", "qty": 0, "unit_cents": 500}]}]}',),
     ('{"orders": null}',), ("",),
     ('{"orders": [{"id": "k", "lines": [{"sku": "a", "qty": 3, "unit_cents": 100}, {"sku": "a", "qty": 2, "unit_cents": 100}]}], "page": 1}',),
     ('{"orders": [',),
     ('{"orders": [{"id": "m", "lines": [{"qty": 1, "unit_cents": 1}]}, {"id": "n", "lines": [{"qty": 12, "unit_cents": 2599}, {"qty": 1, "unit_cents": 5}]}, {"id": "o"}]}',),
     ('{"orders": {"id": "x"}}',)])


# ---------------------------------------------------------------- session 7: API responses, transform
def daily_highs(body):
    out = {}
    for r in json.loads(body):
        day = r["ts"][:10]
        d = out.setdefault(r["city"], {})
        if day not in d or r["temp_c"] > d[day]:
            d[day] = r["temp_c"]
    return out


add(7, ["json", "dicts", "strings"], "Daily highs per city", 12, """
Write `daily_highs(body)`. `body` is the text of an API response: a JSON list of readings. Each reading is an object with "city" (a string), "ts" (a time stamp shaped like "2026-11-30T14:00") and "temp_c" (a whole number, which can be negative). Return a dict of city to a dict of day to the highest "temp_c" read in that city on that day, where the day is the date part of "ts" (the 10 characters before the T). An empty list returns an empty dict.
""", daily_highs,
    [(('[{"city": "Oslo", "ts": "2026-11-30T09:00", "temp_c": -2}, {"city": "Oslo", "ts": "2026-11-30T14:00", "temp_c": 1}, {"city": "Lima", "ts": "2026-12-01T12:00", "temp_c": 22}]',), {"Oslo": {"2026-11-30": 1}, "Lima": {"2026-12-01": 22}}),
     (("[]",), {})],
    [('[{"city": "Nuuk", "ts": "2026-12-01T03:00", "temp_c": -9}]',),
     ('[{"city": "Nuuk", "ts": "2026-12-01T03:00", "temp_c": -9}, {"city": "Nuuk", "ts": "2026-12-01T15:00", "temp_c": -12}]',),
     ('[{"city": "Rome", "ts": "2026-12-01T23:59", "temp_c": 8}, {"city": "Rome", "ts": "2026-12-02T00:00", "temp_c": 6}]',),
     ('[{"city": "A", "ts": "2026-12-03T10:00", "temp_c": 5}, {"city": "B", "ts": "2026-12-03T10:00", "temp_c": 7}, {"city": "A", "ts": "2026-12-03T11:00", "temp_c": 5}]',),
     ('[{"city": "Oslo", "ts": "2026-12-04T01:00", "temp_c": 0}, {"city": "oslo", "ts": "2026-12-04T02:00", "temp_c": 3}]',),
     ('[{"city": "K", "ts": "2026-12-05T08:00", "temp_c": 3, "wind": 4}, {"city": "K", "ts": "2026-12-05T09:00", "temp_c": 9}, {"city": "K", "ts": "2026-12-05T10:00", "temp_c": 4}, {"city": "K", "ts": "2026-12-06T10:00", "temp_c": -1}]',),
     ('[{"city": "Z", "ts": "2026-12-06T12:00", "temp_c": -30}, {"city": "Z", "ts": "2026-12-06T13:00", "temp_c": -30}]',),
     ('[{"city": "Q", "ts": "2026-11-30T00:00", "temp_c": 14}, {"city": "Q", "ts": "2026-12-01T00:00", "temp_c": 2}, {"city": "Q", "ts": "2026-11-30T18:00", "temp_c": 11}]',)])


def tag_index(posts):
    idx = {}
    for p in posts:
        for t in p.get("tags") or []:
            idx.setdefault(t.lower(), set()).add(p["id"])
    return {t: sorted(ids) for t, ids in idx.items()}


add(7, ["json", "dicts", "sets", "sorting"], "Index posts by tag", 10, """
Write `tag_index(posts)`. `posts` is a list of dicts already parsed from an API response. Each post has an "id" (a whole number, unique) and may have "tags", which is a list of strings or None. Return a dict of lowercased tag to the sorted list of ids of the posts carrying that tag. A post that lists the same tag twice (in any mix of case) is counted once for it. Posts with no "tags" key, with None, or with an empty list add nothing.
""", tag_index,
    [(([{"id": 2, "tags": ["Py", "sql"]}, {"id": 1, "tags": ["py"]}, {"id": 3}],), {"py": [1, 2], "sql": [2]}), (([],), {})],
    [([{"id": 1, "tags": None}],), ([{"id": 1, "tags": []}],), ([{"id": 4, "tags": ["a", "A", "a"]}],),
     ([{"id": 9, "tags": ["x"]}, {"id": 3, "tags": ["X"]}, {"id": 5, "tags": ["x", "y"]}],),
     ([{"id": 1, "title": "t"}, {"id": 2, "tags": ["solo"], "title": "u"}],),
     ([{"id": 10, "tags": ["b"]}, {"id": 2, "tags": ["b"]}, {"id": 33, "tags": ["b"]}],),
     ([{"id": 1, "tags": ["a b", "A  B"]}],),
     ([{"id": 7, "tags": ["k"]}, {"id": 8, "tags": None}, {"id": 6, "tags": ["K", "j"]}, {"id": 5}],),
     ([{"id": 2, "tags": None}, {"id": 1, "tags": ["z"]}],), ([{"id": 3, "tags": ["q"]}, {"id": 4, "tags": None}],)])


def status_rollup(body):
    data = json.loads(body)
    ok = err = 0
    slow = None
    codes = set()
    for r in data["results"]:
        s = r.get("status")
        if s == "ok":
            ok += 1
            if slow is None or r["ms"] > slow:
                slow = r["ms"]
        elif s == "error":
            err += 1
            if "code" in r:
                codes.add(r["code"])
        else:
            raise ValueError("unknown status %r" % (s,))
    return {"ok": ok, "error": err, "slowest_ms": slow, "codes": sorted(codes)}


add(7, ["json", "dicts", "errors", "sorting"], "Roll up a batch response", 12, """
Write `status_rollup(body)`. `body` is the text of an API response: a JSON object with a "results" list. Each result has a "status". A result with status "ok" also has "ms" (a whole number). A result with status "error" may have a "code" (a string). Return a dict with exactly four keys: "ok" is the count of ok results; "error" is the count of error results; "slowest_ms" is the largest "ms" among the ok results, or None when there are none; "codes" is the sorted list, with no repeats, of the codes on the error results. Raise ValueError when a result has any other status or no "status" key.
""", status_rollup,
    [(('{"results": [{"status": "ok", "ms": 12}, {"status": "error", "code": "E42"}, {"status": "ok", "ms": 40}, {"status": "error", "code": "E42"}]}',), {"ok": 2, "error": 2, "slowest_ms": 40, "codes": ["E42"]}),
     (('{"results": []}',), {"ok": 0, "error": 0, "slowest_ms": None, "codes": []}),
     (('{"results": [{"status": "late"}]}',), RAISES)],
    [('{"results": [{"status": "error"}]}',), ('{"results": [{"status": "ok", "ms": 0}]}',),
     ('{"results": [{"ms": 5}]}',),
     ('{"results": [{"status": "error", "code": "E9"}, {"status": "error", "code": "E10"}, {"status": "error", "code": "E9"}, {"status": "error"}]}',),
     ('{"results": [{"status": "ok", "ms": 7}, {"status": "ok", "ms": 7}, {"status": "ok", "ms": 3}], "batch": 4}',),
     ('{"results": [{"status": "ok", "ms": 1}, {"status": "OK", "ms": 2}]}',),
     ('{"results": [{"status": "error", "code": "b"}, {"status": "ok", "ms": 90}, {"status": "error", "code": "a"}, {"status": "ok", "ms": 15}]}',),
     ('{"results": [{"status": "ok", "ms": 2}, {"status": null}]}',)])
