# 6. Practice exercises
# Create a new Python file named multiple_sheets.py.

# Part A — Creating worksheets
# 1. Create three DataFrames: students, teachers, and courses.
# 2. Write all three into one Excel workbook named college.xlsx.
# 3. Give each DataFrame its own worksheet.

import pandas as pd

students  = pd.DataFrame({
    "Name" : ["Sila","rammy","John"],
    "Age" : [16, 18,15]
})
teachers = pd.DataFrame({
    "Subject":["Physics","Chemistry","Bio"],
    "Professors":["Harilal","Sapana","Jairam"]
})
courses = pd.DataFrame({
   "Department" : ["Science","HR","IT"],
   "Building" : [103, 105, 109]
})

with pd.ExcelWriter("college.xlsx") as writer:
 students.to_excel(writer, sheet_name="Students",index= False)
 teachers.to_excel(writer,sheet_name= "Teachers",index= False)
 courses.to_excel(writer,sheet_name= "Courses",index= False )





# Part B — Reading worksheets
# 4. Read only the Students worksheet.
# 5. Read all worksheets using sheet_name=None.
# 6. Print the names of all worksheets using a loop.
# 7. Display the Teachers DataFrame from the dictionary.

df = pd.read_excel("college.xlsx",sheet_name="Students")
print(df)

all_sheets = pd.read_excel("college.xlsx",sheet_name=None)
print(all_sheets)

students_df = all_sheets["Students"]
teachers_df = all_sheets["Teachers"]
courses_df = all_sheets["Courses"]
print(students_df)

for sheet, data in all_sheets.items():
 print("Sheets:",sheet)
 print(data)


# Part C — Updating worksheets
# 8. Create a new DataFrame named results.
# 9. Add it as a new worksheet named Results to the existing workbook.
# 10. Replace the existing Results worksheet with updated data.

results = pd.DataFrame({
    "Name": ["Ram", "Sita", "Hari"],
    "Marks": [85, 92, 78],
    "Status": ["Pass", "Pass", "Pass"]
})

with pd.ExcelWriter("college.xlsx", mode = "a",engine="openpyxl") as writer:
 results.to_excel(writer, sheet_name="Results", index=False)

updtaed_results = pd.DataFrame({
 "Name" : ["Ram","Sita","Hari"],
 "Marks" : [90, 95, 88],
 "Status" : ["pass","pass","pass"]
})

with pd.ExcelWriter("college.xlsx",mode="a",engine= "openpyxl", if_sheet_exists= "replace") as writer:
 updtaed_results.to_excel(writer,sheet_name="Results",index= False)