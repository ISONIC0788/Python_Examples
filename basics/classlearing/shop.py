shop = {
    "Laptop": {"price": 800, "quantity": 5},
    "Mouse": {"price": 20, "quantity": 15},
    "Keyboard": {"price": 50, "quantity": 10}
}

# add new product
shop["Headphones"] = {"price": 60, "quantity": 8}

# print products
for product, details in shop.items():
    print(product, "- Price:", details["price"], "Qty:", details["quantity"])

# buy product
item = input("Enter product to buy: ")
qty = int(input("Enter quantity: "))

if item in shop and shop[item]["quantity"] >= qty:
    total = shop[item]["price"] * qty
    shop[item]["quantity"] = shop[item]["quantity"] - qty
    print("Total:", total)
    print("Left in stock:", shop[item]["quantity"])
else:
    print("Not available")