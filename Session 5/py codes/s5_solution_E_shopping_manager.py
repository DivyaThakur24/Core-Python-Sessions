# Session 5 | Solution Part E: Hands-on: Shopping list manager
# Speaker: Divya Thakur

def add_item(cart, name, qty, price):
    cart.append((name, qty, price))
    return cart

def remove_item(cart, name):
    for item in cart[:]:
        if item[0] == name:
            cart.remove(item)
    return cart

def total_cost(cart):
    total = 0
    for name, qty, price in cart:
        total += qty * price
    return total

def item_names(cart):
    names = []
    for name, qty, price in cart:
        names.append(name)
    names.sort()
    return names

def most_expensive(cart):
    best_name = None
    best_total = -1
    for name, qty, price in cart:
        line = qty * price
        if line > best_total:
            best_total = line
            best_name = name
    return best_name

# Why: A list of tuples works like a small table: unpacking in `for name, qty, price in cart` gives each field a name. Iterating over `cart[:]` lets us safely call `remove()` on the original list.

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
