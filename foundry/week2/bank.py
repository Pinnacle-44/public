"""OPERATION FORWARD DEPLOYED, Week 2 problem bank, DRAFT (Vision, problem foundry).
Kinds: py (function), gen (generator function), js (function in a .js file),
sql (one SELECT on the library schema, graded on two seeds). tools/build.py turns
this into the posted queue and the box-only hidden tests. BOX ONLY: holds the
reference solutions and the hidden seed."""
import csv, io, json, re

RAISES = "__raises__ValueError"
P = []


def add(day, kind, title, bar, text, ref, examples, hidden, fn=None):
    P.append(dict(id="W2-%02d" % (len(P) + 1), day=day, kind=kind, title=title, bar=bar,
                  text=text.strip(), fn=fn or getattr(ref, "__name__", None), ref=ref,
                  examples=examples, hidden=hidden))


# ------------------------------------------------------- day 1 comprehensions
def invert_index(d):
    out = {}
    for k, tags in d.items():
        for t in set(tags):
            out.setdefault(t, []).append(k)
    return {t: sorted(ks) for t, ks in out.items()}


add(1, "py", "Invert an index", 8, """
Write `invert_index(d)`. The input maps a name to a list of tags. Return a dict that maps each tag to the sorted list of names that carry it. A tag listed twice under one name counts once. Names with no tags do not appear.
""", invert_index,
    [(({"ann": ["x", "y"], "bo": ["y"]},), {"x": ["ann"], "y": ["ann", "bo"]}), (({},), {})],
    [({"a": []},), ({"a": ["t", "t"]},), ({"b": ["t"], "a": ["t"]},), ({"a": ["p", "q"], "b": ["q", "r"], "c": ["r", "p"]},),
     ({"z": ["k"], "y": ["k"], "x": ["k"]},), ({"a": [""], "b": [""]},), ({"A": ["t"], "a": ["t"]},), ({"a": ["x", "x"]},), ({"b": ["t", "t", "t"], "a": ["t"]},), ({"k": ["p", "q", "p"], "j": ["q", "q"]},)])


def cells_over(grid, limit):
    return [[r, c, v] for r, row in enumerate(grid) for c, v in enumerate(row) if v > limit]


add(1, "py", "Cells over a limit", 6, """
Write `cells_over(grid, limit)`. The grid is a list of rows of integers; rows can differ in length. Return a list of [row_index, column_index, value] for every value strictly greater than the limit, in row order, then column order.
""", cells_over,
    [(([[1, 5], [7]], 4), [[0, 1, 5], [1, 0, 7]]), (([], 0), [])],
    [([[]], 0), ([[3, 3, 3]], 3), ([[4], [], [5, 6]], 4), ([[-1, -2], [-3]], -3), ([[0]], -1),
     ([[1, 2], [3, 4], [5, 6]], 0), ([[9, 1, 9], [1, 9, 1]], 8), ([[2]], 2)])


def pick_fields(records, fields):
    out = [{f: r[f] for f in fields if f in r} for r in records]
    return [o for o in out if o]


add(1, "py", "Pick fields", 8, """
Write `pick_fields(records, fields)`. Records is a list of dicts; fields is a list of key names. For each record build a dict holding only the listed keys the record has. Drop a record whose result is empty. Keep record order. A value of None is still a value.
""", pick_fields,
    [(([{"a": 1, "b": 2}, {"c": 3}], ["a", "c"]), [{"a": 1}, {"c": 3}]), (([{"a": 1}], []), [])],
    [([], ["a"]), ([{"a": None}], ["a"]), ([{"b": 1}, {"b": 2}], ["a"]), ([{"a": 1, "b": 2, "c": 3}], ["c", "a"]),
     ([{"a": 0}, {}, {"a": ""}], ["a"]), ([{"x": [1], "y": {"z": 1}}], ["y", "q"]), ([{"a": 1}, {"a": 1}], ["a", "a"])])


