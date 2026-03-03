import pandas as pd

n = int(input("Enter number of posts: "))

likes = []

for i in range(n):
    like = int(input("Enter number of likes: "))
    likes.append(like)

df = pd.DataFrame({"Likes": likes})

frequency = df["Likes"].value_counts()

print("Likes Frequency Distribution:")
print(frequency)