print("Beckett Pizza Plaza 4-for-3 Offer")
print("=================================\n")

# List to store pizza prices
pizza_prices = []

# Loop to get 4 pizza prices from user
for i in range(1, 5):
    while True:
        try:
            price = float(input(f"Enter Price of Pizza #{i}: "))
            if price <= 0:
                print("Please enter a valid price!")
                continue
            pizza_prices.append(price)
            break
        except ValueError:
            print("Please enter a valid price!")

# Calculate total by removing the cheapest pizza
total_price = sum(pizza_prices) - min(pizza_prices)

# Calculate discount percentage
original_total = sum(pizza_prices)
discount = ((original_total - total_price) / original_total) * 100

# Display result
print(f"\nOrder Total is £{total_price:.2f}, a fabulous discount of {int(discount)}%!")
