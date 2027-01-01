*W1-01  Word counts*  (day 1, dicts and sets; time bar 10 min; 15 graded cases)
Write `word_counts(text)`. Split the text on whitespace. From each piece, strip these characters from both ends only: period, comma, exclamation mark, question mark, semicolon, colon. Lowercase it. Skip pieces that end up empty. Return a dict of word to count.
• `word_counts('The cat. The CAT!')` returns {'the': 2, 'cat': 2}
• `word_counts('')` returns {}

*W1-02  First unique*  (day 1, dicts and sets; time bar 8 min; 11 graded cases)
Write `first_unique(items)`. Return the first item in the list that appears exactly once in the whole list. Return None when there is no such item. Items are strings or integers.
• `first_unique([3, 5, 3, 7, 5])` returns 7
• `first_unique([])` returns None

*W1-03  Group anagrams*  (day 1, dicts and sets; time bar 12 min; 10 graded cases)
Write `group_anagrams(words)`. Words are lowercase strings. Two words go in the same group when one is a rearrangement of the other's letters. Keep duplicates. Sort the words inside each group, then sort the groups by their first word. Return a list of lists.
• `group_anagrams(['tea', 'eat', 'tan', 'ate', 'nat', 'bat'])` returns [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
• `group_anagrams([])` returns []

*W1-04  Parse key=value line*  (day 2, strings; time bar 12 min; 14 graded cases)
Write `parse_kv(line)`. The line holds segments separated by semicolons, each shaped key=value. Skip segments that are empty or only spaces. Split each segment at its FIRST equals sign; strip spaces around the key and around the value. A later duplicate key wins. Raise ValueError when a segment has no equals sign or its key is empty. Return a dict of strings.
• `parse_kv('a=1; b = 2;;c=x=y')` returns {'a': '1', 'b': '2', 'c': 'x=y'}
• `parse_kv('a=1;oops')` raises ValueError

*W1-05  Compress runs*  (day 2, strings; time bar 10 min; 11 graded cases)
Write `compress_runs(s)`. Replace each run of the same character with the character followed by the run length. A run of length 1 is just the character, with no number. The input holds no digits. Case matters.
• `compress_runs('aaabcc')` returns 'a3bc2'
• `compress_runs('')` returns ''

*W1-06  Normalize phone*  (day 2, strings; time bar 10 min; 16 graded cases)
Write `normalize_phone(raw)`. Keep only the digits 0-9 of the input. If there are 11 digits and the first is 1, drop that 1. If exactly 10 digits remain, return them as (XXX) XXX-XXXX. Otherwise return None.
• `normalize_phone('415-555-0199')` returns '(415) 555-0199'
• `normalize_phone('+1 (415) 555 0199')` returns '(415) 555-0199'
• `normalize_phone('555-0199')` returns None

*W1-07  Totals by customer*  (day 3, aggregation; time bar 12 min; 10 graded cases)
Write `totals_by_customer(orders)`. Each order is a dict with keys "customer" (string) and "cents" (integer, may be negative for a refund). Return a list of [customer, total] pairs, highest total first; on equal totals, customer name ascending.
• `totals_by_customer([{'customer': 'ann', 'cents': 500}, {'customer': 'bob', 'cents': 700}, {'customer': 'ann', 'cents': 200}])` returns [['ann', 700], ['bob', 700]]
• `totals_by_customer([])` returns []

*W1-08  Top k*  (day 3, aggregation; time bar 12 min; 11 graded cases)
Write `top_k(items, k)`. Return the k most frequent items, most frequent first. On equal counts, the item that appears first in the input comes first. If there are fewer than k distinct items, return them all. If k is zero or negative, return an empty list.
• `top_k(['b', 'a', 'b', 'c', 'a', 'd'], 2)` returns ['b', 'a']
• `top_k([], 3)` returns []

*W1-09  Dedupe, keep latest*  (day 3, aggregation; time bar 15 min; 9 graded cases)
Write `dedupe_latest(records)`. Each record is a dict with "id" (integer), "updated" (a date string YYYY-MM-DD) and other keys. Keep one record per id: the one with the latest "updated"; when dates are equal, the one that comes later in the input. Return the kept records, whole, sorted by id.
• `dedupe_latest([{'id': 2, 'updated': '2026-01-05', 'v': 'a'}, {'id': 1, 'updated': '2026-03-01', 'v': 'b'}, {'id': 2, 'updated': '2026-02-01', 'v': 'c'}, {'id': 1, 'updated': '2026-03-01', 'v': 'd'}])` returns [{'id': 1, 'updated': '2026-03-01', 'v': 'd'}, {'id': 2, 'updated': '2026-02-01', 'v': 'c'}]
• `dedupe_latest([])` returns []

*W1-10  Flatten nested JSON*  (day 4, JSON; time bar 15 min; 11 graded cases)
Write `flatten(obj)`. The input is a dict that may hold dicts, lists and plain values to any depth (keys are strings with no slash). Return one flat dict: each plain value keyed by its path, parts joined with a slash, list positions written as numbers. An empty dict or empty list found inside is kept as a value at its path. An empty top-level dict gives an empty dict.
• `flatten({'a': {'b': 1, 'c': [10, {'d': 2}]}, 'e': None})` returns {'a/b': 1, 'a/c/0': 10, 'a/c/1/d': 2, 'e': None}
• `flatten({})` returns {}

*W1-11  Dict diff*  (day 4, JSON; time bar 10 min; 15 graded cases)
Write `dict_diff(old, new)`. Both are flat dicts with string keys. Return a dict with three keys: "added" (keys only in new), "removed" (keys only in old), "changed" (keys in both whose values differ). Each is a sorted list of keys. A key present with value None still counts as present.
• `dict_diff({'a': 1, 'b': 2, 'c': 3}, {'b': 2, 'c': 4, 'd': 5})` returns {'added': ['d'], 'removed': ['a'], 'changed': ['c']}
• `dict_diff({}, {})` returns {'added': [], 'removed': [], 'changed': []}

*W1-12  Pluck from JSON text*  (day 4, JSON; time bar 12 min; 20 graded cases)
Write `pluck(text, path)`. Parse the JSON text. The path is a list of steps: a string step looks up a key in a dict, an integer step takes a position in a list (0 or more; negative positions count as missing). Return the value at the end of the path. Return None as soon as a step cannot be taken (missing key, position out of range, or the wrong kind of container). An empty path returns the whole parsed value. Invalid JSON raises ValueError.
• `pluck('{"a": [{"b": 5}]}', ['a', 0, 'b'])` returns 5
• `pluck('{"a": 1}', ['a', 'b'])` returns None
• `pluck('{oops', [])` raises ValueError

*W1-13  Reconcile two ledgers*  (day 5, sets and intervals; time bar 12 min; 14 graded cases)
Write `reconcile(a, b)`. Each ledger is a list of [id, cents] pairs; ids are strings and are unique inside one ledger. Return a dict with "only_a" (ids only in a), "only_b" (ids only in b) and "mismatched" (ids in both with different cents). Each is a sorted list of ids.
• `reconcile([['t1', 100], ['t2', 250], ['t3', 75]], [['t2', 250], ['t3', 80], ['t4', 10]])` returns {'only_a': ['t1'], 'only_b': ['t4'], 'mismatched': ['t3']}
• `reconcile([], [])` returns {'only_a': [], 'only_b': [], 'mismatched': []}

*W1-14  Merge intervals*  (day 5, sets and intervals; time bar 15 min; 12 graded cases)
Write `merge_intervals(intervals)`. Each interval is [start, end] with integers and start at most end. Merge intervals that overlap or touch ([1, 3] and [3, 5] become [1, 5]; [1, 2] and [3, 4] stay apart). Return the merged intervals sorted by start. Input order is arbitrary.
• `merge_intervals([[5, 8], [1, 3], [2, 4], [8, 9]])` returns [[1, 4], [5, 9]]
• `merge_intervals([])` returns []

*W1-15  Sessionize events*  (day 5, sets and intervals; time bar 15 min; 12 graded cases)
Write `sessionize(times, gap)`. times is a list of event times in whole seconds, in any order, duplicates allowed. Sort them. A new session starts whenever an event comes MORE than gap seconds after the event before it. Return a list of [start, end, count], one per session, in time order.
• `sessionize([100, 10, 20, 105, 300], 30)` returns [[10, 20, 2], [100, 105, 2], [300, 300, 1]]
• `sessionize([], 10)` returns []

*W1-16  Error rates from a log*  (day 6, records and logs; time bar 18 min; 18 graded cases)
Write `error_rates(lines)`. Each good line reads: DATE TIME LEVEL SERVICE: message. Split a line on whitespace. It counts only when it has at least 4 fields, the third is exactly INFO, WARN or ERROR, and the fourth ends with a colon and has at least one character before it. Skip every other line. Return a dict of service name (without the colon) to [error count, total count].
• `error_rates(['2026-11-16 09:00:01 INFO auth: login ok', '2026-11-16 09:00:02 ERROR pay: card declined', '2026-11-16 09:00:03 ERROR pay: timeout', 'garbage', '2026-11-16 09:00:04 WARN pay: slow'])` returns {'auth': [0, 1], 'pay': [2, 3]}
• `error_rates([])` returns {}

*W1-17  Join users to orders*  (day 6, records and logs; time bar 15 min; 9 graded cases)
Write `join_orders(users, orders)`. users is a list of dicts with "id" (integer, unique) and "name". orders is a list of dicts with "user_id" and "cents". Return one dict per user, sorted by id, with keys "id", "name", "orders" (how many orders) and "cents" (their sum). A user with no orders gets 0 and 0. Orders for an unknown user are ignored.
• `join_orders([{'id': 2, 'name': 'bo'}, {'id': 1, 'name': 'ann'}], [{'user_id': 1, 'cents': 500}, {'user_id': 1, 'cents': 250}, {'user_id': 9, 'cents': 99}])` returns [{'id': 1, 'name': 'ann', 'orders': 2, 'cents': 750}, {'id': 2, 'name': 'bo', 'orders': 0, 'cents': 0}]
• `join_orders([], [{'user_id': 1, 'cents': 5}])` returns []

*W1-18  Pivot table*  (day 6, records and logs; time bar 12 min; 9 graded cases)
Write `pivot(rows, row_key, col_key, val_key)`. rows is a list of dicts. Build a dict of dicts: outer key is the row's value under row_key, inner key its value under col_key, and the number stored is the sum of the values under val_key. Skip any row that lacks one of the three keys. Row and column values are strings; values are integers.
• `pivot([{'region': 'east', 'month': 'jan', 'units': 3}, {'region': 'east', 'month': 'feb', 'units': 4}, {'region': 'west', 'month': 'jan', 'units': 5}, {'region': 'east', 'month': 'jan', 'units': 2}, {'region': 'west', 'units': 9}], 'region', 'month', 'units')` returns {'east': {'jan': 5, 'feb': 4}, 'west': {'jan': 5}}
• `pivot([], 'a', 'b', 'c')` returns {}

*W1-19  Rolling average*  (day 7, mixed; time bar 10 min; 15 graded cases)
Write `rolling_average(values, window)`. values is a list of integers. Return the average of each full window of that many consecutive values, in order, each rounded to 2 decimal places with round(). A window longer than the list gives an empty list. A window below 1 raises ValueError.
• `rolling_average([1, 2, 3, 4], 2)` returns [1.5, 2.5, 3.5]
• `rolling_average([1, 2], 3)` returns []
• `rolling_average([1, 2], 0)` raises ValueError

*W1-20  Stock ledger*  (day 7, mixed; time bar 18 min; 10 graded cases)
Write `apply_stock(events)`. Each event is [kind, sku, qty]: kind is "in" or "out", qty is a positive integer. Apply the events in order. An "in" adds to the sku's stock. An "out" removes from it, unless qty is more than the stock on hand at that moment: then the whole event is rejected, stock stays as it was, and the event's position (counting from 0) is recorded. Return a dict with "stock" (sku to quantity, leaving out any sku at zero) and "rejected" (the list of rejected positions, in order).
• `apply_stock([['in', 'a', 5], ['out', 'a', 3], ['out', 'a', 3], ['in', 'b', 1], ['out', 'b', 1]])` returns {'stock': {'a': 2}, 'rejected': [2]}
• `apply_stock([])` returns {'stock': {}, 'rejected': []}

*W1-21  Department summary from CSV*  (day 7, mixed; time bar 20 min; 10 graded cases)
Write `dept_summary(text)`. text is CSV with a header row naming the columns name, dept and salary (in any order). Fields may be quoted and a quoted field may hold a comma, so use the csv module. Skip a row when its salary, with spaces stripped, is not something int() accepts. Return a dict of dept to a dict with "count" (rows kept), "mean" (average salary, rounded to 2 places with round()) and "top" (name on the highest salary; on a tie, the one earlier in the file). A dept with no kept rows does not appear.
• `dept_summary('name,dept,salary\nAnn,eng,100\n"Lee, Bo",eng,150\nCy,ops,n/a\nDi,ops,90\n')` returns {'eng': {'count': 2, 'mean': 125.0, 'top': 'Lee, Bo'}, 'ops': {'count': 1, 'mean': 90.0, 'top': 'Di'}}
• `dept_summary('name,dept,salary\n')` returns {}
