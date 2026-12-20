# Session 5 | Challenge Question 6: Sort a list of tuples by price
# Speaker: Divya Thakur
#
# Each product is a tuple `(name, price)`. Write `sort_by_price(products)` that returns a list of the product names, cheapest first.
#
# Hint: build a new list of `(price, name)` tuples, call `sort()` on it, then collect the names. Python sorts tuples by their first item.
#
# Example: `sort_by_price([("Milk", 28.5), ("Rice", 60.0), ("Tea", 15.0)])` gives `["Tea", "Milk", "Rice"]`.

def sort_by_price(products):
    # TODO
    pass

assert sort_by_price([("Milk", 28.5), ("Rice", 60.0), ("Tea", 15.0)]) == ["Tea", "Milk", "Rice"]
assert sort_by_price([]) == []
assert sort_by_price([("A", 2), ("B", 1)]) == ["B", "A"]
print("All tests passed")
