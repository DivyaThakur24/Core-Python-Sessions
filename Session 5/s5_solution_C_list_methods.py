# Session 5 | Solution Part C: List methods
# Speaker: Divya Thakur

# C1 solution: Clean and sort names
names = [" ravi", "Asha", "ravi "]
clean = []

for name in names:
    fixed = name.strip().title()
    if fixed not in clean:
        clean.append(fixed)
clean.sort()

if clean == ["Asha", "Ravi"]:
    print("Correct")
else:
    print("Try again")
# Why: `sort()` changes the list in place and returns `None`, so it is called on its own line.

# C2 solution: Count and find an item
items = ["milk", "eggs", "milk"]
item = "milk"

status = (items.count(item), items.index(item))

if status == (2, 0):
    print("Correct")
else:
    print("Try again")
# Why: `count()` counts matches and `index()` returns the position of the first match.

# C3 solution: Sorted copy
nums = [3, 1, 2]

copy = nums[:]
copy.sort()

if copy == [1, 2, 3] and nums == [3, 1, 2]:
    print("Correct")
else:
    print("Try again")
# Why: `sort()` changes the list it is called on. Copying with `[:]` first keeps the original in its order.
