import pandas as pd

n = int(input("Enter number of orders: "))

data = {"customer_id":[], "order_date":[], "product":[], "quantity":[]}

for i in range(n):
    data["customer_id"].append(int(input("Customer ID: ")))
    data["order_date"].append(input("Order Date (YYYY-MM-DD): "))
    data["product"].append(input("Product Name: "))
    data["quantity"].append(int(input("Quantity: ")))

df = pd.DataFrame(data)

print("\nOrders per Customer:\n", df.groupby("customer_id").size())
print("\nAverage Quantity per Product:\n", df.groupby("product")["quantity"].mean())
print("\nEarliest Date:", df["order_date"].min())
print("Latest Date:", df["order_date"].max())