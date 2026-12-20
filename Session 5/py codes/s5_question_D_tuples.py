# Session 5 | Part D: Tuples
# Speaker: Divya Thakur
#
# Write three functions:
#
# 1. `make_record(name, qty, price)` returns a tuple `(name, qty, price)`.
# 2. `line_total(record)` unpacks the tuple and returns `qty * price`.
# 3. `try_change_tuple()` makes a tuple, tries to change its first item, and returns `True` if Python raises a `TypeError`, otherwise `False`.
#
# Example: `line_total(("Tea", 2, 15.0))` gives `30.0`.

def make_record(name, qty, price):
    # TODO
    pass

def line_total(record):
    # TODO
    pass

def try_change_tuple():
    # TODO
    pass

assert make_record("Tea", 2, 15.0) == ("Tea", 2, 15.0)
assert line_total(("Tea", 2, 15.0)) == 30.0
assert try_change_tuple() is True
print("All tests passed")
