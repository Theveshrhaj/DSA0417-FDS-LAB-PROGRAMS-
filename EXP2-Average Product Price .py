import numpy as np

print("Enter 3x3 sales data:")

data = []
for i in range(3):
    row = list(map(float, input(f"Enter row {i+1}: ").split()))
    data.append(row)

sales = np.array(data)

print("Average Price:", np.mean(sales))