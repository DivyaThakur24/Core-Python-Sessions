# Session 5 | Solution Part A: Indexing
# Speaker: Divya Thakur

# A1 solution: Read items by index
items = ["a", "b", "c", "d"]

second = items[1]
last = items[-1]

if second == "b" and last == "d":
    print("Correct")
else:
    print("Try again")
# Why: Indexes start at 0, so `items[1]` is the second item. `items[-1]` always gives the last item.

# A2 solution: Change an item by index
items = ["a", "b", "c"]

items[1] = "x"

if items == ["a", "x", "c"]:
    print("Correct")
else:
    print("Try again")
# Why: Assigning to an index replaces the item at that position. The list keeps the same length.
