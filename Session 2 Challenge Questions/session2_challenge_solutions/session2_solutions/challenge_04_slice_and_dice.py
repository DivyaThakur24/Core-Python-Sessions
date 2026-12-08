# Session 2 Challenges, Challenge 4: Slice and dice a word (Medium)
# Ask for a word. Print it reversed, its first three characters, its last three characters, and every second character.
# Run with: python challenge_04_slice_and_dice.py

word = input("Word: ")
print(f"Reversed: {word[::-1]}")
print(f"First three: {word[:3]}")
print(f"Last three: {word[-3:]}")
print(f"Every second letter: {word[::2]}")
