"""Session 8 - Challenges (solutions).
Running this file checks every challenge."""

# ---- Challenge 1: Squares of odd numbers ----
# Write `odd_squares(limit)` that returns a list of the squares of the odd numbers from 1 up to `limit` (inclusive). Use a list comprehension with an `if` condition.
def odd_squares(limit):
    return [n * n for n in range(1, limit + 1) if n % 2 == 1]

assert odd_squares(5) == [1, 9, 25]
assert odd_squares(0) == []
print("Challenge 1 passed")

# ---- Challenge 2: Vowel counter with a dictionary comprehension ----
# Write `vowel_counts(text)` that returns a dictionary with each vowel `a e i o u` as a key and how many times it appears in `text` (ignore case). Vowels that do not appear must still be listed with 0. Use a dictionary comprehension and `str.count`.
def vowel_counts(text):
    lowered = text.lower()
    return {v: lowered.count(v) for v in "aeiou"}

assert vowel_counts("Banana") == {"a": 3, "e": 0, "i": 0, "o": 0, "u": 0}
assert vowel_counts("Education") == {"a": 1, "e": 1, "i": 1, "o": 1, "u": 1}
print("Challenge 2 passed")

# ---- Challenge 3: Rank students with a lambda key ----
# `students` is a list of (name, score) tuples. Write `rank_students(students)` that returns the list sorted by score from highest to lowest. Students with the same score are sorted by name, A to Z. Use `sorted` with a `lambda` key.
def rank_students(students):
    return sorted(students, key=lambda s: (-s[1], s[0]))

assert rank_students([("Asha", 82), ("Ravi", 91), ("Meera", 82)]) == [("Ravi", 91), ("Asha", 82), ("Meera", 82)]
assert rank_students([]) == []
print("Challenge 3 passed")

# ---- Challenge 4: Clean a list of emails ----
# Write `clean_emails(emails)` that: keeps only the entries that contain `@` with a `.` somewhere after the `@`; converts them to lower case; removes duplicates; and returns them sorted A to Z. Use `filter`, `map`, `set` and `sorted`.
def clean_emails(emails):
    valid = filter(lambda e: "@" in e and "." in e.split("@")[1], emails)
    lowered = map(str.lower, valid)
    return sorted(set(lowered))

assert clean_emails(["A@x.com", "bad", "a@x.com", "B@Y.org"]) == ["a@x.com", "b@y.org"]
assert clean_emails(["nodomain@", "none"]) == []
print("Challenge 4 passed")

# ---- Challenge 5: Transpose a matrix with a nested comprehension ----
# A matrix is a list of rows (lists of equal length). Write `transpose(matrix)` that returns the matrix with rows and columns swapped. Use a nested list comprehension: the outer loop goes over the column index, the inner loop over the rows.
def transpose(matrix):
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]

assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transpose([[7]]) == [[7]]
print("Challenge 5 passed")

# ---- Challenge 6: Longest words first ----
# Write `longest_first(words)` that returns the words sorted by length, longest first. Words with the same length are sorted A to Z. Use `sorted` with a `lambda` key that returns a tuple.
def longest_first(words):
    return sorted(words, key=lambda w: (-len(w), w))

assert longest_first(["cat", "apple", "be", "dog"]) == ["apple", "cat", "dog", "be"]
assert longest_first([]) == []
print("Challenge 6 passed")
