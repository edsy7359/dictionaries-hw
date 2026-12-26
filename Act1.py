cart = {
    "Apple": 50,
    "Milk": 30,
    "Bread": 40
}

# Add a new item
cart["Eggs"] = 60

# Remove one item
cart.pop("Milk")

# Display all items and prices
print("Shopping Cart:")
for item, price in cart.items():
    print(item, ":", price)

# Calculate total price
total = sum(cart.values())

print("Total Price:", total)
