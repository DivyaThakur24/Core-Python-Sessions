# Session 5 | Challenge Question 5: Find every position of a value
# Speaker: Divya Thakur
#
# Write `find_positions(items, target)` that returns a list of every index where `target` appears. If it never appears, return `[]`. Use `range(len(items))` and indexing.
#
# Example: `find_positions(["a", "b", "a"], "a")` gives `[0, 2]`.

def find_positions(items, target):
    # TODO
    pass

assert find_positions(["a", "b", "a"], "a") == [0, 2]
assert find_positions([1, 2], 5) == []
assert find_positions([7, 7, 7], 7) == [0, 1, 2]
print("All tests passed")
