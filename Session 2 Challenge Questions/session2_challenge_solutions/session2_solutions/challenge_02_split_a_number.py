# Session 2 Challenges, Challenge 2: Split a number (Easy)
# Ask for a whole number. Print its last digit, the number without its last digit, and the number without its last two digits. Hint: use % 10, // 10 and // 100.
# Run with: python challenge_02_split_a_number.py

number = int(input("Number: "))
print(f"Last digit: {number % 10}")
print(f"Without the last digit: {number // 10}")
print(f"Without the last two digits: {number // 100}")
