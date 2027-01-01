"""OPERATION FORWARD DEPLOYED, remediation set for strings and lists (Vision, problem foundry).
10 fresh problems on Chapter 2's subjects, pulled by tag when the repair rules fire.
Each entry: tags (primary first), statement, time bar, reference solution, hand-written
examples and hidden test inputs. tools/build.py turns this into the posted statements
and the box-only hidden test files. BOX ONLY: this file holds the reference solutions."""

RAISES = "__raises__ValueError"
P = []


def add(tags, title, bar, text, ref, examples, hidden):
    P.append(dict(id="RS-%02d" % (len(P) + 1), tags=tags, title=title, bar=bar,
                  text=text.strip(), fn=ref.__name__, ref=ref,
                  examples=examples, hidden=hidden))


# ---------------------------------------------------------------- strings
def initials(name):
    return "".join(w[0].upper() for w in name.split())


add(["strings", "lists"], "Initials", 8, """
Write `initials(name)`. `name` is a string of words separated by one or more spaces, and it may have spaces at either end. Return one string made of the first character of each word, uppercased, in order, with nothing between them. Return an empty string when there are no words.
""", initials,
    [(("ann lee",), "AL"), (("  mary   jo  shaw ",), "MJS"), (("",), "")],
    [("x",), ("   ",), ("Bo",), ("a b c d",), ("ann  lee",), (" cy",), ("cy ",),
     ("o'neil mary-jane",), ("3m co",), ("ALL CAPS here",)])


def mask_code(code):
    n = len(code)
    if n <= 4:
        return code
    return "*" * (n - 4) + code[-4:]


add(["strings"], "Mask all but the last four", 8, """
Write `mask_code(code)`. Return a string of the same length as `code` in which every character except the last four is replaced by `*`. A string of four characters or fewer comes back unchanged.
""", mask_code,
    [(("secretword",), "******word"), (("abcd",), "abcd"), (("",), "")],
    [("a",), ("abc",), ("abcde",), ("abcdef",), ("abcdefgh",), ("abcdefghijklmnop",),
     ("ab cd ef",), ("**xy**",), ("aaaaa",)])


def set_char(text, i, ch):
    n = len(text)
    if i < -n or i >= n:
        raise ValueError("no position %r" % (i,))
    if i < 0:
        i += n
    return text[:i] + ch + text[i + 1:]


add(["strings", "errors"], "Replace one character", 10, """
Write `set_char(text, i, ch)`. A string cannot be changed in place, so return a new string that equals `text` except that the character at position `i` is replaced by the one-character string `ch`. `i` works like a Python index: 0 is the first character and -1 is the last. If `text` has no position `i`, raise ValueError.
""", set_char,
    [(("cat", 0, "b"), "bat"), (("cat", -1, "p"), "cap"), (("cat", 3, "x"), RAISES)],
    [("cat", 2, "p"), ("cat", 1, "u"), ("cat", -3, "b"), ("cat", -2, "o"), ("cat", -4, "x"),
     ("", 0, "x"), ("", -1, "x"), ("a", 0, "a"), ("hello", -2, "L"), ("aaa", 1, "b"), ("hello", 5, "!"),
     ("hello", -1, "!"), ("a", -1, "b"), ("ab", -1, "c"), ("xyz", -1, "q"), ("go", -1, "t"), ("level", -1, "s")])


def clean_label(raw):
    return "_".join(raw.lower().split())


add(["strings"], "Clean a label", 8, """
Write `clean_label(raw)`. Return `raw` in lowercase, with whitespace removed from both ends and every run of whitespace between words replaced by a single underscore. Whitespace means spaces, tabs and line breaks. A string with no words gives an empty string.
""", clean_label,
    [(("  Net Asset Value ",), "net_asset_value"), (("MAP",), "map"), (("   ",), "")],
    [("",), ("Two  Spaces",), ("a\tb",), ("Tab\t\tTab",), ("line\nbreak",), ("already_ok",),
     (" X ",), ("one two  three   four",), ("  lead",), ("Mixed \t Kinds",)])


def join_and(items):
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


add(["strings", "lists"], "Join with and", 10, """
Write `join_and(items)`. `items` is a list of strings. Return them as one string the way a sentence lists things: a comma and a space between items, except that the last two are joined by the word `and` with a space on each side. One item comes back as it is. An empty list gives an empty string.
""", join_and,
    [((["tea", "milk", "rice"],), "tea, milk and rice"), ((["tea", "milk"],), "tea and milk"), (([],), "")],
    [(["tea"],), (["a", "b", "c", "d"],), (["a", "b", "c", "d", "e"],), (["x and y", "z"],),
     (["one, two", "three", "four"],), (["A"],), (["b", "a"],), (["salt", "salt", "salt"],), (["x"],), (["a and b"],), (["one, two"],)])


