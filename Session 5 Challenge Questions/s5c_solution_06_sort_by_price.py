# Session 5 | Challenge Solution 6: Sort a list of tuples by price
# Speaker: Divya Thakur

def sort_by_price(products):
    pairs = []
    for name, price in products:
        pairs.append((price, name))
    pairs.sort()
    names = []
    for price, name in pairs:
        names.append(name)
    return names

# Why: Putting the price first in each tuple means `sort()` orders the pairs by price. Unpacking each pair in the last loop gives the names in that order.

assert sort_by_price([("Milk", 28.5), ("Rice", 60.0), ("Tea", 15.0)]) == ["Tea", "Milk", "Rice"]
assert sort_by_price([]) == []
assert sort_by_price([("A", 2), ("B", 1)]) == ["B", "A"]
print("All tests passed")
