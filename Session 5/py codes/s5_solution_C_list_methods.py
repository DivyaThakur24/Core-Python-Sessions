# Session 5 | Solution Part C: List methods
# Speaker: Divya Thakur

def clean_names(names):
    result = []
    for name in names:
        clean = name.strip().title()
        if clean not in result:
            result.append(clean)
    result.sort()
    return result

# Why: `append()` adds a name to the list, `in` checks whether it is already there, and `sort()` sorts the list in place, so it returns `None` and must be called on its own.

assert clean_names([" ravi", "Asha", "ravi "]) == ["Asha", "Ravi"]
assert clean_names([]) == []
assert clean_names(["meera", "DEV"]) == ["Dev", "Meera"]
print("All tests passed")
