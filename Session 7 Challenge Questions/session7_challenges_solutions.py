"""Session 7 - Challenges (solutions). Running this file checks every challenge."""

# ---- Challenge 1: Even or odd ----
def is_even(n):
    return n % 2 == 0

# ---- Challenge 2: Temperature with a default unit ----
def convert(value, to_unit="F"):
    if to_unit == "F":
        return round(value * 9 / 5 + 32, 1)
    return round((value - 32) * 5 / 9, 1)

# ---- Challenge 3: Smallest and largest, returned together ----
def min_max(numbers):
    low = numbers[0]
    high = numbers[0]
    for n in numbers:
        if n < low:
            low = n
        if n > high:
            high = n
    return low, high

# ---- Challenge 4: A global counter with a step ----
counter = 0

def increment_counter(step=1):
    global counter
    counter = counter + step
    return counter

# ---- Challenge 5: Grade report ----
def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    return "F"

def report(scores):
    average = round(sum(scores) / len(scores), 1)
    return average, letter_grade(average)

# ---- Challenge 6: A calculator built on your own module ----
import basic_math

def calculate(a, b, op="+"):
    if op == "+":
        return basic_math.addnum(a, b)
    if op == "-":
        return basic_math.subnum(a, b)
    if op == "*":
        return basic_math.multnum(a, b)
    if op == "/":
        return basic_math.divnum(a, b)
    return None

# ---- Checks ----
assert is_even(4) is True
assert is_even(7) is False
assert is_even(0) is True
print("Challenge 1 passed")
assert convert(100) == 212.0
assert convert(0) == 32.0
assert convert(212, "C") == 100.0
print("Challenge 2 passed")
assert min_max([3, 9, -2, 7]) == (-2, 9)
assert min_max([5]) == (5, 5)
print("Challenge 3 passed")
counter = 0
assert increment_counter() == 1
assert increment_counter(5) == 6
assert counter == 6
print("Challenge 4 passed")
assert letter_grade(95) == "A"
assert letter_grade(80) == "B"
assert letter_grade(40) == "F"
assert report([90, 80, 70]) == (80.0, "B")
assert report([100, 95]) == (97.5, "A")
print("Challenge 5 passed")
assert calculate(2, 5) == 7
assert calculate(9, 4, "-") == 5
assert calculate(3, 4, "*") == 12
assert calculate(8, 2, "/") == 4.0
assert calculate(1, 2, "%") is None
print("Challenge 6 passed")
