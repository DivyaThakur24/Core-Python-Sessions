"""Session 7 - Challenges (starter). Complete each function, then run this file."""

# ---- Challenge 1: Even or odd ----
# Write `is_even(n)` that returns `True` if `n` is even and `False` otherwise. Use the `%` operator.
def is_even(n):
    # TODO: return True or False
    pass

# ---- Challenge 2: Temperature with a default unit ----
# Write `convert(value, to_unit="F")`. If `to_unit` is `"F"`, convert Celsius to Fahrenheit (C × 9/5 + 32). Otherwise convert Fahrenheit to Celsius ((F − 32) × 5/9). Round the result to 1 decimal place.
def convert(value, to_unit="F"):
    # TODO: convert and return the rounded value
    pass

# ---- Challenge 3: Smallest and largest, returned together ----
# Write `min_max(numbers)` that returns a tuple `(smallest, largest)`. Do not use the built-in `min()` or `max()`. Use a loop.
def min_max(numbers):
    # TODO: return (smallest, largest)
    pass

# ---- Challenge 4: A global counter with a step ----
# The variable `counter` is global. Write `increment_counter(step=1)` that adds `step` to the global `counter` (use the `global` keyword) and returns the new value.
counter = 0

def increment_counter(step=1):
    # TODO: use global counter, add step, return the new value
    pass

# ---- Challenge 5: Grade report ----
# Write `letter_grade(score)`: A for 90 and above, B for 75 and above, C for 50 and above, otherwise F. Then write `report(scores)` that returns a tuple `(average, grade)`, where average is rounded to 1 decimal place and grade comes from `letter_grade`.
def letter_grade(score):
    # TODO
    pass

def report(scores):
    # TODO: return (average, grade)
    pass

# ---- Challenge 6: A calculator built on your own module ----
# The file `basic_math.py` (from the session) is in the same folder. Write `calculate(a, b, op="+")` that uses `basic_math.addnum`, `subnum`, `multnum` and `divnum` for `+`, `-`, `*` and `/`. Return `None` for any other operator.
import basic_math

def calculate(a, b, op="+"):
    # TODO: call the matching basic_math function, or return None
    pass
