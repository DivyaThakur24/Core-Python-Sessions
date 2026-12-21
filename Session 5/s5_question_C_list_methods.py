# Session 5 | Part C: List methods
# Speaker: Divya Thakur

# C1. Clean and sort names
# Loop through `names`. For each name, use `strip()` and `title()`, then add it to `clean` with `append()` only if it is not already there (`not in`). Finally, call `sort()` on `clean`.
#
# Expected: `clean` is `["Asha", "Ravi"]`.

names = [" ravi", "Asha", "ravi "]
clean = []

# TODO: loop through names, clean each one, add new names only, then sort

if clean == ["Asha", "Ravi"]:
    print("Correct")
else:
    print("Try again")

# C2. Count and find an item
# Use `count()` and `index()` to make a tuple `(count, position)` for `item`.
#
# Expected: `status` is `(2, 0)`.

items = ["milk", "eggs", "milk"]
item = "milk"

status = None   # TODO: (how many times item appears, its first position)

if status == (2, 0):
    print("Correct")
else:
    print("Try again")

# C3. Sorted copy
# Copy `nums` with `[:]`, then sort the copy. The original list must not change.
#
# Expected: `copy` is `[1, 2, 3]` and `nums` is still `[3, 1, 2]`.

nums = [3, 1, 2]

copy = None   # TODO: copy nums with [:], then call sort() on the copy

if copy == [1, 2, 3] and nums == [3, 1, 2]:
    print("Correct")
else:
    print("Try again")
