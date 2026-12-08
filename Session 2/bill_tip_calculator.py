# Session 2 hands-on: bill and tip calculator
# Run with: python bill_tip_calculator.py

bill = float(input("Enter bill amount: "))
tip_percent = float(input("Tip percentage: "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
per_person = total / people

print("--- Bill summary ---")
print(f"Bill:       {bill:,.2f}")
print(f"Tip:        {tip:,.2f}")
print(f"Total:      {total:,.2f}")
print(f"Each pays:  {per_person:,.2f}")
