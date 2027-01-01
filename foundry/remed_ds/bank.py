"""OPERATION FORWARD DEPLOYED, remediation set for dicts and sets (Vision, problem foundry).
10 fresh problems at Week 1 difficulty, pulled by tag when the repair rules fire.
Each entry: tags (primary first), statement, time bar, reference solution, hand-written
examples and hidden test inputs. tools/build.py turns this into the posted statements
and the box-only hidden test files. BOX ONLY: this file holds the reference solutions."""

RAISES = "__raises__ValueError"
P = []


def add(tags, title, bar, text, ref, examples, hidden):
    P.append(dict(id="RD-%02d" % (len(P) + 1), tags=tags, title=title, bar=bar,
                  text=text.strip(), fn=ref.__name__, ref=ref,
                  examples=examples, hidden=hidden))


# ---------------------------------------------------------------- dicts
def tally_winner(ballots):
    counts = {}
    for b in ballots:
        counts[b] = counts.get(b, 0) + 1
    if not counts:
        return None
    return min(counts, key=lambda c: (-counts[c], c))


add(["dicts", "sorting"], "Ballot winner", 8, """
Write `tally_winner(ballots)`. `ballots` is a list of candidate names (strings), one per ballot. Return the name with the most ballots. On a tie for the most, return the tied name that comes first in plain string order. Return None for an empty list. Names are compared exactly as given (case matters).
""", tally_winner,
    [((["ann", "bo", "ann"],), "ann"), ((["bo", "ann"],), "ann"), (([],), None)],
    [(["zed"],), (["b", "a", "b", "a", "c"],), (["c", "c", "a", "b", "b", "c"],),
     (["Ann", "ann", "Ann", "ann"],), (["x", "y", "z"],), (["k"] * 5 + ["j"] * 5 + ["l"] * 4,),
     (["b", "a", "a", "b", "b"],), (["", "", "a"],)])


