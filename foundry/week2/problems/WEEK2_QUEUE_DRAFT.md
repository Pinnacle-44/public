*WEEK 2 DRAFT, session 1 of 7: comprehensions*

*W2-01  Invert an index*  (session 1, comprehensions; time bar 8 min; 12 graded cases)
Write `invert_index(d)`. The input maps a name to a list of tags. Return a dict that maps each tag to the sorted list of names that carry it. A tag listed twice under one name counts once. Names with no tags do not appear.
• `invert_index({'ann': ['x', 'y'], 'bo': ['y']})` returns `{'x': ['ann'], 'y': ['ann', 'bo']}`
• `invert_index({})` returns `{}`

*W2-02  Cells over a limit*  (session 1, comprehensions; time bar 6 min; 10 graded cases)
Write `cells_over(grid, limit)`. The grid is a list of rows of integers; rows can differ in length. Return a list of [row_index, column_index, value] for every value strictly greater than the limit, in row order, then column order.
• `cells_over([[1, 5], [7]], 4)` returns `[[0, 1, 5], [1, 0, 7]]`
• `cells_over([], 0)` returns `[]`

*W2-03  Pick fields*  (session 1, comprehensions; time bar 8 min; 9 graded cases)
Write `pick_fields(records, fields)`. Records is a list of dicts; fields is a list of key names. For each record build a dict holding only the listed keys the record has. Drop a record whose result is empty. Keep record order. A value of None is still a value.
• `pick_fields([{'a': 1, 'b': 2}, {'c': 3}], ['a', 'c'])` returns `[{'a': 1}, {'c': 3}]`
• `pick_fields([{'a': 1}], [])` returns `[]`

*WEEK 2 DRAFT, session 2 of 7: generators*

*W2-04  Chunks*  (session 2, generators; time bar 8 min; 10 graded cases)
Write a generator function `chunks(items, size)`. Yield consecutive slices of the list, each of length size; the last one can be shorter. Yield nothing for an empty list. Raise ValueError when size is less than 1. It must be a generator: returning a list is a miss.
• `chunks([1, 2, 3, 4, 5], 2)` yields, in order, `[[1, 2], [3, 4], [5]]`
• `chunks([1], 0)` raises ValueError

*W2-05  New highs*  (session 2, generators; time bar 6 min; 9 graded cases)
Write a generator function `new_highs(nums)`. Yield each number that is strictly greater than every number before it. The first number always counts. It must be a generator: returning a list is a miss.
• `new_highs([3, 1, 4, 4, 5, 2])` yields, in order, `[3, 4, 5]`
• `new_highs([])` yields, in order, `[]`

*W2-06  Merge two sorted lists*  (session 2, generators; time bar 12 min; 11 graded cases)
Write a generator function `merge_sorted(a, b)`. Both lists are sorted ascending. Yield every value of both, ascending, duplicates kept. Do not call sort or sorted, and do not build the merged list first. It must be a generator: returning a list is a miss.
• `merge_sorted([1, 4, 9], [2, 4, 10, 11])` yields, in order, `[1, 2, 4, 4, 9, 10, 11]`
• `merge_sorted([], [])` yields, in order, `[]`

*WEEK 2 DRAFT, session 3 of 7: JSON and CSV*

*W2-07  CSV totals*  (session 3, JSON and CSV; time bar 12 min; 16 graded cases)
Write `csv_totals(text)`. The text is CSV with a header row that has a `name` column and an `amount` column, in any position, possibly among other columns. Fields can be quoted and a quoted field can hold a comma. Strip spaces around name and amount. A row counts when its name is not empty and its amount is an optional minus sign followed by digits only; skip every other row. Return a dict of name to total as an integer.
• `csv_totals('name,amount\nann,5\nbo,x\nann,-2\n')` returns `{'ann': 3}`
• `csv_totals('id,amount,name\n1,10,"Lee, Jo"\n2, 4 , Lee\n')` returns `{'Lee, Jo': 10, 'Lee': 4}`

*W2-08  JSON leaf paths*  (session 3, JSON and CSV; time bar 15 min; 16 graded cases)
Write `json_paths(text)`. Parse the text as JSON. Return the sorted list of paths to every leaf. A leaf is any value that is not a dict or list, and also an empty dict or an empty list. A path joins the keys from the root with a dot; a list position is its index as text. The path of a root that is itself a leaf is the empty string. Sort the paths as plain strings. Raise ValueError when the text is not valid JSON.
• `json_paths('{"a": {"b": 1, "c": [true, null]}, "d": "x"}')` returns `['a.b', 'a.c.0', 'a.c.1', 'd']`
• `json_paths('7')` returns `['']`
• `json_paths('{oops')` raises ValueError

