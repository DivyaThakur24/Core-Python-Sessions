# Session 5 | Part B: Slicing
# Speaker: Divya Thakur

# B1. Everything except the first and last
# Use slicing to keep everything except the first and last item.
#
# Expected: `middle` is `[2, 3]`.

items = [1, 2, 3, 4]

middle = None   # TODO: slice from index 1 up to the last item

if middle == [2, 3]:
    print("Correct")
else:
    print("Try again")

# B2. Every second item
# Use a slice with a step of 2 to take every second item, starting from the first.
#
# Expected: `every` is `[1, 3, 5]`.

items = [1, 2, 3, 4, 5]

every = None    # TODO: slice with a step of 2

if every == [1, 3, 5]:
    print("Correct")
else:
    print("Try again")

# B3. Reversed copy
# Make a new reversed list. The original list must not change.
#
# Expected: `reversed_items` is `[3, 2, 1]` and `items` is still `[1, 2, 3]`.

items = [1, 2, 3]

reversed_items = None   # TODO: a reversed slice of items

if reversed_items == [3, 2, 1] and items == [1, 2, 3]:
    print("Correct")
else:
    print("Try again")
