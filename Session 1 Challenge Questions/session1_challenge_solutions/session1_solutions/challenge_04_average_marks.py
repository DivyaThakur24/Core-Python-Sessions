# Session 1 Challenges, Challenge 4: Average marks (Easy)
# Ask for marks in three subjects. Print the total and the average.
# Run with: python challenge_04_average_marks.py

maths = float(input("Maths: "))
science = float(input("Science: "))
english = float(input("English: "))
total = maths + science + english
average = total / 3
print("Total:", total)
print("Average:", average)