# ---------------------------------------------------------------- lists
def middle(items):
    n = len(items)
    if n == 0:
        return []
    if n % 2:
        return [items[n // 2]]
    return items[n // 2 - 1:n // 2 + 1]


add(["lists"], "Middle of a list", 8, """
Write `middle(items)`. Return a new list holding the middle of `items`: the one middle item when the list has an odd number of items, the two middle items in order when it has an even number, and an empty list when `items` is empty.
""", middle,
    [(([1, 2, 3],), [2]), (([1, 2, 3, 4],), [2, 3]), (([],), [])],
    [([7],), ([7, 8],), (["a", "b", "c", "d", "e"],), (["a", "b", "c", "d", "e", "f"],),
     ([5, 5, 6, 5, 5],), ([1, 2, 3, 4, 5, 6, 7],), ([0, 0],), (["x", "y", "z", "w", "v", "u", "t", "s"],)])


def flatten_once(items):
    out = []
    for x in items:
        if isinstance(x, list):
            out.extend(x)
        else:
            out.append(x)
    return out


add(["lists", "loops"], "Flatten one level", 10, """
Write `flatten_once(items)`. Each item of `items` is either a list or a single value (a string or a whole number). Return a new list in which each inner list is replaced by its own items, in order, and each single value stays as it is. Go one level only: a list inside an inner list stays a list. A string is a single value and stays whole.
""", flatten_once,
    [(([[1, 2], 3, [4]],), [1, 2, 3, 4]), ((["ab", ["cd", "ef"]],), ["ab", "cd", "ef"]),
     (([[1, [2, 3]], 4],), [1, [2, 3], 4])],
    [([],), ([1, 2, 3],), ([[], []],), ([[[]]],), ([["a"], "bc", [1, "de"]],), ([[1], [2], [3]],),
     (["tea", "milk"],), ([[["x", "y"]], "z"],), ([0, [0], [[0]]],)])


def rotate_left(items, k):
    n = len(items)
    if n == 0:
        return []
    k = k % n
    return items[k:] + items[:k]


add(["lists"], "Rotate left", 10, """
Write `rotate_left(items, k)`. `k` is a whole number, 0 or more. Return a new list holding the items of `items` moved `k` places to the left, where an item that leaves the front comes back in at the end. `k` can be larger than the length of the list. An empty list gives an empty list.
""", rotate_left,
    [(([1, 2, 3, 4], 1), [2, 3, 4, 1]), (([1, 2, 3], 3), [1, 2, 3]), (([1, 2, 3], 4), [2, 3, 1])],
    [([], 3), ([1], 5), ([1, 2, 3], 0), ([1, 2, 3], 2), ([1, 2, 3, 4, 5], 12), (["a", "b"], 1),
     (["a", "b"], 3), ([1, 2, 3, 4], 2), ([1, 2, 3, 4], 6), ([9, 8, 7], 300)])


def chunk(items, size):
    if size < 1:
        raise ValueError("size must be 1 or more")
    out = []
    i = 0
    while i < len(items):
        out.append(items[i:i + size])
        i += size
    return out


add(["lists", "loops", "errors"], "Cut a list into chunks", 12, """
Write `chunk(items, size)`. Return a list of lists that holds the items of `items` in order, `size` items to each inner list. When the items do not divide evenly, the last inner list is shorter. An empty list gives an empty list. If `size` is less than 1, raise ValueError.
""", chunk,
    [(([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]), (([1, 2, 3, 4], 2), [[1, 2], [3, 4]]),
     (([1, 2], 0), RAISES)],
    [([], 2), ([1], 1), ([1, 2, 3], 1), ([1, 2, 3], 5), ([1, 2, 3], 3), ([1, 2], -1), ([], 0),
     (["a", "b", "c", "d", "e", "f", "g"], 3), ([1, 2, 3, 4, 5, 6, 7, 8, 9], 4)])


def pluck(rows, key):
    return [r[key] for r in rows if key in r]


add(["lists", "dicts"], "Pluck one field", 10, """
Write `pluck(rows, key)`. `rows` is a list of dicts. Return a list of the values stored under `key`, one for each dict that has that key, in the order of `rows`. Skip a dict that does not have the key. A dict that has the key counts whatever the value is, including None, 0 and an empty string.
""", pluck,
    [(([{"n": "ann", "age": 3}, {"n": "bo"}, {"n": "cy", "age": 5}], "age"), [3, 5]),
     (([{"a": None}, {"b": 1}], "a"), [None]), (([], "a"), [])],
    [([{"a": 1}], "a"), ([{"a": 1}, {"b": 2}], "b"), ([{"a": None}, {"a": 0}, {"a": ""}], "a"),
     ([{"a": [1]}, {"a": []}], "a"), ([{"A": 1}], "a"), ([{}, {}], "k"),
     ([{"k": False}, {"k": True}], "k"), ([{"x": 1, "y": 2}, {"y": 3, "x": 4}], "y"),
     ([{"k": "a"}, {"k": "a"}, {"j": "a"}], "k")])
