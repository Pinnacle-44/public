*RS-01  Initials*  (tags: strings, lists; time bar 8 min; 13 graded cases)
Write `initials(name)`. `name` is a string of words separated by one or more spaces, and it may have spaces at either end. Return one string made of the first character of each word, uppercased, in order, with nothing between them. Return an empty string when there are no words.
• `initials('ann lee')` returns 'AL'
• `initials('  mary   jo  shaw ')` returns 'MJS'
• `initials('')` returns ''

*RS-02  Mask all but the last four*  (tags: strings; time bar 8 min; 12 graded cases)
Write `mask_code(code)`. Return a string of the same length as `code` in which every character except the last four is replaced by `*`. A string of four characters or fewer comes back unchanged.
• `mask_code('secretword')` returns '******word'
• `mask_code('abcd')` returns 'abcd'
• `mask_code('')` returns ''

*RS-03  Replace one character*  (tags: strings, errors; time bar 10 min; 20 graded cases)
Write `set_char(text, i, ch)`. A string cannot be changed in place, so return a new string that equals `text` except that the character at position `i` is replaced by the one-character string `ch`. `i` works like a Python index: 0 is the first character and -1 is the last. If `text` has no position `i`, raise ValueError.
• `set_char('cat', 0, 'b')` returns 'bat'
• `set_char('cat', -1, 'p')` returns 'cap'
• `set_char('cat', 3, 'x')` raises ValueError

*RS-04  Clean a label*  (tags: strings; time bar 8 min; 13 graded cases)
Write `clean_label(raw)`. Return `raw` in lowercase, with whitespace removed from both ends and every run of whitespace between words replaced by a single underscore. Whitespace means spaces, tabs and line breaks. A string with no words gives an empty string.
• `clean_label('  Net Asset Value ')` returns 'net_asset_value'
• `clean_label('MAP')` returns 'map'
• `clean_label('   ')` returns ''

*RS-05  Join with and*  (tags: strings, lists; time bar 10 min; 14 graded cases)
Write `join_and(items)`. `items` is a list of strings. Return them as one string the way a sentence lists things: a comma and a space between items, except that the last two are joined by the word `and` with a space on each side. One item comes back as it is. An empty list gives an empty string.
• `join_and(['tea', 'milk', 'rice'])` returns 'tea, milk and rice'
• `join_and(['tea', 'milk'])` returns 'tea and milk'
• `join_and([])` returns ''

*RS-06  Middle of a list*  (tags: lists; time bar 8 min; 11 graded cases)
Write `middle(items)`. Return a new list holding the middle of `items`: the one middle item when the list has an odd number of items, the two middle items in order when it has an even number, and an empty list when `items` is empty.
• `middle([1, 2, 3])` returns [2]
• `middle([1, 2, 3, 4])` returns [2, 3]
• `middle([])` returns []

*RS-07  Flatten one level*  (tags: lists, loops; time bar 10 min; 12 graded cases)
Write `flatten_once(items)`. Each item of `items` is either a list or a single value (a string or a whole number). Return a new list in which each inner list is replaced by its own items, in order, and each single value stays as it is. Go one level only: a list inside an inner list stays a list. A string is a single value and stays whole.
• `flatten_once([[1, 2], 3, [4]])` returns [1, 2, 3, 4]
• `flatten_once(['ab', ['cd', 'ef']])` returns ['ab', 'cd', 'ef']
• `flatten_once([[1, [2, 3]], 4])` returns [1, [2, 3], 4]

*RS-08  Rotate left*  (tags: lists; time bar 10 min; 13 graded cases)
Write `rotate_left(items, k)`. `k` is a whole number, 0 or more. Return a new list holding the items of `items` moved `k` places to the left, where an item that leaves the front comes back in at the end. `k` can be larger than the length of the list. An empty list gives an empty list.
• `rotate_left([1, 2, 3, 4], 1)` returns [2, 3, 4, 1]
• `rotate_left([1, 2, 3], 3)` returns [1, 2, 3]
• `rotate_left([1, 2, 3], 4)` returns [2, 3, 1]

*RS-09  Cut a list into chunks*  (tags: lists, loops, errors; time bar 12 min; 12 graded cases)
Write `chunk(items, size)`. Return a list of lists that holds the items of `items` in order, `size` items to each inner list. When the items do not divide evenly, the last inner list is shorter. An empty list gives an empty list. If `size` is less than 1, raise ValueError.
• `chunk([1, 2, 3, 4, 5], 2)` returns [[1, 2], [3, 4], [5]]
• `chunk([1, 2, 3, 4], 2)` returns [[1, 2], [3, 4]]
• `chunk([1, 2], 0)` raises ValueError

*RS-10  Pluck one field*  (tags: lists, dicts; time bar 10 min; 12 graded cases)
Write `pluck(rows, key)`. `rows` is a list of dicts. Return a list of the values stored under `key`, one for each dict that has that key, in the order of `rows`. Skip a dict that does not have the key. A dict that has the key counts whatever the value is, including None, 0 and an empty string.
• `pluck([{'n': 'ann', 'age': 3}, {'n': 'bo'}, {'n': 'cy', 'age': 5}], 'age')` returns [3, 5]
• `pluck([{'a': None}, {'b': 1}], 'a')` returns [None]
• `pluck([], 'a')` returns []
