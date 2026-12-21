# Session 5 | Part D: Tuples
# Speaker: Divya Thakur

# D1. Unpack a record
# Unpack the record into `name`, `qty` and `price`, then work out `qty * price`.
#
# Expected: `total` is `30.0`.

record = ("Tea", 2, 15.0)
name, qty, price = record

total = None   # TODO: qty * price

if total == 30.0:
    print("Correct")
else:
    print("Try again")

# D2. Tuples cannot change
# Remove the `#` from the last line and run the cell. Python should show a `TypeError`, because tuples cannot be changed.

record = ("Tea", 2, 15.0)

# record[1] = 5


# D3. Swap a pair
# Unpack `pair` into `a` and `b`, then make the tuple `(b, a)`.
#
# Expected: `swapped` is `("x", 1)`.

pair = (1, "x")
a, b = pair

swapped = None   # TODO: (b, a)

if swapped == ("x", 1):
    print("Correct")
else:
    print("Try again")

# D4. A single-item tuple
# Make a tuple that holds only the text `"A"`. Remember the comma: `("A")` is text, not a tuple.
#
# Expected: `one` is `("A",)`.

one = None   # TODO: a tuple with only "A"

if one == ("A",) and type(one) is tuple:
    print("Correct")
else:
    print("Try again")

# D5. Receipt lines
# Loop through `cart`. For each row, add the text `name: total` to `receipts`, with the total formatted to two decimal places (`:.2f`).
#
# Expected: `receipts` is `["Rice: 120.00", "Milk: 28.50"]`.

cart = [("Rice", 2, 60.0), ("Milk", 1, 28.5)]
receipts = []

# TODO: loop through cart with for name, qty, price in cart
# and append f"{name}: {qty * price:.2f}" to receipts

if receipts == ["Rice: 120.00", "Milk: 28.50"]:
    print("Correct")
else:
    print("Try again")
