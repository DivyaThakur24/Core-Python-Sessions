# Session 5 | Challenge Question 2: Reverse a copy, not the original
# Speaker: Divya Thakur
#
# Write `reversed_copy(items)` that returns a new list with the items in reverse order. The original list must not change.
#
# Example: `reversed_copy([1, 2, 3])` gives `[3, 2, 1]`, and the list `[1, 2, 3]` is still `[1, 2, 3]` afterwards.

def reversed_copy(items):
    # TODO
    pass

a = [1, 2, 3]
assert reversed_copy(a) == [3, 2, 1]
assert a == [1, 2, 3]
assert reversed_copy([]) == []
print("All tests passed")
