# Session 1 Challenges, Challenge 3: Simple interest (Medium)
# Ask for a principal amount, a yearly interest rate in percent, and a number of years. Print the interest earned and the total amount. Simple interest = principal x rate x years / 100.
# Run with: python challenge_03_simple_interest.py

principal = float(input("Principal: "))
rate = float(input("Rate (% per year): "))
years = float(input("Years: "))
interest = principal * rate * years / 100
total = principal + interest
print("Interest:", interest)
print("Total amount:", total)
