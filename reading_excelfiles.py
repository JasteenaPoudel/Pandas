

# Use your existing employees.xlsx file.

# Part A — Basic reading
# 1. Read employees.xlsx into a DataFrame named df.
# 2. Display the first five rows.
# 3. Display the shape of the DataFrame.
# 4. Display all column names.

import pandas as pd
df = pd.read_csv("employees.csv")
df.to_excel("employees.xlsx",index = False)
df = pd.read_excel("employees.xlsx")
print(df.head(5))
print(df.shape)
print(df.columns)


# Part B — Excel-specific parameters
# 5. Read the first three employees using nrows.
print(pd.read_excel("employees.xlsx",nrows = 3))

# 6. Read only the Name, Department, and Salary columns using usecols.
print(pd.read_excel("employees.xlsx",
                     usecols=["Name","Salary"]))

# 7. Read the Excel file and set Name as the index using index_col.
print(pd.read_excel("employees.xlsx",index_col="Name"))

# 8. Read the Excel file using sheet_name="Sheet1".
print(pd.read_excel("employees.xlsx",sheet_name= "sheet1"))

# Part C — Combining parameters
# 9. Read only the first four employees and select only Name and Salary.
print(pd.read_excel("employees.xlsx",usecols=["Name","Salary"]).head(4))

# 10. Skip the first two data rows and read the remaining employee records.
print(pd.read_excel("employees.xlsx",skiprows=[1,2]))