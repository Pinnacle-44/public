*RD-01  Ballot winner*  (tags: dicts, sorting; time bar 8 min; 11 graded cases)
Write `tally_winner(ballots)`. `ballots` is a list of candidate names (strings), one per ballot. Return the name with the most ballots. On a tie for the most, return the tied name that comes first in plain string order. Return None for an empty list. Names are compared exactly as given (case matters).
• `tally_winner(['ann', 'bo', 'ann'])` returns 'ann'
• `tally_winner(['bo', 'ann'])` returns 'ann'
• `tally_winner([])` returns None

*RD-02  Merge counts*  (tags: dicts; time bar 8 min; 10 graded cases)
Write `merge_counts(a, b)`. Both arguments are dicts of name to whole number; the numbers can be negative or zero. Return a new dict holding every name from either dict with the two numbers added (a name in only one dict keeps its own number). Leave out every name whose final number is 0.
• `merge_counts({'x': 2, 'y': 1}, {'x': 3, 'z': 4})` returns {'x': 5, 'y': 1, 'z': 4}
• `merge_counts({'x': 2}, {'x': -2})` returns {}

*RD-03  Group by first letter*  (tags: dicts, sets, strings; time bar 10 min; 10 graded cases)
Write `group_by_initial(words)`. Return a dict whose keys are first characters, lowercased, and whose values are lists of the words that start with that character (in either case). Each list holds every distinct word once, exactly as given, in plain sorted order. Two words that differ only by case are different words. Skip empty strings.
• `group_by_initial(['apple', 'Avocado', 'bean', 'apple'])` returns {'a': ['Avocado', 'apple'], 'b': ['bean']}
• `group_by_initial(['', 'x'])` returns {'x': ['x']}

*RD-04  Rename keys*  (tags: dicts, errors; time bar 10 min; 11 graded cases)
Write `rename_keys(record, mapping)`. Both are dicts with string keys; the values of `mapping` are strings. Return a new dict with the same values as `record`, where each key that is also a key of `mapping` is replaced by the name `mapping` gives it, and every other key keeps its name. Keys of `mapping` that are not in `record` do nothing. If two keys of `record` would end up with the same name, raise ValueError.
• `rename_keys({'fn': 'Ann', 'age': 3}, {'fn': 'first_name'})` returns {'first_name': 'Ann', 'age': 3}
• `rename_keys({'a': 1, 'b': 2}, {'a': 'b'})` raises ValueError

*RD-05  Resolve an alias*  (tags: dicts, sets, loops, errors; time bar 12 min; 16 graded cases)
Write `resolve_alias(aliases, name)`. `aliases` is a dict of name to name. Start at `name`. While the current name is a key of `aliases`, move to the name it maps to. Return the first name reached that is not a key. If the walk would never end because it comes back to a name it has already visited, raise ValueError.
• `resolve_alias({'bob': 'robert', 'rob': 'bob'}, 'rob')` returns 'robert'
• `resolve_alias({'bob': 'robert'}, 'ann')` returns 'ann'
• `resolve_alias({'a': 'b', 'b': 'a'}, 'a')` raises ValueError

*RD-06  Check a roster*  (tags: sets, sorting; time bar 10 min; 10 graded cases)
Write `check_roster(expected, actual)`. Both are lists of names (strings). Return a dict with exactly three keys, each holding a sorted list with no repeats: "missing" is the names in `expected` that are not in `actual`; "extra" is the names in `actual` that are not in `expected`; "repeated" is the names that appear more than once in `actual`. Repeats inside `expected` mean nothing.
• `check_roster(['ann', 'bo', 'cy'], ['bo', 'dee', 'bo'])` returns {'missing': ['ann', 'cy'], 'extra': ['dee'], 'repeated': ['bo']}
• `check_roster([], [])` returns {'missing': [], 'extra': [], 'repeated': []}

*RD-07  In every list*  (tags: sets, lists; time bar 8 min; 16 graded cases)
Write `in_every(lists)`. `lists` is a list of lists of whole numbers. Return a sorted list, with no repeats, of the numbers that appear in every one of the inner lists. Return an empty list when `lists` is empty.
• `in_every([[1, 2, 3], [3, 2, 2], [2, 9, 3]])` returns [2, 3]
• `in_every([])` returns []
• `in_every([[5, 1, 5]])` returns [1, 5]

*RD-08  First repeat*  (tags: sets, loops; time bar 8 min; 15 graded cases)
Write `first_repeat(items)`. Read the list left to right and return the first item you reach that has already appeared earlier in the list. Return None when no item repeats. Items are strings or whole numbers.
• `first_repeat([1, 2, 3, 2, 1])` returns 2
• `first_repeat(['a', 'b'])` returns None
• `first_repeat([])` returns None

*RD-09  Dedupe names*  (tags: sets, strings, lists; time bar 10 min; 10 graded cases)
Write `dedupe_names(names)`. Strip whitespace from both ends of each name and skip names that end up empty. Two names are the same when they are equal after lowercasing. Return a list of the stripped names in their original order, keeping only the first appearance of each name, in the form it had that first time.
• `dedupe_names([' Ann', 'ann ', 'Bo', 'ANN', 'bo'])` returns ['Ann', 'Bo']
• `dedupe_names(['  ', ''])` returns []

*RD-10  Mutual follows*  (tags: sets, dicts, sorting; time bar 12 min; 14 graded cases)
Write `mutual_follows(follows)`. `follows` is a dict of user name to the list of names that user follows. A list can hold the same name more than once, and a followed name need not be a key. Return every pair of two different users who each follow the other, as a two-item list with the names in plain string order. Return each pair once, and return the pairs in sorted order. A user who follows themself makes no pair.
• `mutual_follows({'ann': ['bo', 'cy'], 'bo': ['ann'], 'cy': []})` returns [['ann', 'bo']]
• `mutual_follows({'ann': ['ann']})` returns []
