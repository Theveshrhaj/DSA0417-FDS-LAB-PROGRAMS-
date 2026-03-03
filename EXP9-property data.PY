import pandas as pd

n = int(input("Enter number of properties: "))

data = {
    "Property_ID": [],
    "Location": [],
    "Bedrooms": [],
    "Area": [],
    "Price": []
}

for i in range(n):
    print(f"\nProperty {i+1}")
    data["Property_ID"].append(input("Enter Property ID: "))
    data["Location"].append(input("Enter Location: "))
    data["Bedrooms"].append(int(input("Enter Number of Bedrooms: ")))
    data["Area"].append(float(input("Enter Area (sq ft): ")))
    data["Price"].append(float(input("Enter Listing Price: ")))

df = pd.DataFrame(data)

# 1️⃣ Average price per location
avg_price = df.groupby("Location")["Price"].mean()

# 2️⃣ Properties with more than 4 bedrooms
more_bedrooms = df[df["Bedrooms"] > 4]
count_bedrooms = len(more_bedrooms)

# 3️⃣ Property with largest area
largest_area_property = df.loc[df["Area"].idxmax()]

print("\nAverage Listing Price per Location:")
print(avg_price)

print("\nNumber of properties with more than 4 bedrooms:", count_bedrooms)

print("\nProperty with Largest Area:")
print(largest_area_property)