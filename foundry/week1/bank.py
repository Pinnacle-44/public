"""OPERATION FORWARD DEPLOYED, Week 1 problem bank (Vision, problem foundry).
Each entry: statement text, time bar, reference solution, hand-written examples,
and hidden test inputs. tools/build.py turns this into the posted queue and the
box-only hidden test files. BOX ONLY: this file holds the reference solutions."""
import csv, io, json
from collections import Counter

RAISES = "__raises__ValueError"
P = []


def add(day, title, bar, text, ref, examples, hidden):
    P.append(dict(id="W1-%02d" % (len(P) + 1), day=day, title=title, bar=bar,
                  text=text.strip(), fn=ref.__name__, ref=ref,
                  examples=examples, hidden=hidden))


# ---------------------------------------------------------------- day 1
def word_counts(text):
    out = {}
    for w in text.split():
        w = w.strip(".,!?;:").lower()
        if w:
            out[w] = out.get(w, 0) + 1
    return out


add(1, "Word counts", 10, """
Write `word_counts(text)`. Split the text on whitespace. From each piece, strip these characters from both ends only: period, comma, exclamation mark, question mark, semicolon, colon. Lowercase it. Skip pieces that end up empty. Return a dict of word to count.
""", word_counts,
    [(("The cat. The CAT!",), {"the": 2, "cat": 2}), (("",), {})],
    [("   ",), ("... !! ?",), ("a a a",), ("Don't stop, don't",), ("end. .start",),
     ("x,y x,y,",), ("Hello,  world\n\thello",), ("One:two one: Two;",), ("?!word!?",),
     ("UP up Up uP.",),
     ("wait ... what",), ("a , b",), ("ok !",)])


def first_unique(items):
    c = Counter(items)
    for x in items:
        if c[x] == 1:
            return x
    return None


add(1, "First unique", 8, """
Write `first_unique(items)`. Return the first item in the list that appears exactly once in the whole list. Return None when there is no such item. Items are strings or integers.
""", first_unique,
    [(([3, 5, 3, 7, 5],), 7), (([],), None)],
    [(["a", "b", "a"],), ([1, 1],), ([1],), ([2, 2, 3, 3, 4],), (["x", "X", "x"],),
     ([9, 8, 7, 8, 9],), (["a", "a", "b", "b"],), ([5, 6, 7],), (["", "", "z"],)])


def group_anagrams(words):
    g = {}
    for w in words:
        g.setdefault("".join(sorted(w)), []).append(w)
    return sorted(sorted(v) for v in g.values())


