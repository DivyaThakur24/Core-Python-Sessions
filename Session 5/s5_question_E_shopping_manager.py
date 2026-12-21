# Session 5 | Part E: Hands-on: Shopping list manager
# Speaker: Divya Thakur

# E1. Add three items
# Add these three items to `cart` with `append()`: `("Rice", 2, 60.0)`, `("Milk", 1, 28.5)` and `("Eggs", 12, 7.0)`.
#
# Expected: `len(cart)` is `3`.

cart = []

# TODO: append the three items

if len(cart) == 3:
    print("Correct")
else:
    print("Try again")

# E2. Total the cart
# Loop through `cart` and add up `qty * price` for every item.
#
# Expected: `total` is `232.5`.

total = 0

# TODO: loop through cart and add qty * price to total

if total == 232.5:
    print("Correct")
else:
    print("Try again")

# E3. Sorted item names
# Loop through `cart`, append each name to `names`, then call `sort()`.
#
# Expected: `names` is `["Eggs", "Milk", "Rice"]`.

names = []

# TODO: loop through cart, append each name, then sort

if names == ["Eggs", "Milk", "Rice"]:
    print("Correct")
else:
    print("Try again")

# E4. Most expensive item
# Find the item with the largest line total (`qty * price`). Store its name in `best_name`.
#
# Expected: `best_name` is `"Rice"`.

best_name = None
best_total = -1

# TODO: loop through cart. If qty * price is bigger than best_total,
# update best_total and best_name

if best_name == "Rice":
    print("Correct")
else:
    print("Try again")

# E5. Remove an item
# Remove every item named `"Milk"` from `cart`. Loop over a copy (`cart[:]`) and call `remove()` on `cart`.
#
# Expected: `cart` has 2 items, `Rice` first and `Eggs` second.

# TODO: loop through cart[:]; if the name is "Milk", call cart.remove(item)

if len(cart) == 2 and cart[0][0] == "Rice" and cart[1][0] == "Eggs":
    print("Correct")
else:
    print("Try again")
