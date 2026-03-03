import numpy as np

n = int(input("Enter number of houses: "))

data = []
for i in range(n):
    bedrooms = int(input("Bedrooms: "))
    sqft = int(input("Square Feet: "))
    price = float(input("Price: "))
    data.append([bedrooms, sqft, price])

house_data = np.array(data)

filtered = house_data[house_data[:,0] > 4]

if len(filtered) > 0:
    print("Average Price (Bedrooms >4):", np.mean(filtered[:,2]))
else:
    print("No houses with more than 4 bedrooms.")