*W2-09  Typed rows from CSV*  (session 3, JSON and CSV; time bar 12 min; 15 graded cases)
Write `typed_rows(text)`. The text is CSV; the first row is the header. Return one dict per data row, header name to value. Convert each cell: empty becomes None; an optional minus sign followed by digits only becomes an integer; true or false in any letter case becomes a boolean; anything else stays the string exactly as it is (no stripping). A row with too few cells gets None for the missing ones; cells past the header are ignored. Skip lines that are completely empty. No rows at all returns an empty list.
• `typed_rows('id,ok,name\n1,TRUE,ann\n-2,,bo\n')` returns `[{'id': 1, 'ok': True, 'name': 'ann'}, {'id': -2, 'ok': None, 'name': 'bo'}]`
• `typed_rows('')` returns `[]`

*WEEK 2 DRAFT, session 4 of 7: Big-O*

*W2-10  Pair with sum*  (session 4, Big-O; time bar 8 min; 12 graded cases)
Write `has_pair_sum(nums, target)`. Return True when two values at different positions add up to the target, else False. The list holds integers and can be 50,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
• `has_pair_sum([2, 7, 11], 9)` returns `True`
• `has_pair_sum([5], 10)` returns `False`

*W2-11  Count runs with sum k*  (session 4, Big-O; time bar 15 min; 12 graded cases)
Write `count_sum_k(nums, k)`. Count the runs of one or more neighbouring values whose sum is exactly k. Two runs that start or end at different positions are different runs, even with equal values. Values can be negative or zero. The list can be 50,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
• `count_sum_k([1, 2, 3], 3)` returns `2`
• `count_sum_k([3, -3, 3], 3)` returns `3`
• `count_sum_k([], 0)` returns `0`

*W2-12  Common items in order*  (session 4, Big-O; time bar 8 min; 10 graded cases)
Write `common_in_order(a, b)`. Return the values of list a that also appear in list b, in the order they first appear in a, each value once. Each list can be 60,000 long; each graded case gets 5 s, so a slow method is a miss. Say the time and space cost of your method aloud before you submit.
• `common_in_order([3, 1, 3, 2], [2, 3])` returns `[3, 2]`
• `common_in_order([1], [])` returns `[]`

*WEEK 2 DRAFT, session 5 of 7: JS arrays and objects*

*W2-13  groupBy*  (session 5, JS arrays and objects; time bar 8 min; 9 graded cases)
JavaScript. Write `groupBy(items, key)`. Items is an array of plain objects. Return an object that maps the text form of each item's value under that key (as `String(value)` gives it) to the array of items that have it, in input order. Skip items that do not have the key at all. So the number 1 and the string "1" land in one group.
• `groupBy([{"t": "a", "n": 1}, {"t": "b"}, {"t": "a", "n": 2}], "t")` returns `{"a": [{"t": "a", "n": 1}, {"t": "a", "n": 2}], "b": [{"t": "b"}]}`
• `groupBy([], "t")` returns `{}`

*W2-14  deepEqual*  (session 5, JS arrays and objects; time bar 15 min; 23 graded cases)
JavaScript. Write `deepEqual(a, b)`. The values are JSON data: null, booleans, numbers, strings, arrays and plain objects, nested to any depth. Return true when they hold the same data. Array order matters; object key order does not. Types must match exactly: 1 is not "1", 0 is not false, null is not an empty object, and an array is never equal to an object. Do not compare JSON text.
• `deepEqual({"a": 1, "b": [1, 2]}, {"b": [1, 2], "a": 1})` returns `true`
• `deepEqual([1, 2], [2, 1])` returns `false`
• `deepEqual(1, "1")` returns `false`

*W2-15  mergeDefaults*  (session 5, JS arrays and objects; time bar 12 min; 13 graded cases)
JavaScript. Write `mergeDefaults(obj, defaults)`. Both are plain objects of JSON data. Return a new object. Start from the keys of defaults; a key in obj overrides, with two exceptions. One: a null in obj takes the default when defaults has that key, and stays null when it does not. Two: when both values are plain objects, merge them by these same rules. Arrays are plain values: an array replaces, it is never merged.
• `mergeDefaults({"a": 1, "c": null}, {"a": 0, "b": 2, "c": 3})` returns `{"a": 1, "b": 2, "c": 3}`
• `mergeDefaults({"o": {"x": 1}}, {"o": {"x": 0, "y": 2}})` returns `{"o": {"x": 1, "y": 2}}`

