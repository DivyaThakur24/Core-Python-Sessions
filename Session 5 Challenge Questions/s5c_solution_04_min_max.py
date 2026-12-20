# Session 5 | Challenge Solution 4: Smallest and largest with a tuple result
# Speaker: Divya Thakur

def min_max(values):
    low = values[0]
    high = values[0]
    for v in values[1:]:
        if v < low:
            low = v
        if v > high:
            high = v
    return (low, high)

# Why: The function returns a tuple, which is a fixed pair of results. Each value is compared with the current `low` and `high` as the loop goes through the list.

assert min_max([4, 9, 1, 7]) == (1, 9)
assert min_max([5]) == (5, 5)
assert min_max([-2, -8, 0]) == (-8, 0)
print("All tests passed")
