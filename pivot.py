import pandas as pd

df = pd.DataFrame({
    "Product": ["Pen","Book","Pen","Book","Pen","Book"],
    "Month":["Jan","Jan","Feb","Feb","Jan","Feb"],
    "sales": [100, 200, 150, 250,  120, 180]
})

pivot = pd.pivot_table(
    df,
    index = "Product",
    columns= "Month",
    values= "sales",
    # aggfunc= "sum",
    aggfunc= "mean"  # Average
    # aggfunc= "count" # Count values
    # aggfunc= "max"   # Maximum
    # aggfunc= "min"   # Minimum

)

print(pivot)

# practice set

df = pd.DataFrame({
    "Department": ["IT", "HR", "IT", "HR", "Finance", "IT"],
    "Gender": ["Male", "Female", "Female", "Male", "Female", "Male"],
    "Salary": [30000, 25000, 35000, 28000, 40000, 32000]
})

# Create a pivot table showing the total salary for each department.

pivott = pd.pivot_table(df, columns= "Department",  values = "Salary", aggfunc="sum")
print(pivott)


# Create a pivot table showing the average salary for each department.

avg_salary = pd.pivot_table(df,columns="Department", values= "Salary", aggfunc="mean")
print(avg_salary)


# Create a pivot table with Department as the rows, Gender as the columns, and Salary as the values. Calculate the average salary.
salary_pivot = pd.pivot_table(df, index= "Department", columns= "Gender", values= "Salary", aggfunc= "mean")



# Store the result of question 3 in a variable named salary_pivot and print its shape.
print(salary_pivot.shape)


