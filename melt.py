import pandas as pd

df = pd.DataFrame({
    "Student" : ["Aarav","Nisha","Rohan"],
    "Math" : [85, 90, 78],
    "Science": [88, 92, 81]
})

print(df)


# 2. Your practice
# Using the same df, try these:
# 1. Use melt() to keep Student unchanged and turn Math and Science into rows.
# 2. Store the result in long_df, with the new columns named Subject and Marks.

long_df = df.melt(
    id_vars= "Student",
    var_name="Subject",
    value_name= "Marks"
)

print(long_df)

# 3. Melt only the Math column, keeping Student unchanged.
math_only = df.melt(
    id_vars="Student",
    value_vars=["Math"],
    var_name="Subject",
    value_name="Marks"
)

print(math_only)

# 4. In one sentence, explain the difference between pivot_table() and melt().
# pivot_table is used when we want dta in form of rows and columns to calculate any specific value while melt is used when we the dta in longer form keeping any variable constant 