# ------------------------------------------------------- day 2 generators
def chunks(items, size):
    if size < 1:
        raise ValueError(size)
    for i in range(0, len(items), size):
        yield items[i:i + size]


add(2, "gen", "Chunks", 8, """
Write a generator function `chunks(items, size)`. Yield consecutive slices of the list, each of length size; the last one can be shorter. Yield nothing for an empty list. Raise ValueError when size is less than 1. It must be a generator: returning a list is a miss.
""", chunks,
    [(([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]), (([1], 0), RAISES)],
    [([], 3), ([1, 2, 3], 3), ([1, 2, 3], 5), ([1, 2, 3, 4], 1), (["a", "b", "c", "d", "e", "f", "g"], 3), ([], 0), ([1, 2], -1),
     ([[1], [2], [3]], 2)])


def new_highs(nums):
    best = None
    for n in nums:
        if best is None or n > best:
            best = n
            yield n


add(2, "gen", "New highs", 6, """
Write a generator function `new_highs(nums)`. Yield each number that is strictly greater than every number before it. The first number always counts. It must be a generator: returning a list is a miss.
""", new_highs,
    [(([3, 1, 4, 4, 5, 2],), [3, 4, 5]), (([],), [])],
    [([7],), ([5, 5, 5],), ([1, 2, 3],), ([3, 2, 1],), ([-5, -7, -5, -4],), ([0, -1, 0, 1, 0, 2],), ([2.5, 2, 3],)])


def merge_sorted(a, b):
    i = j = 0
    while i < len(a) and j < len(b):
        if b[j] < a[i]:
            yield b[j]
            j += 1
        else:
            yield a[i]
            i += 1
    yield from a[i:]
    yield from b[j:]


add(2, "gen", "Merge two sorted lists", 12, """
Write a generator function `merge_sorted(a, b)`. Both lists are sorted ascending. Yield every value of both, ascending, duplicates kept. Do not call sort or sorted, and do not build the merged list first. It must be a generator: returning a list is a miss.
""", merge_sorted,
    [(([1, 4, 9], [2, 4, 10, 11]), [1, 2, 4, 4, 9, 10, 11]), (([], []), [])],
    [([1], []), ([], [1]), ([1, 1], [1]), ([1, 2, 3], [4, 5, 6]), ([4, 5, 6], [1, 2, 3]), ([1, 3, 5], [2, 4, 6]),
     ([-3, 0], [-2, -1, 7]), (["a", "c"], ["b"]), ([5], [5])])


# ------------------------------------------------------- day 3 JSON and CSV
def csv_totals(text):
    out = {}
    for row in csv.DictReader(io.StringIO(text)):
        name = (row.get("name") or "").strip()
        amt = (row.get("amount") or "").strip()
        if not name or not re.fullmatch(r"-?[0-9]+", amt):
            continue
        out[name] = out.get(name, 0) + int(amt)
    return out


add(3, "py", "CSV totals", 12, """
Write `csv_totals(text)`. The text is CSV with a header row that has a `name` column and an `amount` column, in any position, possibly among other columns. Fields can be quoted and a quoted field can hold a comma. Strip spaces around name and amount. A row counts when its name is not empty and its amount is an optional minus sign followed by digits only; skip every other row. Return a dict of name to total as an integer.
""", csv_totals,
    [(("name,amount\nann,5\nbo,x\nann,-2\n",), {"ann": 3}),
     (('id,amount,name\n1,10,"Lee, Jo"\n2, 4 , Lee\n',), {"Lee, Jo": 10, "Lee": 4})],
    [("name,amount\n",), ("name,amount",), ("name,amount\n,5\nann,\n",), ("name,amount\nann,1.5\nann,+2\nann,2\n",),
     ("amount,name\n3,ann\n4,bo\n5,ann\n",), ("name,amount\nann\nbo,2\n",), ("name,amount,note\nann,1,\"a,b\"\nann,2,x,extra\n",),
     ("name,amount\n\nann,7\n\n",), ("name,amount\nann,0\nann,-0\n",), ("name,amount\n ann ,1\nann,1\nAnn,1\n",),
     ('name,amount\n"ann","12"\n"ann","1 2"\n',), ("name,amount\n\"Lee, Jo\",4\n\"Lee, Jo\",6\n",), ("note,name,amount\n\"a,b\",kim,3\nplain,kim,2\n",), ("amount,name\n7,\"Roe, A\"\n",)])


def json_paths(text):
    doc = json.loads(text)
    out = []

    def walk(v, path):
        if isinstance(v, dict) and v:
            for k in v:
                walk(v[k], path + [k])
        elif isinstance(v, list) and v:
            for i, x in enumerate(v):
                walk(x, path + [str(i)])
        else:
            out.append(".".join(path))
    walk(doc, [])
    return sorted(out)


add(3, "py", "JSON leaf paths", 15, """
Write `json_paths(text)`. Parse the text as JSON. Return the sorted list of paths to every leaf. A leaf is any value that is not a dict or list, and also an empty dict or an empty list. A path joins the keys from the root with a dot; a list position is its index as text. The path of a root that is itself a leaf is the empty string. Sort the paths as plain strings. Raise ValueError when the text is not valid JSON.
""", json_paths,
    [(('{"a": {"b": 1, "c": [true, null]}, "d": "x"}',), ["a.b", "a.c.0", "a.c.1", "d"]),
     (("7",), [""]), (("{oops",), RAISES)],
    [("{}",), ("[]",), ("null",), ('{"a": {}}',), ('{"a": []}',), ("[[1, 2], [3]]",), ('{"b": 1, "a": 2}',),
     ('{"a": [{"b": [{"c": 1}]}]}',), ("",), ("[1,]",), ('[0,1,2,3,4,5,6,7,8,9,10]',), ('{"": 1}',), ('"text"',)])


def typed_rows(text):
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        return []
    head, out = rows[0], []
    for r in rows[1:]:
        if not r:
            continue
        rec = {}
        for i, h in enumerate(head):
            c = r[i] if i < len(r) else ""
            if c == "":
                v = None
            elif re.fullmatch(r"-?[0-9]+", c):
                v = int(c)
            elif c.lower() in ("true", "false"):
                v = c.lower() == "true"
            else:
                v = c
            rec[h] = v
        out.append(rec)
    return out


add(3, "py", "Typed rows from CSV", 12, """
Write `typed_rows(text)`. The text is CSV; the first row is the header. Return one dict per data row, header name to value. Convert each cell: empty becomes None; an optional minus sign followed by digits only becomes an integer; true or false in any letter case becomes a boolean; anything else stays the string exactly as it is (no stripping). A row with too few cells gets None for the missing ones; cells past the header are ignored. Skip lines that are completely empty. No rows at all returns an empty list.
""", typed_rows,
    [(("id,ok,name\n1,TRUE,ann\n-2,,bo\n",), [{"id": 1, "ok": True, "name": "ann"}, {"id": -2, "ok": None, "name": "bo"}]),
     (("",), [])],
    [("a,b\n",), ("a,b\n1\n",), ("a\n1,2,3\n",), ("a,b\n 1,1 \n",), ("a\n1.0\n+1\n--1\n-\n",), ("a,b\nFalse,falsey\n",),
     ("a,b\n\n1,2\n\n",), ('a,b\n"x,y",""\n',), ("a\n007\n-0\n",), ("a,b\nnull,None\n",), ("a,b\n+5,x\n",), ("a\n1_000\n",), ("a,b\n 7,8 \n",)])


# ------------------------------------------------------- day 4 Big-O
BIG = 50000


def has_pair_sum(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return True
        seen.add(n)
    return False


add(4, "py", "Pair with sum", 8, """
Write `has_pair_sum(nums, target)`. Return True when two values at different positions add up to the target, else False. The list holds integers and can be 50,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
""", has_pair_sum,
    [(([2, 7, 11], 9), True), (([5], 10), False)],
    [([5, 5], 10), ([], 0), ([0], 0), ([-3, 3], 0), ([1, 2, 3], 6), ([1, 2, 3], 5), (list(range(BIG)), -1),
     (list(range(BIG)), 2 * BIG - 3), ([7] * BIG, 15), (list(range(BIG, 0, -1)), 2 * BIG)])


def count_sum_k(nums, k):
    seen, run, out = {0: 1}, 0, 0
    for n in nums:
        run += n
        out += seen.get(run - k, 0)
        seen[run] = seen.get(run, 0) + 1
    return out


add(4, "py", "Count runs with sum k", 15, """
Write `count_sum_k(nums, k)`. Count the runs of one or more neighbouring values whose sum is exactly k. Two runs that start or end at different positions are different runs, even with equal values. Values can be negative or zero. The list can be 50,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
""", count_sum_k,
    [(([1, 2, 3], 3), 2), (([3, -3, 3], 3), 3), (([], 0), 0)],
    [([0], 0), ([1, 1, 1], 2), ([5], 1), ([0, 0, 0], 0), ([-1, -1, 2], 0), ([1, -1] * (BIG // 2), 0), ([0] * BIG, 0),
     ([1] * BIG, 3), (list(range(BIG)), 10 ** 12)])


def common_in_order(a, b):
    sb, seen, out = set(b), set(), []
    for x in a:
        if x in sb and x not in seen:
            seen.add(x)
            out.append(x)
    return out


add(4, "py", "Common items in order", 8, """
Write `common_in_order(a, b)`. Return the values of list a that also appear in list b, in the order they first appear in a, each value once. Each list can be 60,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
""", common_in_order,
    [(([3, 1, 3, 2], [2, 3]), [3, 2]), (([1], []), [])],
    [([], [1]), ([1, 1, 1], [1]), ([1, 2, 3], [4, 5]), (["b", "a"], ["a", "b", "a"]), ([1, "1"], ["1"]),
     (list(range(60000)), list(range(30000, 90000))), (list(range(BIG, 0, -1)), list(range(0, 2 * BIG, 2))),
     ([9] * BIG + list(range(1000)), list(range(500)))])

# ------------------------------------------------------- day 5 JS arrays and objects
add(5, "js", "groupBy", 8, """
JavaScript. Write `groupBy(items, key)`. Items is an array of plain objects. Return an object that maps the text form of each item's value under that key (as `String(value)` gives it) to the array of items that have it, in input order. Skip items that do not have the key at all. So the number 1 and the string "1" land in one group.
""", """function groupBy(items, key) {
  const out = Object.create(null);
  for (const it of items) {
    if (!Object.prototype.hasOwnProperty.call(it, key)) continue;
    const k = String(it[key]);
    (out[k] = out[k] || []).push(it);
  }
  return out;
}
""",
    [(([{"t": "a", "n": 1}, {"t": "b"}, {"t": "a", "n": 2}], "t"), {"a": [{"t": "a", "n": 1}, {"t": "a", "n": 2}], "b": [{"t": "b"}]}),
     (([], "t"), {})],
    [([{"x": 1}], "t"), ([{"t": 1}, {"t": "1"}], "t"), ([{"t": None}, {"t": True}, {"t": False}], "t"), ([{"t": ""}, {"t": ""}], "t"),
     ([{"t": "b"}, {"t": "a"}, {"t": "b"}, {}], "t"), ([{"a": 1, "b": 2}, {"a": 1, "b": 3}], "b"), ([{"t": 0}, {"t": -1.5}], "t")],
    fn="groupBy")

add(5, "js", "deepEqual", 15, """
JavaScript. Write `deepEqual(a, b)`. The values are JSON data: null, booleans, numbers, strings, arrays and plain objects, nested to any depth. Return true when they hold the same data. Array order matters; object key order does not. Types must match exactly: 1 is not "1", 0 is not false, null is not an empty object, and an array is never equal to an object. Do not compare JSON text.
""", """function deepEqual(a, b) {
  if (a === b) return true;
  if (a === null || b === null || typeof a !== "object" || typeof b !== "object") return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (Array.isArray(a)) return a.length === b.length && a.every((x, i) => deepEqual(x, b[i]));
  const ka = Object.keys(a), kb = Object.keys(b);
  return ka.length === kb.length && ka.every(k => Object.prototype.hasOwnProperty.call(b, k) && deepEqual(a[k], b[k]));
}
""",
    [(({"a": 1, "b": [1, 2]}, {"b": [1, 2], "a": 1}), True), (([1, 2], [2, 1]), False), ((1, "1"), False)],
    [([], {}), (None, {}), (None, None), (0, False), ([], []), ({}, {}), ({"0": 1}, [1]), ({"a": 1}, {"b": 1}), ({"a": 1}, {"a": 1, "b": 2}),
     ({"a": 1, "b": 2}, {"a": 1}), ({"a": {"b": [1, {"c": None}]}}, {"a": {"b": [1, {"c": None}]}}),
     ({"a": {"b": [1, {"c": None}]}}, {"a": {"b": [1, {"c": 0}]}}), ([1, [2, [3]]], [1, [2, [3]]]), ([1, 2], [1, 2, 3]), ("a", "a"),
     ({"a": None}, {"b": None}),
     ([1, 2], {"0": 1, "1": 2}), ({"0": "a"}, ["a"]), ({"x": []}, {"x": {}}), ([[]], [{}])],
    fn="deepEqual")

add(5, "js", "mergeDefaults", 12, """
JavaScript. Write `mergeDefaults(obj, defaults)`. Both are plain objects of JSON data. Return a new object. Start from the keys of defaults; a key in obj overrides, with two exceptions. One: a null in obj takes the default when defaults has that key, and stays null when it does not. Two: when both values are plain objects, merge them by these same rules. Arrays are plain values: an array replaces, it is never merged.
""", """function mergeDefaults(obj, defaults) {
  const isObj = v => v !== null && typeof v === "object" && !Array.isArray(v);
  const out = {};
  for (const k of Object.keys(defaults)) out[k] = defaults[k];
  for (const k of Object.keys(obj)) {
    const v = obj[k];
    if (v === null) { if (!Object.prototype.hasOwnProperty.call(defaults, k)) out[k] = null; continue; }
    out[k] = (isObj(v) && isObj(defaults[k])) ? mergeDefaults(v, defaults[k]) : v;
  }
  return out;
}
""",
    [(({"a": 1, "c": None}, {"a": 0, "b": 2, "c": 3}), {"a": 1, "b": 2, "c": 3}),
     (({"o": {"x": 1}}, {"o": {"x": 0, "y": 2}}), {"o": {"x": 1, "y": 2}})],
    [({}, {}), ({}, {"a": 1}), ({"a": None}, {}), ({"a": [1]}, {"a": [2, 3]}), ({"a": {"x": 1}}, {"a": [1]}), ({"a": [1]}, {"a": {"x": 1}}),
     ({"a": 0, "b": "", "c": False}, {"a": 1, "b": "x", "c": True}), ({"a": {"b": {"c": None, "d": 4}}}, {"a": {"b": {"c": 3}, "e": 5}}),
     ({"a": {"x": None}}, {"a": {"y": 1}}), ({"a": 1}, {"a": {"x": 1}}), ({"a": {}}, {"a": {"x": 1}})],
    fn="mergeDefaults")

# ------------------------------------------------------- day 6 JS map, filter, reduce
add(6, "js", "totalsByCategory", 8, """
JavaScript. Write `totalsByCategory(orders)`. Each order is an object with `category` (string), `qty` (integer) and `cents` (integer price of one). Ignore orders whose qty is zero or negative. Return an object mapping each remaining category to the sum of qty times cents. A category with no counted order does not appear.
""", """function totalsByCategory(orders) {
  return orders.filter(o => o.qty > 0).reduce((acc, o) => {
    acc[o.category] = (acc[o.category] || 0) + o.qty * o.cents;
    return acc;
  }, {});
}
""",
    [(([{"category": "pen", "qty": 2, "cents": 150}, {"category": "ink", "qty": 0, "cents": 900}, {"category": "pen", "qty": 1, "cents": 100}],), {"pen": 400}),
     (([],), {})],
    [([{"category": "a", "qty": -1, "cents": 5}],), ([{"category": "a", "qty": 1, "cents": 0}],), ([{"category": "a", "qty": 3, "cents": 7}, {"category": "b", "qty": 1, "cents": 1}],),
     ([{"category": "a", "qty": 1, "cents": 5}, {"category": "a", "qty": -1, "cents": 5}, {"category": "a", "qty": 2, "cents": 5}],),
     ([{"category": "", "qty": 1, "cents": 1}],), ([{"category": "A", "qty": 1, "cents": 1}, {"category": "a", "qty": 1, "cents": 2}],),
     ([{"category": "a", "qty": 1000000, "cents": 1000000}],),
     ([{"category": "b", "qty": -2, "cents": 10}, {"category": "b", "qty": 5, "cents": 10}],), ([{"category": "c", "qty": -3, "cents": 4}, {"category": "d", "qty": 1, "cents": 9}],), ([{"category": "e", "qty": 4, "cents": 25}, {"category": "e", "qty": -4, "cents": 25}],)],
    fn="totalsByCategory")

add(6, "js", "topN", 12, """
JavaScript. Write `topN(words, n)`. Count each string in the array. Return an array of [word, count] pairs, highest count first; break ties by word in plain string order, where uppercase letters sort before lowercase. Return only the first n pairs; fewer when there are fewer words; an empty array when n is 0.
""", """function topN(words, n) {
  const c = new Map();
  for (const w of words) c.set(w, (c.get(w) || 0) + 1);
  return [...c.entries()]
    .sort((x, y) => y[1] - x[1] || (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0))
    .slice(0, n);
}
""",
    [((["b", "a", "b", "c", "a", "b"], 2), [["b", 3], ["a", 2]]), ((["x"], 0), [])],
    [([], 3), (["a"], 5), (["b", "a"], 2), (["b", "a", "B", "A"], 4), (["z", "z", "y", "y", "x"], 1), (["a", "a", "b", "b", "c", "c"], 2),
     (["10", "9", "10", "9"], 2), (["", "", "a"], 1), (["a", "b", "c", "a", "b", "a"], 3)],
    fn="topN")

add(6, "js", "uniqueBy", 8, """
JavaScript. Write `uniqueBy(items, key)`. Items is an array of plain objects whose values under that key are strings or numbers. Return a new array that keeps, in order, the first item for each distinct value, compared with strict equality, so 1 and "1" are different. Drop items that do not have the key at all.
""", """function uniqueBy(items, key) {
  const seen = new Set();
  return items.filter(it => Object.prototype.hasOwnProperty.call(it, key) && !seen.has(it[key]) && seen.add(it[key]));
}
""",
    [(([{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "c"}], "id"), [{"id": 1, "v": "a"}, {"id": 2, "v": "b"}]),
     (([], "id"), [])],
    [([{"v": 1}], "id"), ([{"id": 1}, {"id": "1"}], "id"), ([{"id": "a"}, {"id": "a"}, {"id": "a"}], "id"), ([{"id": 0}, {}, {"id": 0}, {"id": ""}], "id"),
     ([{"id": 3, "n": 1}, {"id": 2, "n": 2}, {"id": 3, "n": 3}, {"id": 2, "n": 4}, {"id": 1, "n": 5}], "id"), ([{"a": 1, "b": 1}, {"a": 2, "b": 1}], "b"),
     ([{"id": "A"}, {"id": "a"}], "id"),
     ([{"id": 2}, {"id": "2"}, {"id": 2}], "id"), ([{"id": "7", "n": 1}, {"id": 7, "n": 2}], "id"), ([{"k": 0}, {"k": "0"}, {"k": 1}], "k")],
    fn="uniqueBy")

# ------------------------------------------------------- day 7 SQL kickoff
SCHEMA = """CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, genre TEXT, year INTEGER);
CREATE TABLE loans (id INTEGER PRIMARY KEY, member_id INTEGER, book_id INTEGER, out_date TEXT, back_date TEXT);"""
SEED_PUBLIC = """INSERT INTO members VALUES (1,'Ava','Leeds'),(2,'Ben','York'),(3,'Cal','Leeds'),(4,'Dee','Hull'),(5,'Eli','York');
INSERT INTO books VALUES (10,'Iron Roads','history',1998),(11,'Salt','history',2003),(12,'Deep Water','fiction',2011),(13,'Empires','history',2011),(14,'Night Garden','fiction',1987),(15,'Atlas of Tides','science',2003),(16,'Borders','history',2003);
INSERT INTO loans VALUES (1,1,11,'2026-01-05','2026-01-20'),(2,1,12,'2026-02-01',NULL),(3,2,13,'2026-02-03','2026-02-17'),(4,3,10,'2026-02-10',NULL),(5,3,15,'2026-03-01','2026-03-09'),(6,5,16,'2026-03-04',NULL),(7,1,14,'2026-03-12',NULL),(8,2,11,'2026-03-15',NULL);"""
SEED_HIDDEN = """INSERT INTO members VALUES (1,'Zed','Bath'),(2,'Amy','Ely'),(3,'Moe','Bath'),(4,'Ian','Ely'),(5,'Uma','Wells'),(6,'Pat','Ripon');
INSERT INTO books VALUES (20,'Kings','history',2000),(21,'Ash','history',1999),(22,'Quiet Sea','historical',2015),(23,'Abbeys','history',2000),(24,'Zero','science',2020),(25,'Walls','history',2019);
INSERT INTO loans VALUES (1,1,20,'2026-01-02',NULL),(2,2,21,'2026-01-03','2026-01-09'),(3,3,22,'2026-01-04',NULL),(4,4,23,'2026-01-05',NULL),(5,5,24,'2026-01-06','2026-01-08'),(6,1,25,'2026-01-07','2026-01-30'),(7,2,20,'2026-02-01',NULL),(8,1,21,'2026-02-02',NULL),(9,4,24,'2026-02-03',NULL),(10,5,23,'2026-02-04','2026-02-06');"""

# Unposted databases 3 to 6 (BOX ONLY). Each holds a history book dated exactly 2000, a still-out list whose
# name order and title order differ, and a city with exactly 2 loans.
SEEDS_MORE = [
"""INSERT INTO members VALUES (1,'Noor','Derby'),(2,'Abe','Truro'),(3,'Gus','Derby'),(4,'Liv','Truro'),(5,'Kit','Perth');
INSERT INTO books VALUES (30,'Tin Mines','history',2000),(31,'Old Ports','history',1995),(32,'Canals','history',2007),(33,'Harbour','History',2012),(34,'Moths','science',2000),(35,'Bridges','history',2007);
INSERT INTO loans VALUES (1,1,30,'2026-01-03',NULL),(2,2,35,'2026-01-04',NULL),(3,3,31,'2026-01-05','2026-01-15'),(4,4,32,'2026-01-06',NULL),(5,5,34,'2026-01-09',NULL),(6,1,33,'2026-01-11','2026-01-19'),(7,2,31,'2026-02-02','2026-02-08'),(8,5,33,'2026-02-05','2026-02-20');""",
"""INSERT INTO members VALUES (1,'Tess','Oban'),(2,'Rolf','Oban'),(3,'Bea','Cork'),(4,'Jon','Cork'),(5,'Wyn','Elgin'),(6,'Hal','Stroud'),(7,'Cy','Elgin');
INSERT INTO books VALUES (40,'Mills','history',2000),(41,'Looms','history',2000),(42,'Reefs','science',2014),(43,'Forts','history',1989),(44,'Guilds','history',2021),(45,'Fen Roads','prehistory',2005);
INSERT INTO loans VALUES (1,1,40,'2026-01-02',NULL),(2,1,44,'2026-01-08','2026-01-30'),(3,2,41,'2026-01-09','2026-01-12'),(4,3,42,'2026-01-10','2026-01-25'),(5,4,43,'2026-01-12',NULL),(6,5,45,'2026-01-14','2026-01-20'),(7,7,45,'2026-02-01','2026-02-03'),(8,3,41,'2026-02-04',NULL),(9,2,42,'2026-02-06',NULL),(10,6,44,'2026-02-07',NULL);""",
"""INSERT INTO members VALUES (1,'Ola','Frome'),(2,'Dev','Selby'),(3,'Mia','Frome'),(4,'Sam','Selby'),(5,'Joy','Louth');
INSERT INTO books VALUES (50,'Quarries','history',2001),(51,'Tolls','history',2000),(52,'Embers','fiction',2000),(53,'Vikings','history',1999),(54,'Saltways','history',2018);
INSERT INTO loans VALUES (1,1,50,'2026-01-04',NULL),(2,2,51,'2026-01-05',NULL),(3,3,52,'2026-01-06','2026-01-13'),(4,4,53,'2026-01-07',NULL),(5,5,54,'2026-01-08','2026-01-22'),(6,5,52,'2026-01-20',NULL),(7,3,54,'2026-02-01',NULL);""",
"""INSERT INTO members VALUES (1,'Bo','Ayr'),(2,'Vi','Ayr'),(3,'Al','Rye'),(4,'Di','Rye'),(5,'Ed','Diss'),(6,'Fay','Ayr');
INSERT INTO books VALUES (60,'Weirs','history',2000),(61,'Docks','history',2009),(62,'Yards','history',1990),(63,'Comets','science',2009),(64,'Roads North','history',2009),(65,'Tides','fiction',2001);
INSERT INTO loans VALUES (1,1,62,'2026-01-02',NULL),(2,1,60,'2026-01-03',NULL),(3,2,61,'2026-01-05','2026-01-09'),(4,3,63,'2026-01-06',NULL),(5,4,64,'2026-01-07','2026-01-21'),(6,5,65,'2026-01-08',NULL),(7,3,61,'2026-01-15',NULL),(8,5,64,'2026-02-01','2026-02-10');""",
]

add(7, "sql", "History since 2000", 6, """
SQL (SQLite), library schema below. Title and year of every book whose genre is exactly 'history' and whose year is 2000 or later. Newest first; break ties by title, A to Z. Two columns: title, year.
""", "SELECT title, year FROM books WHERE genre = 'history' AND year >= 2000 ORDER BY year DESC, title",
    [["Empires", 2011], ["Borders", 2003], ["Salt", 2003]], None)

add(7, "sql", "Loans still out", 10, """
SQL (SQLite), library schema below. A loan is still out when its back_date is NULL. Member name and book title for every loan still out, ordered by member name, then title. Two columns: name, title.
""", "SELECT m.name, b.title FROM loans l JOIN members m ON m.id = l.member_id JOIN books b ON b.id = l.book_id WHERE l.back_date IS NULL ORDER BY m.name, b.title",
    [["Ava", "Deep Water"], ["Ava", "Night Garden"], ["Ben", "Salt"], ["Cal", "Iron Roads"], ["Eli", "Borders"]], None)

add(7, "sql", "Loans per city", 12, """
SQL (SQLite), library schema below. For each city, the number of loans taken by the members who live there, returned or not. Show only cities with 2 or more loans. Most loans first; break ties by city, A to Z. Two columns: city, loan count.
""", "SELECT m.city, COUNT(l.id) FROM members m JOIN loans l ON l.member_id = m.id GROUP BY m.city HAVING COUNT(l.id) >= 2 ORDER BY COUNT(l.id) DESC, m.city",
    [["Leeds", 5], ["York", 3]], None)
