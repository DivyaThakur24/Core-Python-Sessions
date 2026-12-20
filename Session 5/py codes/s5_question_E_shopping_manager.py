# Session 5 | Part E: Hands-on: Shopping list manager
# Speaker: Divya Thakur
#
# Build a small shopping list manager. The cart is a list of tuples, where each tuple is `(name, qty, price)`.
#
# Write these five functions:
#
# 1. `add_item(cart, name, qty, price)` appends a new tuple to the cart and returns the cart.
# 2. `remove_item(cart, name)` removes every item with that name and returns the cart.
# 3. `total_cost(cart)` returns the total of `qty * price` for all items. An empty cart gives `0`.
# 4. `item_names(cart)` returns a sorted list of the item names.
# 5. `most_expensive(cart)` returns the name of the item with the largest line total (`qty * price`). An empty cart gives `None`.
#
# Hint for `remove_item`: loop over a copy of the cart (`cart[:]`), and use `remove()` on the original.

def add_item(cart, name, qty, price):
    # TODO
    pass

def remove_item(cart, name):
    # TODO
    pass

def total_cost(cart):
    # TODO
    pass

def item_names(cart):
    # TODO
    pass

def most_expensive(cart):
    # TODO
    pass

cart = []
add_item(cart, "Rice", 2, 60.0)
add_item(cart, "Milk", 1, 28.5)
add_item(cart, "Eggs", 12, 7.0)
assert total_cost(cart) == 232.5
assert most_expensive(cart) == "Rice"
assert item_names(cart) == ["Eggs", "Milk", "Rice"]

remove_item(cart, "Milk")
assert total_cost(cart) == 204.0
assert item_names(cart) == ["Eggs", "Rice"]

assert most_expensive([]) is None
assert total_cost([]) == 0
print("All tests passed")
