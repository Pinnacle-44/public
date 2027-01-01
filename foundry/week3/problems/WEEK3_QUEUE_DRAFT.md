*WEEK 3 DRAFT, session 1 of 7: strings mastery, part 1* (3 problems, 28 min of time bars)

*W3-01  Shift cipher*  (tags: strings, loops; time bar 10 min; 12 graded cases)
Write `caesar(text, k)`. Return `text` with every letter a to z and A to Z moved `k` places along the alphabet, wrapping round from z back to a. Lowercase stays lowercase and uppercase stays uppercase. Every other character is left as it is. `k` is any whole number and can be negative or larger than 26.
• `caesar('abc xyz', 3)` returns 'def abc'
• `caesar('Hello, World!', -1)` returns 'Gdkkn, Vnqkc!'

*W3-02  Headline case*  (tags: strings, lists; time bar 10 min; 14 graded cases)
Write `headline(text)`. Split the text on whitespace and join the words back with one space. Each word is lowercased and then its first character is uppercased, except these small words, which stay fully lowercase: a, an, the, of, and, in, on. The first word of the result always gets its first character uppercased, small word or not.
• `headline('the lord OF the rings')` returns 'The Lord of the Rings'
• `headline('  a tale  of two cities ')` returns 'A Tale of Two Cities'
• `headline('')` returns ''

*W3-03  Longest common prefix*  (tags: strings, loops; time bar 8 min; 16 graded cases)
Write `common_prefix(words)`. `words` is a list of strings. Return the longest string that every word starts with. Case matters. Return an empty string when the words share no start, and for an empty list.
• `common_prefix(['flower', 'flow', 'flight'])` returns 'fl'
• `common_prefix(['dog', 'car'])` returns ''
• `common_prefix(['solo'])` returns 'solo'
• `common_prefix([])` returns ''

*WEEK 3 DRAFT, session 2 of 7: strings mastery, part 2* (3 problems, 32 min of time bars)

*W3-04  Expand counted letters*  (tags: strings, loops, errors; time bar 12 min; 16 graded cases)
Write `expand(code)`. `code` is a run of pairs, each pair being one letter (a to z or A to Z) followed by a count written as one or more digits. Return the string with each letter repeated count times, in order. A count can have several digits and can be 0, which adds nothing. An empty `code` returns an empty string. Raise ValueError when `code` does not fit that shape: a letter with no count after it, a count with no letter before it, or any other character.
• `expand('a3b1c2')` returns 'aaabcc'
• `expand('x10')` returns 'xxxxxxxxxx'
• `expand('a0b2')` returns 'bb'
• `expand('ab2')` raises ValueError
• `expand('')` returns ''

*W3-05  Wrap words into lines*  (tags: strings, lists, loops; time bar 12 min; 13 graded cases)
Write `wrap(text, width)`. Split the text on whitespace into words and pack them into lines, in order. Words on one line are joined by one space. Put each word on the current line if the line would still be at most `width` characters long; otherwise start a new line with it. A word longer than `width` sits on a line of its own, uncut. Return the list of lines; no line is empty. `width` is a whole number, 1 or more.
• `wrap('the quick brown fox', 10)` returns ['the quick', 'brown fox']
• `wrap('a bb ccc', 1)` returns ['a', 'bb', 'ccc']
• `wrap('', 5)` returns []

*W3-06  Snake case to camel case*  (tags: strings, lists; time bar 8 min; 17 graded cases)
Write `snake_to_camel(name)`. Split `name` at underscores and drop the empty pieces (from leading, trailing or doubled underscores). The first piece is lowercased. Every later piece is lowercased and then has its first character uppercased. Return the pieces joined with nothing between them. Return an empty string when no piece is left.
• `snake_to_camel('user_first_name')` returns 'userFirstName'
• `snake_to_camel('__init__')` returns 'init'
• `snake_to_camel('HTTP_status_CODE')` returns 'httpStatusCode'
• `snake_to_camel('')` returns ''

*WEEK 3 DRAFT, session 3 of 7: lists mastery* (3 problems, 24 min of time bars)

*W3-07  Running maximum*  (tags: lists, loops; time bar 6 min; 13 graded cases)
Write `running_max(nums)`. `nums` is a list of whole numbers. Return a new list of the same length where the item at each position is the largest number seen from the start of `nums` up to and including that position.
• `running_max([3, 1, 4, 1, 5])` returns [3, 3, 4, 4, 5]
• `running_max([])` returns []

*W3-08  Interleave two lists*  (tags: lists, loops; time bar 8 min; 10 graded cases)
Write `interleave(a, b)`. Return a new list that takes items in turn: the first of `a`, the first of `b`, the second of `a`, the second of `b`, and so on. When one list runs out, the rest of the other follows in order. Neither argument is changed.
• `interleave([1, 2, 3], ['a', 'b'])` returns [1, 'a', 2, 'b', 3]
• `interleave([], [9])` returns [9]

