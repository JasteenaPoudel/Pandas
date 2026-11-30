import pandas as pd

employes = pd.DataFrame({
    "Name":["Ranny","Sammy","Tommy"],
    "Age" : [22,21,23]
})

department = pd.DataFrame({
    "Department": ["IT","HR","Finance"],
    "Location": ["Kathmandu","Pokhara","Butwwal"]
})

salaries = pd.DataFrame({
    "Name": ["Ranny","Sammy","Tommy"],
    "Salary": [30000,32000,40000]
})

with pd.ExcelWriter("company_data.xlsx") as writer:
    employes.to_excel(writer, sheet_name="Employees",index= False)
    department.to_excel(writer,sheet_name="Department",index=False)
    salaries.to_excel(writer,sheet_name="Salaries",index = False)

df = pd.read_excel("company_data.xlsx",sheet_name="Employees")
print(df)

all_sheets = pd.read_excel(
    "company_data.xlsx",sheet_name=None
)

print(all_sheets)

employees_df = all_sheets["Employees"]
department_df = all_sheets["Department"]
salaries_df = all_sheets["Salaries"]

print(employees_df)

for sheet, data in all_sheets.items():
    print("Sheet:", sheet)
    print(data)

# for adding a new worksheet
new_data = pd.DataFrame({
    "Project" : ["Website","Mobile App"],
    "Satatus": ["Completed","pending"]

})

with pd.ExcelWriter("company_data.xlsx", mode = "a",engine= "openpyxl") as writer:
    new_data.to_excel(writer,sheet_name="Projects",index= False)

# for replacing

with pd.ExcelWriter("company_data.xlsx",mode = "a",engine= "openpyxl",if_sheet_exists="replace") as writer:
    new_data.to_excel(writer,sheet_name="Projects",index=False)

# 6. Practice exercises
# Create a new Python file named multiple_sheets.py.

# Part A — Creating worksheets
# 1. Create three DataFrames: students, teachers, and courses.
# 2. Write all three into one Excel workbook named college.xlsx.
# 3. Give each DataFrame its own worksheet.
# Part B — Reading worksheets
# 4. Read only the Students worksheet.
# 5. Read all worksheets using sheet_name=None.
# 6. Print the names of all worksheets using a loop.
# 7. Display the Teachers DataFrame from the dictionary.
# Part C — Updating worksheets
# 8. Create a new DataFrame named results.
# 9. Add it as a new worksheet named Results to the existing workbook.
# 10. Replace the existing Results worksheet with updated data.

