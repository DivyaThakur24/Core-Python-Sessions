"""Session 6: Dictionaries and Sets - full solutions (Core Python | Session 6)."""

# # Session 6: Dictionaries and Sets
# Core Python | Session 6
#
# **Learning outcomes**
# 1. Use dictionaries: store, read, update and delete values by key.
# 2. Count with dictionaries and loop over keys, values and items.
# 3. Use sets: remove duplicates and compare groups of items.
# 4. Build two programs: a word counter and a phone book.
#
# **Solutions notebook.** Each task shows the expected output in a comment.

# ## Part A: Dictionaries (slides 3–7)

# ### D1. Create and read a dictionary

student = {"name": "Asha", "age": 21, "city": "Jaipur"}

print(student["name"])   # Asha
print(student["city"])   # Jaipur

# ### D2. Safe reads with `get()`

print(student.get("email", "not provided"))   # not provided
print(student.get("phone"))                   # None

try:
    print(student["email"])
except KeyError as err:
    print("KeyError:", err)                   # KeyError: 'email'

# ### D3. Add and update

student["age"] = 22                       # update
student["email"] = "asha@example.com"     # add

# ### D4. Delete with `del` and `pop()`

del student["city"]
removed = student.pop("email")
print(removed)     # asha@example.com
print(student)     # {'name': 'Asha', 'age': 22}

# ### D5. Check whether a key exists

print("age" in student)     # True
print("city" in student)    # False

# ### D6. Loop over `items()`

for key, value in student.items():
    print(key, "->", value)
# name -> Asha
# age -> 22

# ### D7. Loop over `keys()` and `values()`

scores = {"Asha": 88, "Ravi": 74, "Meera": 95}

print(list(scores.keys()))              # ['Asha', 'Ravi', 'Meera']

total = sum(scores.values())
average = total / len(scores)
print("Total:", total)                  # Total: 257
print("Average:", round(average, 2))    # Average: 85.67

# ### D8. Count with a dictionary

fruits = ["apple", "banana", "apple", "mango", "banana", "apple"]
counts = {}

for fruit in fruits:
    counts[fruit] = counts.get(fruit, 0) + 1

print(counts)   # {'apple': 3, 'banana': 2, 'mango': 1}

# ### D9. Add many entries with `update()`

scores = {"Asha": 88, "Ravi": 74, "Meera": 95}
scores.update({"Kabir": 81, "Asha": 90})

print(scores)   # {'Asha': 90, 'Ravi': 74, 'Meera': 95, 'Kabir': 81}

# ### D10. Group values in lists

students = [("Asha", "Jaipur"), ("Ravi", "Delhi"), ("Meera", "Jaipur"), ("Kabir", "Pune")]
by_city = {}

for name, city in students:
    by_city[city] = by_city.get(city, []) + [name]

print(by_city)   # {'Jaipur': ['Asha', 'Meera'], 'Delhi': ['Ravi'], 'Pune': ['Kabir']}

# ## Part B: Sets (slides 8–10)

# ### S1. Create a set and remove duplicates

colors = {"red", "green", "red", "blue"}
print(colors)        # order may differ on each run
print(len(colors))   # 3

# ### S2. Empty set vs empty dict

empty = set()
print(type(set()))   # <class 'set'>
print(type({}))      # <class 'dict'>

# ### S3. Build a set from a list

unique_ids = set([101, 102, 101, 103])
print(unique_ids, len(unique_ids))   # {101, 102, 103} 3

# ### S4. Add and remove items

s = {1, 2, 3}
s.add(4)
s.add(2)       # already present: no effect
s.remove(1)

print(s)       # {2, 3, 4}

# ### S5. `remove()` vs `discard()`

s = {2, 3, 4}
s.discard(99)  # no error even though 99 is missing

try:
    s.remove(99)
except KeyError:
    print("remove(99) raised KeyError")

# ### S6. Union

a = {1, 2, 3, 4}
b = {3, 4, 5}

print(a | b)            # {1, 2, 3, 4, 5}
print(a.union(b))       # {1, 2, 3, 4, 5}

# ### S7. Intersection

a = {1, 2, 3, 4}
b = {3, 4, 5}

print(a & b)                   # {3, 4}
print(a.intersection(b))       # {3, 4}

# ### S8. Difference

a = {1, 2, 3, 4}
b = {3, 4, 5}

print(a - b)              # {1, 2}
print(a.difference(b))    # {1, 2}
print(b - a)              # {5}

# ### S9. Membership test

a = {1, 2, 3, 4}
print(3 in a)   # True
print(9 in a)   # False

# ### S10. Subsets

a = {1, 2, 3, 4}
print({3, 4}.issubset(a))   # True
print({1, 5}.issubset(a))   # False

# ## Part C: Hands-on 1, Word counter (slides 12–13)

text = "Python is fun, and python is easy to learn. Python is great for code! Make fast, make cool, and shine everywhere."

# Step 1: Normalize -- lowercase and keep only letters and spaces
clean = "".join(ch for ch in text.lower() if ch.isalpha() or ch == " ")

# Step 2: Split into words
words = clean.split()

# Step 3: Count with a dictionary
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

# Step 4: Unique words with a set
unique = set(words)

# Step 5: Top 3 as (count, word) pairs, most frequent first
pairs = sorted([(c, w) for w, c in counts.items()], reverse=True)
top3 = pairs[:3]

print("Total words:", len(words))
print("Unique words:", len(unique))
print("Top 3:", top3)

# ## Part D: Hands-on 2, Phone book (slides 14–15)

book = {"Asha": "9876543210", "Ravi": "9123456780"}

# Add: check the name is new and the number has 10 digits
name = "Meera"
number = "9001122334"
if name not in book and len(number) == 10 and number.isdigit():
    book[name] = number
    print("Added", name)

# Add a duplicate name: refused
name = "Asha"
if name in book:
    print("Already exists:", name)

# Search: get() returns None for a missing name
print(book.get("Meera"))      # 9001122334
print(book.get("Nobody"))     # None

# Update: only if the name is already in the book
if "Ravi" in book:
    book["Ravi"] = "9000000000"

# Delete: pop() removes the entry
if "Asha" in book:
    book.pop("Asha")
    print("Deleted Asha")

# List all in alphabetical order
for name in sorted(book):
    print(name, book[name])

# ## Part E: Common mistakes (slide 16)

# Mistake 1: {} is a dict, not a set
s = {}
print(type(s))          # <class 'dict'>
s = set()               # fix
print(type(s))          # <class 'set'>

# Mistake 2: reading a missing key with []
d = {"city": "Jaipur"}
try:
    print(d["zip"])
except KeyError:
    print("No zip, using get():", d.get("zip"))   # None

# Mistake 3: a list cannot be a key
try:
    {[1, 2]}
except TypeError as err:
    print("TypeError:", err)
print({(1, 2)})         # fix: a tuple is hashable

# Mistake 4: deleting while looping over the same dict
nums = {"a": 1, "b": 2, "c": 3}
for k in list(nums):    # loop over a copy of the keys
    if nums[k] % 2:
        del nums[k]
print(nums)             # {'b': 2}

# ## Recap
# - Dictionaries map keys to values. Use `get()` for safe reads.
# - Count with `counts.get(item, 0) + 1`.
# - Sets keep unique items and support union, intersection and difference.
#
# **Discuss, with answers:**
# - Playlist: a **list**, because order matters and duplicates may be wanted.
# - Student-ID lookup: a **dictionary**, because you find a record by its key.
# - Unique email addresses: a **set**, because duplicates are removed automatically.
