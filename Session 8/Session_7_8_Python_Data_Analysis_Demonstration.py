"""Session 7 and 8: Python for Real-World Data Analysis. Core Python only; no Pandas."""


# # Python for Real-World Data Analysis\n## Session 7 and Session 8 demonstration\n\nTopics: Functions, parameters, default arguments, return values, list comprehensions, lambda, map(), filter() and sorted().\n\nBusiness scenario: You are a Junior Data Analyst at an e-commerce company. The Sales Manager wants to understand sales performance, identify valuable orders and prepare a simple report. This notebook uses core Python only — no Pandas or external libraries.

# ## 1. Prepare the business data\nEach dictionary represents one customer order.

sales = [
    {"order_id": 101, "customer": "Asha", "city": "Delhi", "amount": 25000, "status": "Delivered"},
    {"order_id": 102, "customer": "Ravi", "city": "Mumbai", "amount": 3500, "status": "Cancelled"},
    {"order_id": 103, "customer": "Meera", "city": "Delhi", "amount": 18000, "status": "Delivered"},
    {"order_id": 104, "customer": "Kiran", "city": "Pune", "amount": 12000, "status": "Delivered"},
    {"order_id": 105, "customer": "Neha", "city": "Mumbai", "amount": 5000, "status": "Delivered"},
    {"order_id": 106, "customer": "Arjun", "city": "Jaipur", "amount": 30000, "status": "Delivered"}
]\n\nprint("Number of orders:", len(sales))\nprint("First order:", sales[0])


# ## Part A — Session 7: Functions\nFunctions make calculations reusable.

def calculate_revenue(sales_data):
    total = 0
    for order in sales_data:
        if order["status"] == "Delivered":
            total += order["amount"]
    return total

print("Total delivered revenue: ₹", calculate_revenue(sales))


# ### 3. Average order value\nBusiness question: How much does a customer spend on average per delivered order?

def calculate_average_order_value(sales_data):
    delivered_orders = 0
    total_amount = 0
    for order in sales_data:
        if order["status"] == "Delivered":
            delivered_orders += 1
            total_amount += order["amount"]
    if delivered_orders == 0:
        return 0
    return total_amount / delivered_orders

print("Average order value: ₹", calculate_average_order_value(sales))


# ### 4. Default arguments: discounts\nThe standard discount is 10%, but a different rate can be supplied.

def calculate_discount(amount, discount_rate=0.10):
    discount = amount * discount_rate
    return amount - discount

print("Standard 10% discount:", calculate_discount(25000))
print("Special 20% discount:", calculate_discount(25000, 0.20))


# ### 5. Return multiple business metrics

def sales_summary(sales_data):
    total_revenue = 0
    order_count = 0
    for order in sales_data:
        if order["status"] == "Delivered":
            total_revenue += order["amount"]
            order_count += 1
    if order_count == 0:
        return 0, 0, 0
    average_order = total_revenue / order_count
    return total_revenue, order_count, average_order

revenue, count, average = sales_summary(sales)
print("Revenue: ₹", revenue)
print("Delivered orders:", count)
print("Average order value: ₹", average)


# ## Part B — Session 8: List Comprehensions\nList comprehensions extract, transform or select values.

customer_names = [order["customer"] for order in sales]
print(customer_names)


# ### 7. Identify high-value orders\nHigh-value orders are defined as orders above ₹15,000.

high_value_order_ids = [
    order["order_id"] for order in sales
    if order["amount"] > 15000
]
print(high_value_order_ids)


# ### 8. Create customer order segments

customer_segments = [
    "High Value" if order["amount"] >= 15000 else "Regular"
    for order in sales
]
for order, segment in zip(sales, customer_segments):
    print(order["customer"], "->", segment)


# ## Part C — Lambda functions\nA lambda is a short anonymous function, often used for simple operations.

sorted_sales = sorted(
    sales, key=lambda order: order["amount"], reverse=True
)
for order in sorted_sales:
    print(order["customer"], "₹", order["amount"])


# ### 10. Calculate sales commission\nAssume a representative receives 5% commission.

commission = lambda amount: amount * 0.05
print(commission(25000))
print(commission(18000))


# ## Part D — map()\nmap() applies a function to every item. In Python 3 it returns an iterator, so use list() to display all results.

amounts = [order["amount"] for order in sales]
discounted_prices = list(map(lambda amount: amount * 0.90, amounts))
print(discounted_prices)


# ### 12. Standardise customer names

names = [order["customer"] for order in sales]
formatted_names = list(map(lambda name: name.upper(), names))
print(formatted_names)


# ## Part E — filter()\nfilter() keeps the original items for which the condition returns True.

delivered_orders = list(filter(
    lambda order: order["status"] == "Delivered", sales
))
for order in delivered_orders:
    print(order["customer"], "₹", order["amount"])


# ### 14. Find customers eligible for a premium offer\nFor this example, orders above ₹20,000 qualify.

premium_customers = list(filter(
    lambda order: order["amount"] > 20000, sales
))
for order in premium_customers:
    print(order["customer"])


# ## Part F — Combine Session 7 and Session 8 concepts\n### 15. Build a mini sales analysis report\n1. Keep delivered orders.\n2. Apply a 10% discount.\n3. Sort discounted orders highest to lowest.\n4. Calculate total discounted revenue.

def generate_sales_report(sales_data):
    delivered = list(filter(
        lambda order: order["status"] == "Delivered", sales_data
    ))

    discounted_orders = list(map(
        lambda order: {
            "customer": order["customer"],
            "discounted_amount": order["amount"] * 0.90
        },
        delivered
    ))

    ranked_orders = sorted(
        discounted_orders,
        key=lambda order: order["discounted_amount"],
        reverse=True
    )

    discounted_amounts = [
        order["discounted_amount"] for order in ranked_orders
    ]
    total_revenue = sum(discounted_amounts)
    return ranked_orders, total_revenue


report, total = generate_sales_report(sales)
print("DISCOUNTED SALES REPORT")
for order in report:
    print(order["customer"], "₹", order["discounted_amount"])
print("Total discounted revenue: ₹", total)


# ## 16. Independent student practice\n1. Write a function that returns the number of delivered orders.\n2. Use a list comprehension to extract customers from Jaipur.\n3. Use lambda with sorted() to sort orders from lowest to highest amount.\n4. Use map() to calculate a 5% commission on every order.\n5. Use filter() to identify orders below ₹10,000.\n6. Write a function that returns the highest-value order.\n7. Combine filter(), map() and sorted() to report delivered orders above ₹10,000, sorted by order amount.\n\nReflection: What business question does each program answer, and how could a manager use the result?

# ## Quick concept recap\n| Concept | Data analysis use |\n|---|---|\n| Function | Reusable calculations such as revenue and average order value |\n| Parameters/default arguments | Supplying values such as discount rates |\n| Return | Sending calculated results back to the caller |\n| List comprehension | Extracting fields and creating categories |\n| Lambda | Short calculation or sorting rules |\n| map() | Applying a transformation to every item |\n| filter() | Selecting records that meet a condition |\n| sorted() | Ranking orders, customers or products |\n\nThese are core Python demonstrations, not Pandas workflows. These fundamentals help analysts understand and implement the logic behind business reporting.
