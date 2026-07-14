import json

# Custom Exception
class ProductNotFoundError(Exception):
    pass

# Product List
products = [
    {"name":"Laptop","price":50000,"category":"Electronics","quantity":3},
    {"name":"Phone","price":20000,"category":"Electronics","quantity":10},
    {"name":"Book","price":500,"category":"Education","quantity":8},
    {"name":"Pen","price":20,"category":"Stationery","quantity":0},
    {"name":"Bag","price":1500,"category":"Accessories","quantity":2},
    {"name":"Watch","price":3000,"category":"Accessories","quantity":6}
]

# Low stock generator
def low_stock(products, threshold=5):
    for p in products:
        if p["quantity"] < threshold:
            yield p

# Expensive items generator
def expensive_items(products, min_price=1000):
    for p in products:
        if p["price"] > min_price:
            yield p

# Uppercase names for Electronics
print("Uppercase:", [p["name"].upper() for p in products if p["category"]=="Electronics"])

# 10% price increase
products = list(map(lambda p: {**p, "price": p["price"]*1.1}, products))

# In-stock items
print("In Stock:", list(filter(lambda p: p["quantity"] > 0, products)))

# Search function
def search_product(name, **kwargs):
    for p in products:
        if p["name"].lower() == name.lower():
            if "category" in kwargs and p["category"] != kwargs["category"]:
                continue
            if "max_price" in kwargs and p["price"] > kwargs["max_price"]:
                continue
            return p
    raise ProductNotFoundError("Product Not Found")

try:
    print("Search:", search_product("Laptop"))
except ProductNotFoundError as e:
    print(e)

print("Low Stock:", list(low_stock(products)))
print("Expensive:", list(expensive_items(products)))

# Save to JSON
with open("inventory.json", "w") as f:
    json.dump(products, f, indent=4)

# Read JSON and count characters
with open("inventory.json", "r") as f:
    data = f.read()
    print("\nInventory File:")
    print(data)
    print("Character Count:", len(data))