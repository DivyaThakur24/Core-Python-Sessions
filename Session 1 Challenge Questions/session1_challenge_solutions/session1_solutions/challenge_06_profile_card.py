# Session 1 Challenges, Challenge 6: Profile card (Medium)
# Ask for a name, an age (whole number) and a city. Print a small profile card, the age in 5 years, and the type of the age variable.
# Run with: python challenge_06_profile_card.py

name = input("Name: ")
age = int(input("Age: "))
city = input("City: ")
print("----- Profile -----")
print("Name:", name)
print("Age:", age)
print("City:", city)
print("Age in 5 years:", age + 5)
print("Type of age:", type(age))
