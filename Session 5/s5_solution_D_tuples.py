# Session 5 | Solution Part D: Tuples
# Speaker: Divya Thakur

# D1 solution: Unpack a record
record = ("Tea", 2, 15.0)
name, qty, price = record

total = qty * price

if total == 30.0:
    print("Correct")
else:
    print("Try again")
# Why: Unpacking gives each field its own name.

# D2 solution: Tuples cannot change
record = ("Tea", 2, 15.0)

# record[1] = 5

# Why: Tuples cannot be changed after they are created, so assigning to an item raises a `TypeError`.

# D3 solution: Swap a pair
pair = (1, "x")
a, b = pair

swapped = (b, a)

if swapped == ("x", 1):
    print("Correct")
else:
    print("Try again")
# Why: Unpacking gives the two values names, and the new tuple puts them in the other order.

# D4 solution: A single-item tuple
one = ("A",)

if one == ("A",) and type(one) is tuple:
    print("Correct")
else:
    print("Try again")
# Why: The comma after the single item is what makes Python build a tuple.

# D5 solution: Receipt lines
cart = [("Rice", 2, 60.0), ("Milk", 1, 28.5)]
receipts = []

for name, qty, price in cart:
    receipts.append(f"{name}: {qty * price:.2f}")

if receipts == ["Rice: 120.00", "Milk: 28.50"]:
    print("Correct")
else:
    print("Try again")
# Why: Unpacking each row in the loop gives `name`, `qty` and `price`. The `:.2f` format shows two decimal places.
