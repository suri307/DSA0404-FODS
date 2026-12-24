import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 84, 82, 79],
    [76, 88, 91, 85],
    [89, 94, 80, 84]
])

subjects = ["Math", "Science", "English", "History"]

avg_scores = np.mean(student_scores, axis=0)
highest = np.argmax(avg_scores)

print("Average scores for each subject:")
for i in range(len(subjects)):
    print(subjects[i], ":", avg_scores[i])

print("Highest average score subject:", subjects[highest])
