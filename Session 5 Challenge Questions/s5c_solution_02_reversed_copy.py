# Session 5 | Challenge Solution 2: Reverse a copy, not the original
# Speaker: Divya Thakur

def reversed_copy(items):
    return items[::-1]

# Why: A slice with step -1 builds a new reversed list. Calling `items.reverse()` would change the original list instead, which is not allowed here.

a = [1, 2, 3]
assert reversed_copy(a) == [3, 2, 1]
assert a == [1, 2, 3]
assert reversed_copy([]) == []
print("All tests passed")
