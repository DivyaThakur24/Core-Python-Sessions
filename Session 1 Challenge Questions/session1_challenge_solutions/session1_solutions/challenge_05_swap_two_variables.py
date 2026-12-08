# Session 1 Challenges, Challenge 5: Swap two variables (Medium)
# Start with a = 5 and b = 9. Swap their values so that a holds 9 and b holds 5, then print both. Hint: you need a third variable to hold one value temporarily.
# Run with: python challenge_05_swap_two_variables.py

a = 5
b = 9
print("Before: a =", a, "b =", b)
temp = a
a = b
b = temp
print("After: a =", a, "b =", b)
