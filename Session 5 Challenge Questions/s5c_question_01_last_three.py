# Session 5 | Challenge Question 1: Last three items with slicing
# Speaker: Divya Thakur
#
# Write `last_three(items)` that returns the last three items as a new list. Use a negative slice.
#
# Example: `last_three([1, 2, 3, 4, 5])` gives `[3, 4, 5]`. A list with fewer than three items returns the whole list.

def last_three(items):
    # TODO
    pass

assert last_three([1, 2, 3, 4, 5]) == [3, 4, 5]
assert last_three([1, 2]) == [1, 2]
assert last_three([]) == []
print("All tests passed")
