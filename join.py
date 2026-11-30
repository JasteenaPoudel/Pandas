import pandas as pd

students = pd.DataFrame({
    "Name": ["Ram", "Sita", "Hari"]
}, index=[1, 2, 3])

marks = pd.DataFrame({
    "Marks": [85, 90, 75]
}, index=[1, 2, 3])

result = students.join(marks)
print(result)

marks = pd.DataFrame({
    "Marks": [85, 90, 75]
}, index=[1, 2, 4])

res = students.join(marks)
print(res)

students.join(marks, how="left")   # Keeps all students' indexes
students.join(marks, how="right")  # Keeps all marks' indexes
students.join(marks, how="inner")  # Keeps matching indexes only
students.join(marks, how="outer")  # Keeps all indexes from both

students1 = pd.DataFrame({
    "Name": ["Aarav", "Nisha", "Rohan", "Priya"]
}, index=[101, 102, 103, 104])

scores = pd.DataFrame({
    "Marks": [88, 92, 75, 81]
}, index=[101, 102, 104, 105])

# Try these questions:
# 1. Use join() to combine students and scores with the default behavior.
combination = students1.join(scores)

# 2. Perform a right join.
print(students1.join(scores, how="right"))

# 3. Perform an inner join.
print(students1.join(scores, how="inner"))

# 4. Perform an outer join.
print(students1.join(scores, how="outer"))

# 5. Store the outer join result in all_students and print its shape.

all_students =students1.join(scores, how="outer")
print(all_students.shape)