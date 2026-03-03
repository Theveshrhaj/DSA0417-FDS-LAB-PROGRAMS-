n = int(input("Enter number of items: "))

prices = []
quantities = []

for i in range(n):
    price = float(input("Enter price: "))
    qty = int(input("Enter quantity: "))
    prices.append(price)
    quantities.append(qty)

discount = float(input("Enter discount %: "))
tax = float(input("Enter tax %: "))

subtotal = sum(p*q for p,q in zip(prices, quantities))
discount_amount = subtotal * discount/100
tax_amount = (subtotal - discount_amount) * tax/100

total = subtotal - discount_amount + tax_amount

print("Total Bill:", total)