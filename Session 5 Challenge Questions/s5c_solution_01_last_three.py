# Session 5 | Challenge Solution 1: Last three items with slicing
# Speaker: Divya Thakur

def last_three(items):
    return items[-3:]

# Why: `items[-3:]` starts three places from the end and runs to the end. On a shorter list, the slice simply returns everything.

assert last_three([1, 2, 3, 4, 5]) == [3, 4, 5]
assert last_three([1, 2]) == [1, 2]
assert last_three([]) == []
print("All tests passed")
