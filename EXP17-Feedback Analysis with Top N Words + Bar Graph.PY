import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

filename = input("Enter CSV file name: ")

df = pd.read_csv(filename)

text = " ".join(df["feedback"].astype(str)).lower()

# Remove punctuation
for ch in ",.!?;:":
    text = text.replace(ch, "")

words = text.split()

# Simple stopwords
stopwords = ["the","and","is","in","to","of","for","on","with","a","an"]
words = [w for w in words if w not in stopwords]

freq = Counter(words)

N = int(input("Enter top N words to display: "))
top_words = freq.most_common(N)

print("\nTop Words:")
for word, count in top_words:
    print(word, ":", count)

# Bar Plot
words_plot = [w[0] for w in top_words]
counts_plot = [w[1] for w in top_words]

plt.bar(words_plot, counts_plot)
plt.title("Top Frequent Words")
plt.show()