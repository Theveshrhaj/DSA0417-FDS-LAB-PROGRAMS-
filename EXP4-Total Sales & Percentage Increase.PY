import numpy as np

sales_data = []

for i in range(4):
    sale = float(input(f"Enter sales for Quarter {i+1}: "))
    sales_data.append(sale)

sales_data = np.array(sales_data)

total_sales = np.sum(sales_data)
percent_increase = ((sales_data[3] - sales_data[0]) / sales_data[0]) * 100

print("Total Sales:", total_sales)
print("Percentage Increase:", percent_increase, "%")