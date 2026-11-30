import pandas as pd

df = pd.DataFrame({
    "Department" : ["IT","HR","IT","HR","Finance","IT"],
    "Gender": ["Male","female","Male","female","female","Male"]
})

result = pd.crosstab(df["Department"], df["Gender"])
print(result)

# Using the same df, try:
# 1. Create a crosstab with Department as rows and Gender as columns.


# 2. Add row and column totals using margins=True.
res = pd.crosstab(df["Department"],df["Gender"],margins= True)
print(res)

# 3. Create a crosstab showing the proportion of each gender within each department using normalize="index".

re = pd.crosstab(df["Department"],df["Gender"],normalize= "index")
print(re)