# Session 2 Challenges, Challenge 3: Name formatter (Medium)
# Ask for a name that may have extra spaces and messy capital letters. Clean it, then print a welcome message, its length, its first letter, and the name in capitals.
# Run with: python challenge_03_name_formatter.py

raw = input("Name: ")
clean = raw.strip().title()
print(f"Welcome, {clean}!")
print(f"Characters: {len(clean)}")
print(f"First letter: {clean[0]}")
print(f"In capitals: {clean.upper()}")