*W3-09  Split a list at a marker*  (tags: lists, loops; time bar 10 min; 12 graded cases)
Write `split_on(items, sep)`. Cut the list into pieces at every item equal to `sep`, the way a string is cut at a separator: the marker items are dropped, and the pieces are returned as a list of lists in order. Two markers side by side, or a marker at either end, give an empty piece there. A list with no marker comes back as one piece, so an empty list returns a list holding one empty list.
• `split_on([1, 0, 2, 3, 0, 4], 0)` returns [[1], [2, 3], [4]]
• `split_on([0, 5, 0], 0)` returns [[], [5], []]
• `split_on([], 0)` returns [[]]

*WEEK 3 DRAFT, session 4 of 7: loops in depth* (3 problems, 26 min of time bars)

*W3-10  Steps to one*  (tags: loops, errors; time bar 6 min; 14 graded cases)
Write `steps_to_one(n)`. `n` is a whole number. Repeat this step until the number is 1: if it is even, halve it; if it is odd, multiply it by 3 and add 1. Return how many steps were taken (0 when `n` is already 1). Raise ValueError when `n` is less than 1.
• `steps_to_one(6)` returns 8
• `steps_to_one(1)` returns 0
• `steps_to_one(0)` raises ValueError

*W3-11  Triangle rows*  (tags: loops, lists; time bar 10 min; 10 graded cases)
Write `pascal_rows(n)`. Return the first `n` rows of this triangle as a list of lists. Row 1 is [1]. Each later row is one item longer than the row above it, starts and ends with 1, and every item in between is the sum of the two items above it (the one at the same position in the row above and the one just before that). `n` is a whole number, 0 or more.
• `pascal_rows(4)` returns [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
• `pascal_rows(0)` returns []

*W3-12  Primes up to n*  (tags: loops, lists; time bar 10 min; 14 graded cases)
Write `primes_up_to(n)`. Return the list, in rising order, of every prime number from 2 up to and including `n`. A prime is a whole number above 1 that only 1 and itself divide evenly. Return an empty list when `n` is below 2. The grader caps each case at 5 seconds and `n` goes up to 20000.
• `primes_up_to(10)` returns [2, 3, 5, 7]
• `primes_up_to(2)` returns [2]
• `primes_up_to(1)` returns []

*WEEK 3 DRAFT, session 5 of 7: two pointers, a first look* (3 problems, 28 min of time bars)

*W3-13  Palindrome, letters and digits only*  (tags: strings, loops; time bar 8 min; 17 graded cases)
Write `is_palindrome(text)`. Return True when the text reads the same forwards and backwards, counting only the letters a to z (in either case, and case does not matter) and the digits 0 to 9. Every other character is skipped. A text with nothing left to compare is a palindrome.
• `is_palindrome('A man, a plan, a canal: Panama')` returns True
• `is_palindrome('race a car')` returns False
• `is_palindrome('')` returns True
• `is_palindrome('?!')` returns True

*W3-14  Longest stretch within a limit*  (tags: lists, loops; time bar 10 min; 15 graded cases)
Write `longest_within(nums, limit)`. `nums` is a list of whole numbers, none below 0, and `limit` is a whole number, 0 or more. Return the length of the longest stretch of neighbouring items whose sum is at most `limit`. Return 0 when no single item fits, and for an empty list. The list can hold 200000 numbers and the grader caps each case at 5 seconds, so trying every start and every end is too slow.
• `longest_within([1, 2, 3, 4], 5)` returns 2
• `longest_within([5, 1, 1, 1, 9, 1], 3)` returns 3
• `longest_within([7], 3)` returns 0
• `longest_within([], 4)` returns 0

*W3-15  Common items of two sorted lists*  (tags: lists, loops; time bar 10 min; 15 graded cases)
Write `sorted_common(a, b)`. Both arguments are lists of whole numbers already in rising order, and each can hold repeats. Return a rising list of the numbers found in both. A number that appears more than once in both lists is returned as many times as the list with fewer copies of it has: 2 three times in one list and twice in the other gives two 2s.
• `sorted_common([1, 2, 2, 3], [2, 2, 2, 4])` returns [2, 2]
• `sorted_common([1, 3], [2, 4])` returns []
• `sorted_common([], [1])` returns []

*WEEK 3 DRAFT, session 6 of 7: API responses: extract* (3 problems, 32 min of time bars)

*W3-16  Active handles from a user list*  (tags: json, dicts, sets, sorting; time bar 8 min; 13 graded cases)
Write `active_handles(payload)`. `payload` is a dict already parsed from an API response. It may hold a "users" key with a list of user dicts. A user may have a "handle" (a string) and an "active" flag (True or False), plus other keys you can ignore. Return a sorted list, with no repeats, of the lowercased handles of the users whose "active" is True. Skip a user with no "active" key, no "handle" key or an empty handle. Return an empty list when there is no "users" key.
• `active_handles({'users': [{'handle': 'Bo', 'active': True}, {'handle': 'ann', 'active': False}, {'handle': 'Cy'}]})` returns ['bo']
• `active_handles({})` returns []

*W3-17  Follow the pages*  (tags: json, loops, dicts, errors; time bar 12 min; 15 graded cases)
Write `collect_items(pages, start)`. An API hands out its results a page at a time. `pages` is a dict of page token (a string) to page, and each page is a dict that may hold "items" (a list) and "next" (the token of the page after it, or None). Begin at the page whose token is `start` and keep following "next", collecting every item in order into one list, until a page has "next" of None or no "next" key. A page with no "items" key adds nothing. Raise ValueError when a token (including `start`) is not in `pages`, or when the walk comes back to a page it has already read.
• `collect_items({'p1': {'items': [1, 2], 'next': 'p2'}, 'p2': {'items': [3], 'next': None}}, 'p1')` returns [1, 2, 3]
• `collect_items({'p1': {'items': [1], 'next': 'p9'}}, 'p1')` raises ValueError
• `collect_items({'a': {'items': [], 'next': 'a'}}, 'a')` raises ValueError

*W3-18  Order totals from a response body*  (tags: json, dicts, errors; time bar 12 min; 14 graded cases)
Write `order_totals(body)`. `body` is the text of an API response. Parsed as JSON it should be an object with an "orders" key holding a list. Each order has an "id" (a string, unique) and may have "lines", a list of objects each with "qty" and "unit_cents" (whole numbers). Return a dict of order id to that order's total in cents (qty times unit_cents, summed over its lines). An order with no "lines" key or an empty list totals 0. Raise ValueError when the text is not valid JSON, when the top level is not an object, or when "orders" is missing or is not a list.
• `order_totals('{"orders": [{"id": "A1", "lines": [{"sku": "pen", "qty": 2, "unit_cents": 350}, {"sku": "ink", "qty": 1, "unit_cents": 99}]}, {"id": "B2", "lines": []}]}')` returns {'A1': 799, 'B2': 0}
• `order_totals('{"orders": 5}')` raises ValueError
• `order_totals('not json')` raises ValueError

*WEEK 3 DRAFT, session 7 of 7: API responses: transform* (3 problems, 34 min of time bars)

*W3-19  Daily highs per city*  (tags: json, dicts, strings; time bar 12 min; 10 graded cases)
Write `daily_highs(body)`. `body` is the text of an API response: a JSON list of readings. Each reading is an object with "city" (a string), "ts" (a time stamp shaped like "2026-11-30T14:00") and "temp_c" (a whole number, which can be negative). Return a dict of city to a dict of day to the highest "temp_c" read in that city on that day, where the day is the date part of "ts" (the 10 characters before the T). An empty list returns an empty dict.
• `daily_highs('[{"city": "Oslo", "ts": "2026-11-30T09:00", "temp_c": -2}, {"city": "Oslo", "ts": "2026-11-30T14:00", "temp_c": 1}, {"city": "Lima", "ts": "2026-12-01T12:00", "temp_c": 22}]')` returns {'Oslo': {'2026-11-30': 1}, 'Lima': {'2026-12-01': 22}}
• `daily_highs('[]')` returns {}

*W3-20  Index posts by tag*  (tags: json, dicts, sets, sorting; time bar 10 min; 12 graded cases)
Write `tag_index(posts)`. `posts` is a list of dicts already parsed from an API response. Each post has an "id" (a whole number, unique) and may have "tags", which is a list of strings or None. Return a dict of lowercased tag to the sorted list of ids of the posts carrying that tag. A post that lists the same tag twice (in any mix of case) is counted once for it. Posts with no "tags" key, with None, or with an empty list add nothing.
• `tag_index([{'id': 2, 'tags': ['Py', 'sql']}, {'id': 1, 'tags': ['py']}, {'id': 3}])` returns {'py': [1, 2], 'sql': [2]}
• `tag_index([])` returns {}

*W3-21  Roll up a batch response*  (tags: json, dicts, errors, sorting; time bar 12 min; 11 graded cases)
Write `status_rollup(body)`. `body` is the text of an API response: a JSON object with a "results" list. Each result has a "status". A result with status "ok" also has "ms" (a whole number). A result with status "error" may have a "code" (a string). Return a dict with exactly four keys: "ok" is the count of ok results; "error" is the count of error results; "slowest_ms" is the largest "ms" among the ok results, or None when there are none; "codes" is the sorted list, with no repeats, of the codes on the error results. Raise ValueError when a result has any other status or no "status" key.
• `status_rollup('{"results": [{"status": "ok", "ms": 12}, {"status": "error", "code": "E42"}, {"status": "ok", "ms": 40}, {"status": "error", "code": "E42"}]}')` returns {'ok': 2, 'error': 2, 'slowest_ms': 40, 'codes': ['E42']}
• `status_rollup('{"results": []}')` returns {'ok': 0, 'error': 0, 'slowest_ms': None, 'codes': []}
• `status_rollup('{"results": [{"status": "late"}]}')` raises ValueError
