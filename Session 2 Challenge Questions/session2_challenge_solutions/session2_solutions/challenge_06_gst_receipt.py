# Session 2 Challenges, Challenge 6: GST receipt (Stretch)
# Ask for an item name, a price, a quantity and a GST percentage. Print a neat receipt with the subtotal, GST and total, all to 2 decimals with commas. Show the item name with each word capitalised.
# Run with: python challenge_06_gst_receipt.py

item = input("Item: ")
price = float(input("Price: "))
quantity = int(input("Quantity: "))
gst = float(input("GST %: "))
subtotal = price * quantity
gst_amount = subtotal * gst / 100
total = subtotal + gst_amount
print("--- Receipt ---")
print(f"Item:      {item.title()} x {quantity}")
print(f"Subtotal:  {subtotal:,.2f}")
print(f"GST ({gst:.0f}%): {gst_amount:,.2f}")
print(f"Total:     {total:,.2f}")
