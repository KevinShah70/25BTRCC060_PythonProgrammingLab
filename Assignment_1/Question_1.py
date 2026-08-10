# Smart Shopping Bill Generator
name = input("Enter Customer Name: ")

product1 = input("Enter Product 1 Name: ")
price1 = float(input("Enter Product 1 Price: ₹"))

product2 = input("Enter Product 2 Name: ")
price2 = float(input("Enter Product 2 Price: ₹"))

product3 = input("Enter Product 3 Name: ")
price3 = float(input("Enter Product 3 Price: ₹"))

total = price1 + price2 + price3

if total > 3000:
    discount = total * 0.10
else:
    discount = 0

final = total - discount

print("\n========== Total Bill ==========")
print(f"Customer Name : {name}")

print("\nProduct Details:")
print(f"{product1} : ₹{price1:.2f}")
print(f"{product2} : ₹{price2:.2f}")
print(f"{product3} : ₹{price3:.2f}")

print(f"\nTotal Amount: ₹{total:.2f}")
print(f"Discount: ₹{discount:.2f}")
print(f"Final Payable Amount: ₹{final:.2f}")
