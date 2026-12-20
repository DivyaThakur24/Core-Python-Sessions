# Session 5 | Challenge Solution 3: Remove duplicates, keep order
# Speaker: Divya Thakur

def unique_in_order(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result

# Why: `in` checks whether a value is already in `result`. Appending only new values keeps the first occurrence in its original position.

assert unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]
assert unique_in_order(["b", "a", "b"]) == ["b", "a"]
assert unique_in_order([]) == []
print("All tests passed")
