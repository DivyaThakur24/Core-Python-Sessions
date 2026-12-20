# Session 5 | Solution Part A: Indexing
# Speaker: Divya Thakur

def second_and_last(items):
    return (items[1], items[-1])

# Why: Indexes start at 0, so `items[1]` is the second item. `items[-1]` counts from the end, so it is always the last item.

assert second_and_last(["a", "b", "c", "d"]) == ("b", "d")
assert second_and_last(["x", "y"]) == ("y", "y")
print("All tests passed")
