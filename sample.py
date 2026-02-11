products = [
    {"name": "Laptop", "price_usd": 1500},
    {"name": "Phone", "price_usd": 800}
]

for p in products:
    print(f"{p['name']} - {p['price_usd']*1.7} AZN")
