# Session 5 | Solution Part B: Slicing
# Speaker: Divya Thakur

def middle(items):
    return items[1:-1]

# Why: `items[1:-1]` starts at index 1 and stops before the last item. The stop value is excluded, just as in `range()`. Slicing returns a new list.

assert middle([1, 2, 3, 4]) == [2, 3]
assert middle([1, 2]) == []
assert middle([]) == []
print("All tests passed")
