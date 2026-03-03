import numpy as np

print("Enter marks for 4 students in 4 subjects (Math, Science, English, History):")

data = []
for i in range(4):
    row = list(map(int, input(f"Enter marks for Student {i+1}: ").split()))
    data.append(row)

student_scores = np.array(data)

avg_scores = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

print("Average Scores:", avg_scores)
print("Highest Average Subject:", subjects[np.argmax(avg_scores)])