import pandas as pd

employees = pd.DataFrame({
    "Employee_id" : [101, 102, 103, 104],
    "Name" : ["Aarav","Nisha", "Rohan", "Priya"],
    "Department" : ["IT","Hr","Finace","IT"]
})
salaries = pd.DataFrame({
    "Employee_id": [101, 102, 103, 105],
    "Salary": [30000, 40000, 35000, 45000]
})

# pd.merge(left, right, on="common_column") syntax

result = pd.merge(employees,salaries,on= "Employee_id",left_index= False,right_index=False)
print(result)

# inner join
res_inner = pd.merge(employees, salaries, on= "Employee_id",how= "inner")

# left join
res_left = pd.merge(employees,salaries,on = "Employee_id",how = "left")

# result = pd.merge(
#     employees,
#     salaries,
#     on="Employee_ID",
#     how="right"
# )

# result = pd.merge(
#     employees,
#     salaries,
#     on="Employee_ID",
#     how="outer"
# )

#  if the common column names have different names then we use 
# resul = pd.merge(
#     employees,
#     salaries,
#     left_on="Employee_ID",
#     right_on="ID"
# )

students = pd.DataFrame({
    "Student_ID": [1, 2, 3, 4, 5],
    "Name": ["Ram", "Sita", "Hari", "Gita", "Mina"],
    "Class": ["A", "B", "A", "C", "B"]
})

marks = pd.DataFrame({
    "Student_ID": [1, 2, 3, 6],
    "Marks": [85, 90, 75, 88]
})

# Try these exercises:
# 1. Perform an inner join using Student_ID.
result_new = pd.merge(students,marks,on= "Student_ID",how= "inner")
print(result_new)

# 2. Perform a left join.
res_left = pd.merge(students,marks, on= "Student_ID",how= "left")
print(res_left)

# 3. Perform a right join.
res_right = pd.merge(students, marks, on="Student_ID", how= "right")
print(res_right)

# 4. Perform an outer join.
res_outer = pd.merge(students, marks, on="Student_ID", how= "outer")
print(res_outer)

# 5. Perform a left join and store the result in student_results.
student_result = pd.merge(students,marks, on= "Student_ID",how= "left")
print(student_result)

# 6. Display the shape of student_results.
print(student_result.shape)


