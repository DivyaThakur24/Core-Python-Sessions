# Session 5 | Solution Part D: Tuples
# Speaker: Divya Thakur

def make_record(name, qty, price):
    return (name, qty, price)

def line_total(record):
    name, qty, price = record
    return qty * price

def try_change_tuple():
    t = ("a", 1)
    try:
        t[0] = "b"
    except TypeError:
        return True
    return False

# Why: Tuples cannot be changed after they are created, so `t[0] = "b"` raises a `TypeError`. Unpacking (`name, qty, price = record`) gives each value its own name.

assert make_record("Tea", 2, 15.0) == ("Tea", 2, 15.0)
assert line_total(("Tea", 2, 15.0)) == 30.0
assert try_change_tuple() is True
print("All tests passed")
