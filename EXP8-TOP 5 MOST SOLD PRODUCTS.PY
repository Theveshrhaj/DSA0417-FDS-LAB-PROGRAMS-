import pandas as pd

n = int(input("Enter number of sales records: "))

products = []
quantities = []

for i in range(n):
    print(f"\nRecord {i+1}")
    product = input("Enter product name: ")
    qty = int(input("Enter quantity sold: "))
    
    products.append(product)
    quantities.append(qty)

# Create DataFrame
df = pd.DataFrame({
    "Product": products,
    "Quantity": quantities
})

# Group by product and sum quantities
result = df.groupby("Product")["Quantity"].sum()

# Sort in descending order
top5 = result.sort_values(ascending=False).head(5)

print("\nTop 5 Most Sold Products:")
print(top5)