add(1, "Group anagrams", 12, """
Write `group_anagrams(words)`. Words are lowercase strings. Two words go in the same group when one is a rearrangement of the other's letters. Keep duplicates. Sort the words inside each group, then sort the groups by their first word. Return a list of lists.
""", group_anagrams,
    [((["tea", "eat", "tan", "ate", "nat", "bat"],), [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
     (([],), [])],
    [(["a"],), (["ab", "ba", "ab"],), (["abc", "bca", "cab", "xyz", "zyx", "q"],),
     (["aab", "aba", "abb"],), (["", ""],), (["listen", "silent", "enlist", "tinsel", "google"],),
     (["b", "a", "c"],), (["aa", "a", "aaa"],)])


# ---------------------------------------------------------------- day 2
def parse_kv(line):
    out = {}
    for seg in line.split(";"):
        if not seg.strip():
            continue
        if "=" not in seg:
            raise ValueError(seg)
        k, v = seg.split("=", 1)
        k = k.strip()
        if not k:
            raise ValueError(seg)
        out[k] = v.strip()
    return out


add(2, "Parse key=value line", 12, """
Write `parse_kv(line)`. The line holds segments separated by semicolons, each shaped key=value. Skip segments that are empty or only spaces. Split each segment at its FIRST equals sign; strip spaces around the key and around the value. A later duplicate key wins. Raise ValueError when a segment has no equals sign or its key is empty. Return a dict of strings.
""", parse_kv,
    [(("a=1; b = 2;;c=x=y",), {"a": "1", "b": "2", "c": "x=y"}), (("a=1;oops",), RAISES)],
    [("",), (";;;",), ("k=",), ("=v",), ("a=1;a=2",), (" a = b c ; d=e ",), ("x",),
     ("a==",), ("a=1; ;b=2",), ("a=1;  =2",), ("key one = v ;",), ("a=1;b",)])


def compress_runs(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(s[i] + (str(j - i) if j - i > 1 else ""))
        i = j
    return "".join(out)


add(2, "Compress runs", 10, """
Write `compress_runs(s)`. Replace each run of the same character with the character followed by the run length. A run of length 1 is just the character, with no number. The input holds no digits. Case matters.
""", compress_runs,
    [(("aaabcc",), "a3bc2"), (("",), "")],
    [("a",), ("aa",), ("abc",), ("aabbaa",), ("zzzzzzzzzzzz",), ("aAa",), ("  x",),
     ("abbbbbbbbbbc",), ("--==--",)])


def normalize_phone(raw):
    d = "".join(c for c in raw if c in "0123456789")
    if len(d) == 11 and d[0] == "1":
        d = d[1:]
    if len(d) != 10:
        return None
    return "(%s) %s-%s" % (d[:3], d[3:6], d[6:])


add(2, "Normalize phone", 10, """
Write `normalize_phone(raw)`. Keep only the digits 0-9 of the input. If there are 11 digits and the first is 1, drop that 1. If exactly 10 digits remain, return them as (XXX) XXX-XXXX. Otherwise return None.
""", normalize_phone,
    [(("415-555-0199",), "(415) 555-0199"), (("+1 (415) 555 0199",), "(415) 555-0199"),
     (("555-0199",), None)],
    [("",), ("4155550199",), ("14155550199",), ("24155550199",), ("1415555019",),
     ("415 555 0199 ext 7",), ("abc",), ("1-1-4155550199",), ("(415)5550199",),
     ("1 415 555 019",),
     ("102-030-4050",), ("(199) 888-7777",), ("1357924680",)])


# ---------------------------------------------------------------- day 3
def totals_by_customer(orders):
    t = {}
    for o in orders:
        t[o["customer"]] = t.get(o["customer"], 0) + o["cents"]
    return [[c, v] for c, v in sorted(t.items(), key=lambda kv: (-kv[1], kv[0]))]


def _o(*pairs):
    return [{"customer": c, "cents": v} for c, v in pairs]


add(3, "Totals by customer", 12, """
Write `totals_by_customer(orders)`. Each order is a dict with keys "customer" (string) and "cents" (integer, may be negative for a refund). Return a list of [customer, total] pairs, highest total first; on equal totals, customer name ascending.
""", totals_by_customer,
    [((_o(("ann", 500), ("bob", 700), ("ann", 200)),), [["ann", 700], ["bob", 700]]),
     (([],), [])],
    [(_o(("z", 1)),), (_o(("a", 5), ("a", -5)),), (_o(("c", 3), ("b", 3), ("a", 3)),),
     (_o(("x", 10), ("y", 20), ("x", 15), ("z", 20)),), (_o(("a", -1), ("b", -2)),),
     (_o(("B", 1), ("a", 1)),), (_o(("m", 0), ("n", 0), ("m", 1)),),
     (_o(("q", 100), ("q", 100), ("q", 100), ("r", 299)),)])


def top_k(items, k):
    if k <= 0:
        return []
    c, first = {}, {}
    for i, x in enumerate(items):
        c[x] = c.get(x, 0) + 1
        first.setdefault(x, i)
    return sorted(c, key=lambda x: (-c[x], first[x]))[:k]


add(3, "Top k", 12, """
Write `top_k(items, k)`. Return the k most frequent items, most frequent first. On equal counts, the item that appears first in the input comes first. If there are fewer than k distinct items, return them all. If k is zero or negative, return an empty list.
""", top_k,
    [((["b", "a", "b", "c", "a", "d"], 2), ["b", "a"]), (([], 3), [])],
    [(["a"], 1), (["a", "b", "c"], 2), (["a", "b", "c"], 5), (["c", "b", "a", "a", "b", "c"], 2),
     (["x", "y", "y", "x", "z", "z", "z"], 3), (["a", "b"], 0), (["a", "b"], -1),
     ([1, 2, 2, 3, 3, 3, 1, 1], 2), (["d", "c", "d", "c", "b"], 1)])


def dedupe_latest(records):
    best = {}
    for r in records:
        b = best.get(r["id"])
        if b is None or r["updated"] >= b["updated"]:
            best[r["id"]] = r
    return [best[k] for k in sorted(best)]


def _r(*rows):
    return [{"id": i, "updated": u, "v": v} for i, u, v in rows]


add(3, "Dedupe, keep latest", 15, """
Write `dedupe_latest(records)`. Each record is a dict with "id" (integer), "updated" (a date string YYYY-MM-DD) and other keys. Keep one record per id: the one with the latest "updated"; when dates are equal, the one that comes later in the input. Return the kept records, whole, sorted by id.
""", dedupe_latest,
    [((_r((2, "2026-01-05", "a"), (1, "2026-03-01", "b"), (2, "2026-02-01", "c"), (1, "2026-03-01", "d")),),
      _r((1, "2026-03-01", "d"), (2, "2026-02-01", "c"))), (([],), [])],
    [(_r((1, "2026-01-01", "x")),), (_r((1, "2026-02-01", "new"), (1, "2026-01-01", "old")),),
     (_r((3, "2025-12-31", "a"), (3, "2026-01-01", "b"), (3, "2025-06-01", "c")),),
     (_r((5, "2026-01-01", "a"), (4, "2026-01-01", "b"), (5, "2026-01-01", "c"), (4, "2026-01-01", "d")),),
     (_r((10, "2026-10-09", "a"), (10, "2026-09-10", "b"), (2, "2026-01-01", "c")),),
     (_r((1, "2026-01-01", "a"), (2, "2026-01-01", "a"), (3, "2026-01-01", "a")),),
     (_r((7, "2026-05-05", "a"), (7, "2026-05-06", "b"), (7, "2026-05-06", "c"), (7, "2026-05-04", "d")),)])


# ---------------------------------------------------------------- day 4
def flatten(obj):
    out = {}

    def walk(v, path):
        if isinstance(v, dict) and v:
            for k in v:
                walk(v[k], path + [k])
        elif isinstance(v, list) and v:
            for i, x in enumerate(v):
                walk(x, path + [str(i)])
        else:
            out["/".join(path)] = v

    if obj:
        walk(obj, [])
    return out


add(4, "Flatten nested JSON", 15, """
Write `flatten(obj)`. The input is a dict that may hold dicts, lists and plain values to any depth (keys are strings with no slash). Return one flat dict: each plain value keyed by its path, parts joined with a slash, list positions written as numbers. An empty dict or empty list found inside is kept as a value at its path. An empty top-level dict gives an empty dict.
""", flatten,
    [(({"a": {"b": 1, "c": [10, {"d": 2}]}, "e": None},), {"a/b": 1, "a/c/0": 10, "a/c/1/d": 2, "e": None}),
     (({},), {})],
    [({"a": 1},), ({"a": {}},), ({"a": []},), ({"a": [[1, 2], [3]]},),
     ({"x": {"y": {"z": {"w": "deep"}}}},), ({"a": [{}, [], {"b": []}]},),
     ({"a": "s", "b": True, "c": 1.5, "d": None},), ({"k": [{"id": 1, "tags": ["p", "q"]}, {"id": 2, "tags": []}]},),
     ({"0": {"1": [0]}},)])


def dict_diff(old, new):
    return {"added": sorted(k for k in new if k not in old),
            "removed": sorted(k for k in old if k not in new),
            "changed": sorted(k for k in old if k in new and old[k] != new[k])}


add(4, "Dict diff", 10, """
Write `dict_diff(old, new)`. Both are flat dicts with string keys. Return a dict with three keys: "added" (keys only in new), "removed" (keys only in old), "changed" (keys in both whose values differ). Each is a sorted list of keys. A key present with value None still counts as present.
""", dict_diff,
    [(({"a": 1, "b": 2, "c": 3}, {"b": 2, "c": 4, "d": 5}), {"added": ["d"], "removed": ["a"], "changed": ["c"]}),
     (({}, {}), {"added": [], "removed": [], "changed": []})],
    [({"a": 1}, {}), ({}, {"a": 1}), ({"a": None}, {"a": None}), ({"a": None}, {}),
     ({"a": 1}, {"a": None}), ({"z": 1, "y": 2, "x": 3}, {"x": 0, "y": 0, "z": 0}),
     ({"a": "1"}, {"a": 1}), ({"b": 1, "a": 1}, {"d": 1, "c": 1}), ({"k": [1, 2]}, {"k": [1, 2]}),
     ({"k": [1, 2]}, {"k": [2, 1]}),
     ({"p": None, "q": 1}, {"p": 5, "q": 1}), ({"p": 5, "q": 1}, {"p": None, "q": 1}),
     ({"m": None, "n": None}, {"m": None, "n": None})])


def pluck(text, path):
    cur = json.loads(text)
    for step in path:
        if isinstance(step, str) and isinstance(cur, dict) and step in cur:
            cur = cur[step]
        elif isinstance(step, int) and isinstance(cur, list) and 0 <= step < len(cur):
            cur = cur[step]
        else:
            return None
    return cur


add(4, "Pluck from JSON text", 12, """
Write `pluck(text, path)`. Parse the JSON text. The path is a list of steps: a string step looks up a key in a dict, an integer step takes a position in a list (0 or more; negative positions count as missing). Return the value at the end of the path. Return None as soon as a step cannot be taken (missing key, position out of range, or the wrong kind of container). An empty path returns the whole parsed value. Invalid JSON raises ValueError.
""", pluck,
    [(('{"a": [{"b": 5}]}', ["a", 0, "b"]), 5), (('{"a": 1}', ["a", "b"]), None),
     (("{oops", []), RAISES)],
    [('{"a": 1}', []), ("[1, 2, 3]", [2]), ("[1, 2, 3]", [3]), ("[1, 2, 3]", [-1]),
     ('{"a": {"b": null}}', ["a", "b"]), ('{"a": [10, 20]}', ["a", "0"]), ('{"0": "zero"}', [0]),
     ('{"a": {"b": {"c": [1, {"d": "x"}]}}}', ["a", "b", "c", 1, "d"]), ("", []),
     ('"just a string"', []), ('{"a": "text"}', ["a", 0]), ("[[1, 2], [3, 4]]", [1, 0]),
     ("{'a': 1}", ["a"]),
     ('{"r": [10, 20, 30]}', ["r", -1]), ('{"s": "hello"}', ["s", 1]),
     ('[["x", "y"], ["z"]]', [0, -2]), ('"word"', [0])])


# ---------------------------------------------------------------- day 5
def reconcile(a, b):
    da, db = dict(map(tuple, a)), dict(map(tuple, b))
    return {"only_a": sorted(k for k in da if k not in db),
            "only_b": sorted(k for k in db if k not in da),
            "mismatched": sorted(k for k in da if k in db and da[k] != db[k])}


add(5, "Reconcile two ledgers", 12, """
Write `reconcile(a, b)`. Each ledger is a list of [id, cents] pairs; ids are strings and are unique inside one ledger. Return a dict with "only_a" (ids only in a), "only_b" (ids only in b) and "mismatched" (ids in both with different cents). Each is a sorted list of ids.
""", reconcile,
    [(([["t1", 100], ["t2", 250], ["t3", 75]], [["t2", 250], ["t3", 80], ["t4", 10]]),
      {"only_a": ["t1"], "only_b": ["t4"], "mismatched": ["t3"]}),
     (([], []), {"only_a": [], "only_b": [], "mismatched": []})],
    [([["a", 1]], []), ([], [["a", 1]]), ([["a", 1]], [["a", 1]]), ([["a", 1]], [["a", -1]]),
     ([["c", 1], ["b", 2], ["a", 3]], [["d", 1], ["e", 2]]),
     ([["x", 0], ["y", 5], ["z", 9]], [["z", 8], ["y", 5], ["x", 1]]),
     ([["t10", 1], ["t2", 1]], []), ([["a", 100], ["b", 200]], [["b", 200], ["a", 100]]),
     ([["z", 1], ["a", 2]], []), ([], [["m", 1], ["c", 2], ["k", 3]]),
     ([["y", 1], ["b", 2]], [["y", 9], ["b", 8]]), ([["q", 5], ["d", 5], ["h", 5]], [["h", 6]])])


def merge_intervals(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


add(5, "Merge intervals", 15, """
Write `merge_intervals(intervals)`. Each interval is [start, end] with integers and start at most end. Merge intervals that overlap or touch ([1, 3] and [3, 5] become [1, 5]; [1, 2] and [3, 4] stay apart). Return the merged intervals sorted by start. Input order is arbitrary.
""", merge_intervals,
    [(([[5, 8], [1, 3], [2, 4], [8, 9]],), [[1, 4], [5, 9]]), (([],), [])],
    [([[1, 1]],), ([[1, 2], [3, 4]],), ([[1, 10], [2, 3], [4, 5]],), ([[1, 2], [1, 2]],),
     ([[2, 2], [1, 3]],), ([[3, 4], [1, 2], [2, 3]],), ([[-5, -1], [-1, 0], [1, 2]],),
     ([[1, 5], [2, 9], [10, 11], [9, 9]],), ([[7, 8], [1, 2], [4, 5]],), ([[1, 4], [0, 0], [0, 1]],)])


def sessionize(times, gap):
    out = []
    for t in sorted(times):
        if out and t - out[-1][1] <= gap:
            out[-1][1] = t
            out[-1][2] += 1
        else:
            out.append([t, t, 1])
    return out


add(5, "Sessionize events", 15, """
Write `sessionize(times, gap)`. times is a list of event times in whole seconds, in any order, duplicates allowed. Sort them. A new session starts whenever an event comes MORE than gap seconds after the event before it. Return a list of [start, end, count], one per session, in time order.
""", sessionize,
    [(([100, 10, 20, 105, 300], 30), [[10, 20, 2], [100, 105, 2], [300, 300, 1]]), (([], 10), [])],
    [([5], 10), ([1, 1, 1], 0), ([1, 2, 3], 0), ([0, 30, 60, 91], 30), ([0, 31], 30),
     ([50, 40, 30, 20, 10], 10), ([10, 20, 40, 80, 160], 39), ([7, 7, 8, 100, 100], 1),
     ([1000, 1], 998), ([1000, 1], 999)])


# ---------------------------------------------------------------- day 6
def error_rates(lines):
    out = {}
    for line in lines:
        f = line.split()
        if len(f) < 4 or f[2] not in ("INFO", "WARN", "ERROR"):
            continue
        if not f[3].endswith(":") or len(f[3]) < 2:
            continue
        row = out.setdefault(f[3][:-1], [0, 0])
        row[1] += 1
        if f[2] == "ERROR":
            row[0] += 1
    return out


_L = ["2026-11-16 09:00:01 INFO auth: login ok", "2026-11-16 09:00:02 ERROR pay: card declined",
      "2026-11-16 09:00:03 ERROR pay: timeout", "garbage", "2026-11-16 09:00:04 WARN pay: slow"]

add(6, "Error rates from a log", 18, """
Write `error_rates(lines)`. Each good line reads: DATE TIME LEVEL SERVICE: message. Split a line on whitespace. It counts only when it has at least 4 fields, the third is exactly INFO, WARN or ERROR, and the fourth ends with a colon and has at least one character before it. Skip every other line. Return a dict of service name (without the colon) to [error count, total count].
""", error_rates,
    [((_L,), {"auth": [0, 1], "pay": [2, 3]}), (([],), {})],
    [(["garbage", "", "   "],), (["d t ERROR svc:"],), (["d t ERROR svc"],), (["d t error svc: lower"],),
     (["d t ERROR : empty name"],), (["d t INFO a: x", "d t INFO a: y", "d t ERROR b: z"],),
     (["d  t   WARN   db:   spaced   out"],), (["d t DEBUG a: x", "d t INFO a: y"],),
     (_L + _L,), (["d t ERROR a:b: two colons"],), (["ERROR pay: no date"],),
     (["d t ERROR x: 1", "d t ERROR x: 2", "d t ERROR y: 3", "d t INFO z: 4"],),
     (["d t INFO api up", "d t ERROR api: down"],), (["d t ERROR : x", "d t WARN db: y"],),
     (["d t WARN cache hit", "d t WARN cache: miss", "d t ERROR cache: gone"],), (["d t INFO web:8080 ok"],)])


def join_orders(users, orders):
    agg = {}
    for o in orders:
        a = agg.setdefault(o["user_id"], [0, 0])
        a[0] += 1
        a[1] += o["cents"]
    return [{"id": u["id"], "name": u["name"], "orders": agg.get(u["id"], [0, 0])[0],
             "cents": agg.get(u["id"], [0, 0])[1]} for u in sorted(users, key=lambda u: u["id"])]


def _u(*rows):
    return [{"id": i, "name": n} for i, n in rows]


def _od(*rows):
    return [{"user_id": i, "cents": c} for i, c in rows]


add(6, "Join users to orders", 15, """
Write `join_orders(users, orders)`. users is a list of dicts with "id" (integer, unique) and "name". orders is a list of dicts with "user_id" and "cents". Return one dict per user, sorted by id, with keys "id", "name", "orders" (how many orders) and "cents" (their sum). A user with no orders gets 0 and 0. Orders for an unknown user are ignored.
""", join_orders,
    [((_u((2, "bo"), (1, "ann")), _od((1, 500), (1, 250), (9, 99))),
      [{"id": 1, "name": "ann", "orders": 2, "cents": 750}, {"id": 2, "name": "bo", "orders": 0, "cents": 0}]),
     (([], _od((1, 5))), [])],
    [(_u((1, "a")), []), (_u((3, "c"), (2, "b"), (1, "a")), _od((2, 1), (2, 2), (3, 3))),
     (_u((1, "a")), _od((1, -5), (1, 5))), (_u((10, "x"), (9, "y")), _od((10, 1), (9, 2), (10, 3), (8, 4))),
     (_u((1, "same"), (2, "same")), _od((2, 7))), (_u((5, "e")), _od((4, 1), (6, 1))),
     (_u((1, "a"), (2, "b")), _od((1, 0)))])


def pivot(rows, row_key, col_key, val_key):
    out = {}
    for r in rows:
        if row_key in r and col_key in r and val_key in r:
            d = out.setdefault(r[row_key], {})
            d[r[col_key]] = d.get(r[col_key], 0) + r[val_key]
    return out


_S = [{"region": "east", "month": "jan", "units": 3}, {"region": "east", "month": "feb", "units": 4},
      {"region": "west", "month": "jan", "units": 5}, {"region": "east", "month": "jan", "units": 2},
      {"region": "west", "units": 9}]

add(6, "Pivot table", 12, """
Write `pivot(rows, row_key, col_key, val_key)`. rows is a list of dicts. Build a dict of dicts: outer key is the row's value under row_key, inner key its value under col_key, and the number stored is the sum of the values under val_key. Skip any row that lacks one of the three keys. Row and column values are strings; values are integers.
""", pivot,
    [((_S, "region", "month", "units"), {"east": {"jan": 5, "feb": 4}, "west": {"jan": 5}}),
     (([], "a", "b", "c"), {})],
    [(_S, "month", "region", "units"), (_S, "region", "region", "units"), (_S, "region", "month", "price"),
     ([{"a": "x", "b": "y", "c": 0}], "a", "b", "c"), ([{"a": "x", "b": "y", "c": 5}, {"a": "x", "b": "y", "c": -5}], "a", "b", "c"),
     ([{"a": "x", "b": "y"}, {"a": "x", "c": 1}, {"b": "y", "c": 1}], "a", "b", "c"),
     ([{"a": "p", "b": "q", "c": 1}, {"a": "q", "b": "p", "c": 2}, {"a": "p", "b": "p", "c": 3}], "a", "b", "c")])


# ---------------------------------------------------------------- day 7
def rolling_average(values, window):
    if window < 1:
        raise ValueError(window)
    return [round(sum(values[i:i + window]) / window, 2) for i in range(len(values) - window + 1)]


add(7, "Rolling average", 10, """
Write `rolling_average(values, window)`. values is a list of integers. Return the average of each full window of that many consecutive values, in order, each rounded to 2 decimal places with round(). A window longer than the list gives an empty list. A window below 1 raises ValueError.
""", rolling_average,
    [(([1, 2, 3, 4], 2), [1.5, 2.5, 3.5]), (([1, 2], 3), []), (([1, 2], 0), RAISES)],
    [([], 1), ([5], 1), ([5, 7], 2), ([1, 2, 3, 4, 5], 5), ([1, 1, 2], 3), ([10, 20, 30, 40], 3),
     ([-1, 1, -1, 1], 2), ([1, 2, 3], -1), ([], 0), ([0, 0, 1], 3), ([100, 200, 300], 1),
     ([2, 2, 3], 3)])


def apply_stock(events):
    stock, rejected = {}, []
    for i, (kind, sku, qty) in enumerate(events):
        if kind == "in":
            stock[sku] = stock.get(sku, 0) + qty
        elif stock.get(sku, 0) >= qty:
            stock[sku] -= qty
        else:
            rejected.append(i)
    return {"stock": {k: v for k, v in stock.items() if v}, "rejected": rejected}


add(7, "Stock ledger", 18, """
Write `apply_stock(events)`. Each event is [kind, sku, qty]: kind is "in" or "out", qty is a positive integer. Apply the events in order. An "in" adds to the sku's stock. An "out" removes from it, unless qty is more than the stock on hand at that moment: then the whole event is rejected, stock stays as it was, and the event's position (counting from 0) is recorded. Return a dict with "stock" (sku to quantity, leaving out any sku at zero) and "rejected" (the list of rejected positions, in order).
""", apply_stock,
    [(([["in", "a", 5], ["out", "a", 3], ["out", "a", 3], ["in", "b", 1], ["out", "b", 1]],),
      {"stock": {"a": 2}, "rejected": [2]}), (([],), {"stock": {}, "rejected": []})],
    [([["out", "a", 1]],), ([["in", "a", 1], ["out", "a", 1]],), ([["in", "a", 1], ["out", "a", 2], ["in", "a", 1], ["out", "a", 2]],),
     ([["in", "a", 3], ["in", "b", 4], ["out", "a", 3], ["out", "b", 5], ["out", "b", 4], ["out", "b", 1]],),
     ([["out", "x", 1], ["out", "y", 1], ["in", "x", 1]],), ([["in", "a", 10], ["out", "a", 4], ["out", "a", 4], ["out", "a", 4], ["out", "a", 2]],),
     ([["in", "k", 1], ["in", "k", 1], ["in", "k", 1]],), ([["in", "a", 2], ["out", "b", 1], ["out", "a", 2], ["out", "a", 1]],)])


def dept_summary(text):
    acc = {}
    for row in csv.DictReader(io.StringIO(text)):
        try:
            sal = int(row["salary"].strip())
        except ValueError:
            continue
        a = acc.setdefault(row["dept"], {"count": 0, "sum": 0, "top": None, "max": None})
        a["count"] += 1
        a["sum"] += sal
        if a["max"] is None or sal > a["max"]:
            a["max"], a["top"] = sal, row["name"]
    return {d: {"count": a["count"], "mean": round(a["sum"] / a["count"], 2), "top": a["top"]}
            for d, a in acc.items()}


_C = 'name,dept,salary\nAnn,eng,100\n"Lee, Bo",eng,150\nCy,ops,n/a\nDi,ops,90\n'

add(7, "Department summary from CSV", 20, """
Write `dept_summary(text)`. text is CSV with a header row naming the columns name, dept and salary (in any order). Fields may be quoted and a quoted field may hold a comma, so use the csv module. Skip a row when its salary, with spaces stripped, is not something int() accepts. Return a dict of dept to a dict with "count" (rows kept), "mean" (average salary, rounded to 2 places with round()) and "top" (name on the highest salary; on a tie, the one earlier in the file). A dept with no kept rows does not appear.
""", dept_summary,
    [((_C,), {"eng": {"count": 2, "mean": 125.0, "top": "Lee, Bo"}, "ops": {"count": 1, "mean": 90.0, "top": "Di"}}),
     (("name,dept,salary\n",), {})],
    [("salary,name,dept\n100,Ann,eng\n",), ("name,dept,salary\nA,x,10\nB,x,10\nC,x,9\n",),
     ("name,dept,salary\nA,x,1\nB,x,2\nC,x,2\n",), ("name,dept,salary\nA,x, 50 \nB,x,\nC,y,1.5\nD,y,abc\n",),
     ("name,dept,salary\nA,x,-5\nB,x,-3\n",), ('dept,salary,name\n"r, d",7,"O""Neil"\n"r, d",8,Zed\nops,3,Al\n',),
     ("name,dept,salary\nA,x,1\nB,y,2\nC,z,3\nD,x,2\nE,x,2\n",), ("name,dept,salary\nA,x,10\nB,x,11\nC,x,11\n",)])
