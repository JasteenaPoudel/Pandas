import pandas as pd

df1 = pd.DataFrame({
    "Name" : ["Ram","Sita","Hari"],
    "Age" : [20, 21,22]
})

df2 = pd.DataFrame({
    "Name": ["Gita","MIna","Rohan"],
    "Age" : [19, 20, 23]
})

#  we have to cpmbine these two df

# so we __doc__

result = pd.concat([df1,df2])
print(result)

#  to maintain the index properly we could use
result = pd.concat([df1,df2], ignore_index= True)
print(result)

# axis = 0 combines df row wise (by deafult)(vertically)
# axis = 1 combined df column wise (horizontally)

res = pd.concat([df1, df2], axis=1)
print(res)

#  for practice
import pandas as pd

df11 = pd.DataFrame({
    "Employee": ["Aarav", "Nisha", "Rohan"],
    "Age": [23, 25, 24],
    "Department": ["IT", "HR", "Finance"]
})

df22 = pd.DataFrame({
    "Employee": ["Priya", "Kiran", "Anita"],
    "Age": [22, 26, 23],
    "Department": ["Marketing", "IT", "HR"]
})

# Your five questions
# 1. Combine df1 and df2 using concat().
# 2. Combine them with a continuous index.
# 3. Combine them horizontally using axis=1.
# 4. Combine them vertically and store the result in all_employees.
# 5. Display the shape of all_employees.

res_df = pd.concat([df11,df22])
print(res_df)

res_index_Df = pd.concat([df11,df22],ignore_index= True)
print(res_index_Df)

res_axis_df = pd.concat([df11,df22],axis=1)
print(res_axis_df)

all_employees = pd.concat([df11,df22],axis= 0)
print(all_employees)

print(all_employees.shape)


