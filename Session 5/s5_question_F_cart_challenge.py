# Session 5 | Part F: Challenge: update a quantity
# Speaker: Divya Thakur

# F1. Update a quantity
# Change the quantity of `"Rice"` to `3` and keep its price. Replace the whole tuple: `cart[i] = (name, 3, price)`.
#
# Expected: `cart` is `[("Rice", 3, 60.0), ("Milk", 1, 28.5)]`.

cart = [("Rice", 2, 60.0), ("Milk", 1, 28.5)]

# TODO: loop with for i in range(len(cart));
# if cart[i] is Rice, replace it with a new tuple that has quantity 3

if cart == [("Rice", 3, 60.0), ("Milk", 1, 28.5)]:
    print("Correct")
else:
    print("Try again")
