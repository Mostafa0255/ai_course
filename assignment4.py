
orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]


#Task 1 — Unique Data (Sets)
unique_customers = set()
unique_cities = set()
unique_products = set()

for order in orders:
    unique_customers.add(order["customer"])
    unique_cities.add(order["city"])

    for item in order["items"]:
        unique_products.add(item["name"])

print("Unique customers:", unique_customers)
print("Unique cities:", unique_cities)
print("Unique products:", unique_products)

print("Number of Customers: ",len(unique_customers))
print("Number of Cities: ",len(unique_cities))
print("Number of Products: ",len(unique_products))

#Task 2 — Order Summary (Tuples & Unpacking)

orders_info = []

for i in orders:
    t=(i["id"],i["customer"],i["city"])
    orders_info.append(t)

#Task 3 — Calculate Order Prices (Nested Dictionaries)
order_totals = {}

for i in orders:
    total=0
    for item in i["items"]:
        total+=item["quantity"] * item["price"]
        order_totals[i["id"]]=total

print("Order Prices: ")
print(order_totals)

sum_total=0
for i in order_totals.values():
    sum_total+=i

print("Total Revenue: ", sum_total)

#Task 4 — Customer Spending (Dictionaries)

Customer_Spending={}

for i in orders:
    spend_money=0
    for price in i["items"]:
        spend_money+=price["price"]*price["quantity"]
    Customer_Spending[i["customer"]] = Customer_Spending.get(i["customer"], 0) + spend_money

print(Customer_Spending)


#Task 5 — Filter Data
Expensive_Orders=[]
for order_id, total in order_totals.items():
    if total>1000:
        Expensive_Orders.append(order_id)

print(Expensive_Orders)

Cairo_Orders=[]
for order in orders:
    if order["city"]=="Cairo":
        Cairo_Orders.append(order["id"])

print(Cairo_Orders)


High_Spending_Customers={}

for h,k in Customer_Spending.items():
    if k>1000:
        High_Spending_Customers[h]=k

print(High_Spending_Customers)

#Task 6 — Customer Ranking (Sorting)

sorted_customers= sorted(Customer_Spending.items(),key=lambda x:x[1],reverse=True)

print(sorted_customers)


#1 Omar 3750 EGP 
#2 Ahmed 1500 EGP 
#3 Sara 900 EGP 
#4 Mona 900 EGP

for i , (n,k) in enumerate(sorted_customers , start=1):
    print(f"{i} {n} {k} EGP")
