# Session 5 | Solution Part F: Challenge: update a quantity
# Speaker: Divya Thakur

# F1 solution: Update a quantity
cart = [("Rice", 2, 60.0), ("Milk", 1, 28.5)]

for i in range(len(cart)):
    name, qty, price = cart[i]
    if name == "Rice":
        cart[i] = (name, 3, price)

if cart == [("Rice", 3, 60.0), ("Milk", 1, 28.5)]:
    print("Correct")
else:
    print("Try again")
# Why: `cart[i] = (name, 3, price)` puts a new tuple in place of the old one. Changing one value of a tuple is not allowed.
