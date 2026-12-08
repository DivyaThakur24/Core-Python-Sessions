# Session 2 Challenges, Challenge 5: Compound growth (Medium)
# Ask for a principal, a yearly interest rate in percent and a number of years. Compound interest: amount = principal x (1 + rate / 100) ** years. Print the amount and the profit with commas and 2 decimals.
# Run with: python challenge_05_compound_growth.py

principal = float(input("Principal: "))
rate = float(input("Rate (% per year): "))
years = int(input("Years: "))
amount = principal * (1 + rate / 100) ** years
profit = amount - principal
print(f"Amount after {years} years: {amount:,.2f}")
print(f"Profit: {profit:,.2f}")
