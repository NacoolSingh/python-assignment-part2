# Restaurant Order System - Part 2
# Name: Your Name
# This program handles menu, cart, inventory, and sales analysis
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}
print("\n===== Starters =====")
for item, details in menu.items():
    if details["category"] == "Starters":
        status = "Available" if details["available"] else "Unavailable"
        print(f"{item} ₹{details['price']} [{status}]")

print("\n===== Mains =====")
for item, details in menu.items():
    if details["category"] == "Mains":
        status = "Available" if details["available"] else "Unavailable"
        print(f"{item} ₹{details['price']} [{status}]")

print("\n===== Desserts =====")
for item, details in menu.items():
    if details["category"] == "Desserts":
        status = "Available" if details["available"] else "Unavailable"
        print(f"{item} ₹{details['price']} [{status}]")
# Total number of items
total_items = len(menu)
print("\nTotal items:", total_items)

# Total available items
available_items = sum(1 for item in menu.values() if item["available"])
print("Available items:", available_items)

# Most expensive item
most_expensive = max(menu.items(), key=lambda x: x[1]["price"])
print("Most expensive item:", most_expensive[0], "₹", most_expensive[1]["price"])

# Items under 150
print("\nItems under ₹150:")
for item, details in menu.items():
    if details["price"] < 150:
        print(item, "₹", details["price"])
cart = []
def add_to_cart(item_name, quantity):
    if item_name not in menu:
        print("Item does not exist")
        return

    if not menu[item_name]["available"]:
        print("Item is unavailable")
        return

    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print("Quantity updated")
            return

    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print("Item added")
def remove_from_cart(item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            print("Item removed")
            return

    print("Item not found in cart")
def update_quantity(item_name, quantity):
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] = quantity
            print("Quantity updated")
            return

    print("Item not found in cart")
print("\n--- Cart Operations ---")

add_to_cart("Paneer Tikka", 2)
print(cart)

add_to_cart("Gulab Jamun", 1)
print(cart)

add_to_cart("Paneer Tikka", 1)
print(cart)

add_to_cart("Mystery Burger", 1)
print(cart)

add_to_cart("Chicken Wings", 1)
print(cart)

remove_from_cart("Gulab Jamun")
print(cart)
print("\n======= Order Summary =======")

subtotal = 0

for item in cart:
    item_total = item["quantity"] * item["price"]
    subtotal += item_total
    print(f"{item['item']} x{item['quantity']} ₹{item_total}")

print("----------------------------")
print(f"Subtotal: ₹{subtotal}")

gst = subtotal * 0.05
print(f"GST (5%): ₹{gst}")

total = subtotal + gst
print(f"Total Payable: ₹{total}")
print("============================")
import copy

inventory_backup = copy.deepcopy(inventory)
inventory["Paneer Tikka"]["stock"] = 999

print("\nOriginal Inventory (modified):")
print(inventory["Paneer Tikka"])

print("\nBackup Inventory (unchanged):")
print(inventory_backup["Paneer Tikka"])
inventory = copy.deepcopy(inventory_backup)
print("\n--- Updating Inventory ---")

for item in cart:
    name = item["item"]
    qty = item["quantity"]

    stock = inventory[name]["stock"]

    if stock >= qty:
        inventory[name]["stock"] -= qty
    else:
        print(f"Not enough stock for {name}")
        inventory[name]["stock"] = 0
print("\n--- Reorder Alerts ---")

for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"Reorder Alert: {item} - Only {details['stock']} left (Reorder level: {details['reorder_level']})")
print("\n--- Revenue Per Day ---")

revenue_per_day = {}

for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    revenue_per_day[date] = total
    print(date, "₹", total)
best_day = max(revenue_per_day, key=revenue_per_day.get)
print("\nBest Selling Day:", best_day, "₹", revenue_per_day[best_day])
item_count = {}

for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_count[item] = item_count.get(item, 0) + 1

most_ordered = max(item_count, key=item_count.get)
print("\nMost Ordered Item:", most_ordered)
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]
print("\n--- Updated Revenue Per Day ---")

revenue_per_day = {}

for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    revenue_per_day[date] = total
    print(date, "₹", total)

best_day = max(revenue_per_day, key=revenue_per_day.get)
print("New Best Day:", best_day, "₹", revenue_per_day[best_day])