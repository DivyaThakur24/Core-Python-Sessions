# Session 5 | Part C: List methods
# Speaker: Divya Thakur
#
# Write `clean_names(names)` that returns a sorted list of unique names. Each name must have its spaces removed from the ends and be written with a capital first letter. Use `strip()`, `title()`, `append()`, `in` and `sort()`.
#
# Example: `clean_names([" ravi", "Asha", "ravi "])` gives `["Asha", "Ravi"]`.

def clean_names(names):
    # TODO
    pass

assert clean_names([" ravi", "Asha", "ravi "]) == ["Asha", "Ravi"]
assert clean_names([]) == []
assert clean_names(["meera", "DEV"]) == ["Dev", "Meera"]
print("All tests passed")
