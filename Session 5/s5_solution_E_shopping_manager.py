# Session 5 | Solution Part E: Hands-on: Shopping list manager
# Speaker: Divya Thakur

# E1 solution: Add three items
cart = []

cart.append(("Rice", 2, 60.0))
cart.append(("Milk", 1, 28.5))
cart.append(("Eggs", 12, 7.0))

if len(cart) == 3:
    print("Correct")
else:
    print("Try again")
# Why: `append()` adds one item to the end of the list. Each item is a tuple.

# E2 solution: Total the cart
total = 0

for name, qty, price in cart:
    total += qty * price

if total == 232.5:
    print("Correct")
else:
    print("Try again")
# Why: The loop visits each row. `total += ...` adds each line total to the running total.

# E3 solution: Sorted item names
names = []

for name, qty, price in cart:
    names.append(name)
names.sort()

if names == ["Eggs", "Milk", "Rice"]:
    print("Correct")
else:
    print("Try again")
# Why: `sort()` puts the names in alphabetical order.

# E4 solution: Most expensive item
best_name = None
best_total = -1

for name, qty, price in cart:
    line = qty * price
    if line > best_total:
        best_total = line
        best_name = name

if best_name == "Rice":
    print("Correct")
else:
    print("Try again")
# Why: The `if` keeps the biggest line total seen so far, along with its name.

# E5 solution: Remove an item
for item in cart[:]:
    if item[0] == "Milk":
        cart.remove(item)

if len(cart) == 2 and cart[0][0] == "Rice" and cart[1][0] == "Eggs":
    print("Correct")
else:
    print("Try again")
# Why: Looping over a copy means the list is not changed while we loop over it.
