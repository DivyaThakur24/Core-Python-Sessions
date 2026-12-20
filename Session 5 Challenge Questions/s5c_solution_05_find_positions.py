# Session 5 | Challenge Solution 5: Find every position of a value
# Speaker: Divya Thakur

def find_positions(items, target):
    positions = []
    for i in range(len(items)):
        if items[i] == target:
            positions.append(i)
    return positions

# Why: `range(len(items))` produces every valid index. Checking `items[i]` at each one and appending the matches gives all positions, not only the first, which is what `index()` would return.

assert find_positions(["a", "b", "a"], "a") == [0, 2]
assert find_positions([1, 2], 5) == []
assert find_positions([7, 7, 7], 7) == [0, 1, 2]
print("All tests passed")
