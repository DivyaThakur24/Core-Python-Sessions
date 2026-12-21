# Session 5 | Part A: Indexing
# Speaker: Divya Thakur

# A1. Read items by index
# Use `[1]` for the item at index 1 and `[-1]` for the last item.
#
# Expected: `second` is `"b"` and `last` is `"d"`.

items = ["a", "b", "c", "d"]

second = None   # TODO: the item at index 1
last = None     # TODO: the last item, using -1

if second == "b" and last == "d":
    print("Correct")
else:
    print("Try again")

# A2. Change an item by index
# Replace the item at index 1 with `"x"`.
#
# Expected: `items` becomes `["a", "x", "c"]`.

items = ["a", "b", "c"]

# TODO: replace the item at index 1 with "x"

if items == ["a", "x", "c"]:
    print("Correct")
else:
    print("Try again")
