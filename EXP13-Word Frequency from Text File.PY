from collections import Counter

filename = input("Enter file name: ")

with open(filename, 'r') as file:
    text = file.read().lower()

words = text.split()
frequency = Counter(words)

print("Word Frequency:")
for word, count in frequency.items():
    print(word, ":", count)