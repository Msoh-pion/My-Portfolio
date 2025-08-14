
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price


print("Welcome to Pion's Auto Spare Parts Shop")
print("Get amazing deals if your discount is 20% or more.\n")

# Get user input
while True:
    price = float(input("Enter the original price of the spare part: Ksh "))
    discount_percent = float(input("Enter your discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(price, discount_percent)

    
    if discount_percent >= 20:
        print(f"Discount applied! Your final price is: Ksh {final_price:.2f}")
    else:
        print(f"No discount applied. Your price remains: Ksh {final_price:.2f}")



    next_customer = input("Serve next customer? (yes/no): ").lower()
    if next_customer != "yes":
        print("\nThank you for shopping at Pion's Auto Spare Parts! Come again ")
    