def merge_counts(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


add(["dicts"], "Merge counts", 8, """
Write `merge_counts(a, b)`. Both arguments are dicts of name to whole number; the numbers can be negative or zero. Return a new dict holding every name from either dict with the two numbers added (a name in only one dict keeps its own number). Leave out every name whose final number is 0.
""", merge_counts,
    [(({"x": 2, "y": 1}, {"x": 3, "z": 4}), {"x": 5, "y": 1, "z": 4}),
     (({"x": 2}, {"x": -2}), {})],
    [({}, {}), ({"a": 1}, {}), ({}, {"b": 0}), ({"a": 0, "b": 5}, {"b": -5, "c": 0}),
     ({"a": -1}, {"a": -1}), ({"a": 1, "b": 2, "c": 3}, {"c": -3, "b": -1, "d": 9}),
     ({"k": 7}, {"K": 7}), ({"n": 0}, {"n": 0})])


def group_by_initial(words):
    g = {}
    for w in words:
        if w:
            g.setdefault(w[0].lower(), set()).add(w)
    return {k: sorted(v) for k, v in g.items()}


add(["dicts", "sets", "strings"], "Group by first letter", 10, """
Write `group_by_initial(words)`. Return a dict whose keys are first characters, lowercased, and whose values are lists of the words that start with that character (in either case). Each list holds every distinct word once, exactly as given, in plain sorted order. Two words that differ only by case are different words. Skip empty strings.
""", group_by_initial,
    [((["apple", "Avocado", "bean", "apple"],), {"a": ["Avocado", "apple"], "b": ["bean"]}),
     ((["", "x"],), {"x": ["x"]})],
    [([],), ([""],), (["Bob", "bob", "BOB", "bob"],), (["z", "Z", "zz"],),
     (["pear", "plum", "Peach", "kiwi", "plum", "Kale"],), (["1st", "2nd", "10th"],),
     (["a"],), (["Echo", "echo", "Echo", "", "eel"],)])


def rename_keys(record, mapping):
    out = {}
    for k, v in record.items():
        nk = mapping.get(k, k)
        if nk in out:
            raise ValueError("two keys end up as %r" % (nk,))
        out[nk] = v
    return out


add(["dicts", "errors"], "Rename keys", 10, """
Write `rename_keys(record, mapping)`. Both are dicts with string keys; the values of `mapping` are strings. Return a new dict with the same values as `record`, where each key that is also a key of `mapping` is replaced by the name `mapping` gives it, and every other key keeps its name. Keys of `mapping` that are not in `record` do nothing. If two keys of `record` would end up with the same name, raise ValueError.
""", rename_keys,
    [(({"fn": "Ann", "age": 3}, {"fn": "first_name"}), {"first_name": "Ann", "age": 3}),
     (({"a": 1, "b": 2}, {"a": "b"}), RAISES)],
    [({}, {"a": "b"}), ({"a": 1}, {}), ({"a": 1, "b": 2}, {"a": "b", "b": "a"}),
     ({"a": 1, "b": 2}, {"b": "a"}), ({"a": 1, "b": 2, "c": 3}, {"a": "x", "b": "x"}),
     ({"a": 1, "b": 2, "c": 3}, {"a": "b", "b": "c", "c": "d"}), ({"k": None}, {"k": "k"}),
     ({"x": [1, 2], "y": {"z": 1}}, {"y": "why", "q": "x"}), ({"a": 1, "b": 2}, {"c": "a"})])


def resolve_alias(aliases, name):
    seen = set()
    while name in aliases:
        if name in seen:
            raise ValueError("alias loop at %r" % (name,))
        seen.add(name)
        name = aliases[name]
    return name


add(["dicts", "sets", "loops", "errors"], "Resolve an alias", 12, """
Write `resolve_alias(aliases, name)`. `aliases` is a dict of name to name. Start at `name`. While the current name is a key of `aliases`, move to the name it maps to. Return the first name reached that is not a key. If the walk would never end because it comes back to a name it has already visited, raise ValueError.
""", resolve_alias,
    [(({"bob": "robert", "rob": "bob"}, "rob"), "robert"),
     (({"bob": "robert"}, "ann"), "ann"),
     (({"a": "b", "b": "a"}, "a"), RAISES)],
    [({}, "x"), ({"a": "a"}, "a"), ({"a": "a"}, "b"), ({"a": "b", "b": "c", "c": "d"}, "a"),
     ({"a": "b", "b": "c", "c": "d"}, "c"), ({"a": "b", "b": "c", "c": "b"}, "a"),
     ({"a": "b", "b": "c", "c": "b", "z": "y"}, "z"), ({"x": "y", "y": "x", "q": "r"}, "q"),
     ({"A": "a"}, "A"), ({"1": "2", "2": "3", "3": "4", "4": "5", "5": "1"}, "3"),
     ({"a": "b", "b": "a", "c": "d"}, "b"), ({"p": "q", "q": "r", "r": "p"}, "q"), ({"m": "n", "n": "m", "k": "m"}, "k")])


# ---------------------------------------------------------------- sets
def check_roster(expected, actual):
    e, a = set(expected), set(actual)
    seen, rep = set(), set()
    for x in actual:
        if x in seen:
            rep.add(x)
        seen.add(x)
    return {"missing": sorted(e - a), "extra": sorted(a - e), "repeated": sorted(rep)}


add(["sets", "sorting"], "Check a roster", 10, """
Write `check_roster(expected, actual)`. Both are lists of names (strings). Return a dict with exactly three keys, each holding a sorted list with no repeats: "missing" is the names in `expected` that are not in `actual`; "extra" is the names in `actual` that are not in `expected`; "repeated" is the names that appear more than once in `actual`. Repeats inside `expected` mean nothing.
""", check_roster,
    [((["ann", "bo", "cy"], ["bo", "dee", "bo"]), {"missing": ["ann", "cy"], "extra": ["dee"], "repeated": ["bo"]}),
     (([], []), {"missing": [], "extra": [], "repeated": []})],
    [(["a"], []), ([], ["a"]), (["a", "a"], ["a"]), (["a", "b"], ["b", "a"]),
     (["a"], ["z", "z", "z", "y", "y"]), (["c", "b", "a"], ["A", "b", "b", "d", "A"]),
     (["x", "y"], ["x", "x", "y", "y"]), (["m", "n", "m"], ["n", "o", "p", "o"])])


def in_every(lists):
    if not lists:
        return []
    common = set(lists[0])
    for one in lists[1:]:
        common &= set(one)
    return sorted(common)


add(["sets", "lists"], "In every list", 8, """
Write `in_every(lists)`. `lists` is a list of lists of whole numbers. Return a sorted list, with no repeats, of the numbers that appear in every one of the inner lists. Return an empty list when `lists` is empty.
""", in_every,
    [(([[1, 2, 3], [3, 2, 2], [2, 9, 3]],), [2, 3]), (([],), []), (([[5, 1, 5]],), [1, 5])],
    [([[]],), ([[1, 2], []],), ([[1, 2], [3, 4]],), ([[7], [7], [7]],),
     ([[3, 1, 2], [2, 3, 1], [1, 1, 1, 3]],), ([[-1, 0, 1], [0, -1], [-1, -1, 0, 5]],),
     ([[10, 2], [2, 10], [10, 2, 2, 10]],), ([[1], [1, 2], [1, 2, 3], [2, 3]],),
     ([[1, 2], [2], [2, 1]],), ([[1, 2, 3], [4], [3, 2, 1]],),
     ([[1, 2], [3], [1, 2]],), ([[5, 6, 7], [6], [7, 6, 5]],), ([[4], [], [4]],)])


def first_repeat(items):
    seen = set()
    for x in items:
        if x in seen:
            return x
        seen.add(x)
    return None


add(["sets", "loops"], "First repeat", 8, """
Write `first_repeat(items)`. Read the list left to right and return the first item you reach that has already appeared earlier in the list. Return None when no item repeats. Items are strings or whole numbers.
""", first_repeat,
    [(([1, 2, 3, 2, 1],), 2), ((["a", "b"],), None), (([],), None)],
    [([4, 4],), ([4],), ([1, 2, 1, 2],), ([1, 2, 3, 3, 2, 1],), (["a", "A", "a"],),
     (["x", "y", "z", "x", "y"],), ([0, 1, 2, 3, 4, 0],), ([5, 6, 7, 8],), (["", "b", ""],),
     ([1, 2, 2, 1],), (["a", "b", "c", "b", "a"],), ([9, 8, 7, 7, 9],)])


def dedupe_names(names):
    seen, out = set(), []
    for n in names:
        s = n.strip()
        k = s.lower()
        if s and k not in seen:
            seen.add(k)
            out.append(s)
    return out


add(["sets", "strings", "lists"], "Dedupe names", 10, """
Write `dedupe_names(names)`. Strip whitespace from both ends of each name and skip names that end up empty. Two names are the same when they are equal after lowercasing. Return a list of the stripped names in their original order, keeping only the first appearance of each name, in the form it had that first time.
""", dedupe_names,
    [(([" Ann", "ann ", "Bo", "ANN", "bo"],), ["Ann", "Bo"]), ((["  ", ""],), [])],
    [([],), (["a"],), (["b", "a", "B", "A"],), (["Al  ", "  al", "AL", "Alan"],),
     (["x y", "X Y", "xy"],), (["\tZed\n", "zed", " ", "Zed"],), (["a", "b", "c"],),
     (["Mc", "mC", "MC", "mc", "m c"],)])


def mutual_follows(follows):
    f = {u: set(v) for u, v in follows.items()}
    out = set()
    for a, s in f.items():
        for b in s:
            if a != b and a in f.get(b, ()):
                out.add((min(a, b), max(a, b)))
    return [list(p) for p in sorted(out)]


add(["sets", "dicts", "sorting"], "Mutual follows", 12, """
Write `mutual_follows(follows)`. `follows` is a dict of user name to the list of names that user follows. A list can hold the same name more than once, and a followed name need not be a key. Return every pair of two different users who each follow the other, as a two-item list with the names in plain string order. Return each pair once, and return the pairs in sorted order. A user who follows themself makes no pair.
""", mutual_follows,
    [(({"ann": ["bo", "cy"], "bo": ["ann"], "cy": []},), [["ann", "bo"]]),
     (({"ann": ["ann"]},), [])],
    [({},), ({"a": ["b"]},), ({"a": ["b"], "b": ["c"], "c": ["a"]},),
     ({"b": ["a", "a"], "a": ["b", "b", "b"]},),
     ({"d": ["c", "b", "a"], "c": ["d"], "b": ["d", "a"], "a": ["d", "b"]},),
     ({"x": ["x", "y"], "y": ["y", "x"]},), ({"a": ["zed"], "b": ["zed"]},),
     ({"m": ["n", "o"], "n": ["m", "o"], "o": ["m", "n"]},), ({"A": ["a"], "a": ["A"]},),
     ({"q": ["q", "q"]},), ({"a": ["a", "b"], "b": ["c"]},), ({"k": ["k"], "j": ["k"]},)])
