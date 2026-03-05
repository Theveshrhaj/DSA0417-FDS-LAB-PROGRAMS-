import pandas as pd
from collections import Counter

n = int(input("Enter number of reviews: "))

reviews = []

for i in range(n):
    review = input("Enter review: ")
    reviews.append(review.lower())

# Combine all reviews
text = " ".join(reviews)

# Remove punctuation
for ch in ",.!?;:":
    text = text.replace(ch, "")

words = text.split()

frequency = Counter(words)

print("\nWord Frequency Distribution:")
for word, count in frequency.items():
    print(word, ":", count)