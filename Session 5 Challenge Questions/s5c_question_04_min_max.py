# Session 5 | Challenge Question 4: Smallest and largest with a tuple result
# Speaker: Divya Thakur
#
# Write `min_max(values)` that returns a tuple `(smallest, largest)`. Do not use the built-in `min()` or `max()`. Start with the first value and compare each remaining value with `values[1:]`.
#
# Example: `min_max([4, 9, 1, 7])` gives `(1, 9)`.

def min_max(values):
    # TODO
    pass

assert min_max([4, 9, 1, 7]) == (1, 9)
assert min_max([5]) == (5, 5)
assert min_max([-2, -8, 0]) == (-8, 0)
print("All tests passed")
