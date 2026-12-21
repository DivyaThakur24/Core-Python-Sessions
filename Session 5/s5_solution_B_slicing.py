# Session 5 | Solution Part B: Slicing
# Speaker: Divya Thakur

# B1 solution: Everything except the first and last
items = [1, 2, 3, 4]

middle = items[1:-1]

if middle == [2, 3]:
    print("Correct")
else:
    print("Try again")
# Why: `items[1:-1]` starts at index 1 and stops before the last item. The stop value is excluded.

# B2 solution: Every second item
items = [1, 2, 3, 4, 5]

every = items[::2]

if every == [1, 3, 5]:
    print("Correct")
else:
    print("Try again")
# Why: The third number in a slice is the step. `items[::2]` takes the first item and then every second one.

# B3 solution: Reversed copy
items = [1, 2, 3]

reversed_items = items[::-1]

if reversed_items == [3, 2, 1] and items == [1, 2, 3]:
    print("Correct")
else:
    print("Try again")
# Why: A slice with a step of -1 builds a new reversed list and leaves the original alone.