*WEEK 2 DRAFT, session 6 of 7: JS map, filter, reduce*

*W2-16  totalsByCategory*  (session 6, JS map, filter, reduce; time bar 8 min; 12 graded cases)
JavaScript. Write `totalsByCategory(orders)`. Each order is an object with `category` (string), `qty` (integer) and `cents` (integer price of one). Ignore orders whose qty is zero or negative. Return an object mapping each remaining category to the sum of qty times cents. A category with no counted order does not appear.
• `totalsByCategory([{"category": "pen", "qty": 2, "cents": 150}, {"category": "ink", "qty": 0, "cents": 900}, {"category": "pen", "qty": 1, "cents": 100}])` returns `{"pen": 400}`
• `totalsByCategory([])` returns `{}`

*W2-17  topN*  (session 6, JS map, filter, reduce; time bar 12 min; 11 graded cases)
JavaScript. Write `topN(words, n)`. Count each string in the array. Return an array of [word, count] pairs, highest count first; break ties by word in plain string order, where uppercase letters sort before lowercase. Return only the first n pairs; fewer when there are fewer words; an empty array when n is 0.
• `topN(["b", "a", "b", "c", "a", "b"], 2)` returns `[["b", 3], ["a", 2]]`
• `topN(["x"], 0)` returns `[]`

*W2-18  uniqueBy*  (session 6, JS map, filter, reduce; time bar 8 min; 12 graded cases)
JavaScript. Write `uniqueBy(items, key)`. Items is an array of plain objects whose values under that key are strings or numbers. Return a new array that keeps, in order, the first item for each distinct value, compared with strict equality, so 1 and "1" are different. Drop items that do not have the key at all.
• `uniqueBy([{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "c"}], "id")` returns `[{"id": 1, "v": "a"}, {"id": 2, "v": "b"}]`
• `uniqueBy([], "id")` returns `[]`

*WEEK 2 DRAFT, session 7 of 7: SQL kickoff*

*W2-19  History since 2000*  (session 7, SQL kickoff; time bar 6 min; 6 graded databases (the posted rows and 5 unposted sets))
SQL (SQLite), library schema below. Title and year of every book whose genre is exactly 'history' and whose year is 2000 or later. Newest first; break ties by title, A to Z. Two columns: title, year.
• on the posted rows the result is `[["Empires", 2011], ["Borders", 2003], ["Salt", 2003]]`

*W2-20  Loans still out*  (session 7, SQL kickoff; time bar 10 min; 6 graded databases (the posted rows and 5 unposted sets))
SQL (SQLite), library schema below. A loan is still out when its back_date is NULL. Member name and book title for every loan still out, ordered by member name, then title. Two columns: name, title.
• on the posted rows the result is `[["Ava", "Deep Water"], ["Ava", "Night Garden"], ["Ben", "Salt"], ["Cal", "Iron Roads"], ["Eli", "Borders"]]`

*W2-21  Loans per city*  (session 7, SQL kickoff; time bar 12 min; 6 graded databases (the posted rows and 5 unposted sets))
SQL (SQLite), library schema below. For each city, the number of loans taken by the members who live there, returned or not. Show only cities with 2 or more loans. Most loans first; break ties by city, A to Z. Two columns: city, loan count.
• on the posted rows the result is `[["Leeds", 5], ["York", 3]]`

Library schema and the posted rows for session 7 (SQLite):
```
CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, genre TEXT, year INTEGER);
CREATE TABLE loans (id INTEGER PRIMARY KEY, member_id INTEGER, book_id INTEGER, out_date TEXT, back_date TEXT);
INSERT INTO members VALUES (1,'Ava','Leeds'),(2,'Ben','York'),(3,'Cal','Leeds'),(4,'Dee','Hull'),(5,'Eli','York');
INSERT INTO books VALUES (10,'Iron Roads','history',1998),(11,'Salt','history',2003),(12,'Deep Water','fiction',2011),(13,'Empires','history',2011),(14,'Night Garden','fiction',1987),(15,'Atlas of Tides','science',2003),(16,'Borders','history',2003);
INSERT INTO loans VALUES (1,1,11,'2026-01-05','2026-01-20'),(2,1,12,'2026-02-01',NULL),(3,2,13,'2026-02-03','2026-02-17'),(4,3,10,'2026-02-10',NULL),(5,3,15,'2026-03-01','2026-03-09'),(6,5,16,'2026-03-04',NULL),(7,1,14,'2026-03-12',NULL),(8,2,11,'2026-03-15',NULL);
```
