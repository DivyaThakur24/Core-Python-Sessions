"""Session 8: Comprehensions, lambda, map, filter and sorted.
Solutions: running this file checks every task.
"""

# ---- What is a list comprehension? ----
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)

print([n * n for n in range(1, 6)])

# ---- Filtering with if ----
numbers = [3, 8, 1, 6, 9, 4]
evens = [n for n in numbers if n % 2 == 0]
print(evens)
print([n for n in numbers if n > 5])

# Try it: Write multiples_of_3(limit) that returns the multiples of 3 from 3 up to limit, using a comprehension.
def multiples_of_3(limit):
    return [n for n in range(1, limit + 1) if n % 3 == 0]

assert multiples_of_3(10) == [3, 6, 9]
assert multiples_of_3(2) == []
print("Try it passed")

# ---- Choosing a value with if-else ----
marks = [35, 72, 48, 91]
result = ["Pass" if m >= 50 else "Fail" for m in marks]
print(result)

# ---- Nested comprehensions ----
pairs = [(x, y) for x in range(1, 3) for y in "ab"]
print(pairs)
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [v for row in matrix for v in row]
print(flat)

# ---- Dictionary and set comprehensions ----
words = ["python", "is", "fun", "is"]
lengths = {w: len(w) for w in words}
print(lengths)
unique_lengths = {len(w) for w in words}
print(unique_lengths)

# ---- Lambda: small unnamed functions ----
square = lambda x: x * x
print(square(7))
add = lambda a, b: a + b
print(add(3, 4))
print((lambda name: "Hello, " + name)("Asha"))

# Try it: Write cube as a lambda so that cube(3) returns 27.
cube = lambda x: x ** 3

assert cube(3) == 27
assert cube(-2) == -8
print("Try it passed")

# ---- Lambda as a sort key ----
students = [("Asha", 82), ("Ravi", 75), ("Meera", 91)]
by_score = sorted(students, key=lambda s: s[1])
print(by_score)

# ---- map(): transform every item ----
prices = [100, 250, 80]
with_tax = list(map(lambda p: round(p * 1.18, 2), prices))
print(with_tax)
print(list(map(str, [1, 2, 3])))

# ---- filter(): keep matching items ----
ages = [12, 17, 25, 9, 40]
adults = list(filter(lambda a: a >= 18, ages))
print(adults)
print(list(filter(None, [0, 1, "", "hi", None])))

# ---- sorted(): new sorted list ----
words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words))
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))
print(words)

# Try it: Write sort_by_length(words) that returns the words sorted shortest first, using sorted with key=len.
def sort_by_length(words):
    return sorted(words, key=len)

assert sort_by_length(["ccc", "a", "bb"]) == ["a", "bb", "ccc"]
print("Try it passed")

# ---- Combining map, filter and sorted ----
orders = [("Asha", 450), ("Ravi", 1200), ("Meera", 80), ("Kiran", 900)]
big = filter(lambda o: o[1] >= 500, orders)
names = map(lambda o: o[0].upper(), big)
print(sorted(names))
print(sorted(o[0].upper() for o in orders if o[1] >= 500))

# ---- Activity 1: Marks to grades ----
# Write grades(marks) that returns a list of letter grades using ONE list comprehension with a conditional expression: A for 90+, B for 75+, C for 50+, otherwise F.
def grades(marks):
    return ["A" if m >= 90 else "B" if m >= 75 else "C" if m >= 50 else "F" for m in marks]

assert grades([95, 80, 40]) == ["A", "B", "F"]
assert grades([]) == []
print("Activity 1 passed")

# ---- Activity 2: Names starting with a letter ----
# Write names_starting_with(contacts, letter) that returns a sorted list of the names (dictionary keys) starting with the letter. Ignore case. Use a comprehension inside sorted().
def names_starting_with(contacts, letter):
    return sorted(name for name in contacts if name.lower().startswith(letter.lower()))

book = {"Asha": "9876543210", "ravi": "9123456780", "Anil": "9000000001"}
assert names_starting_with(book, "a") == ["Anil", "Asha"]
assert names_starting_with(book, "R") == ["ravi"]
assert names_starting_with(book, "z") == []
print("Activity 2 passed")

# ---- Activity 3: Discounted prices with map and lambda ----
# Write discounted(prices, percent) that returns a list of prices after the discount, rounded to 2 decimal places. Use map with a lambda.
def discounted(prices, percent):
    return list(map(lambda p: round(p * (1 - percent / 100), 2), prices))

assert discounted([100, 200], 10) == [90.0, 180.0]
assert discounted([], 5) == []
print("Activity 3 passed")

# ---- Challenge (optional) ----
# Write word_lengths(text) that returns a dictionary mapping each word to its length.
def word_lengths(text):
    return {w: len(w) for w in text.split()}

assert word_lengths("a bb ccc") == {"a": 1, "bb": 2, "ccc": 3}
print("Challenge passed")
