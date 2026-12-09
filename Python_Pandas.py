# Pandas:
import pandas as pd
S = pd.Series([10, 20, 30, 40, 50])
print(S)
S1 = pd.Series([1, 20, 'abc'])
print(S1)
print(S.dtype)
print(S.values)
print(S.index)
print(S.name)
S.name = "Numbers"
print(S)
# Indexing :
print(S[0])
print(S[0:2])
print(S[2:4])
# iloc = location based indexing
S.iloc[3]
S.iloc[[1, 3, 4]]
S.name = "Calories"
print(S)
index = ["apple", "banana", "grapes", "orange", "strawberry"]
S.index = index
print(S)
S['grapes']
# loc = label based indexing
print(S.loc['grapes'])
print(S.loc[['grapes', 'apple']])
# In loc your start & stop value both are included in the output
print(S['banana':'orange'])
fruit_protein = {
    "Avacado" : 2.0,
    "Guava" : 2.6,
    "Blackberries" : 2.0,
    "Oranges" : 0.9,
    "Banana" : 1.1,
    "Apples" : 0.3,
    "Kiwi" : 1.1,
    "Promegranate" : 1.7,
    "Mango" : 0.8,
    "Cherries" : 1.0
}
S2 = pd.Series(fruit_protein, name = "protein")
print(S2)
# conditional selection:
print(S2 > 1)
print(S2[S2 > 1])
# Logical operators:
print(S2[(S2 > 0.5) & (S2 < 2)])    # AND
print(S2[(S2 > 0.5) | (S2 <= 2)])   # OR
print(S2[~(S2 > 1)])
# Modifying the series:
S2["Mango"] = 2.8
print(S2)
# Data frame:
data = {
    "name" : ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age" : [25, 30, 35, 29, 25, 33],
    "Department" : ["HR", "IT", "Finance", "IT", "HR", "Finance"],
    "Salary" : [50000, 60000, 70000, 80000, 50000, 75000]
 }
print(data)
df = pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.tail(3))
# loc & iloc:
print(df.iloc[1:3])
print(df.loc[1:3 , ["Age" , "Department"]])
print(df.iloc[1:3 , :2])  # rows , columns
print(df["Age"])
print(df[["Age", "Department"]])
print(df.drop("Age", axis = 1))
print(df.drop("Age", axis = 1, inplace = True))
print(df.shape)
print(df.info())
print(df.describe())
# Board Casting:
df["Salary"] = df["Salary"] + 5000
print(df["Salary"])
# Renaming the columns:
df.rename(columns = {"Department": "Dept"}, inplace = True)
print(df)
print(df["Dept"].unique())
print(df["Dept"].value_counts())
df["Promoted salary"] = df["Salary"]*10
print(df)
# Data Cleaning:
print(df.isnull().sum())
print(df.dropna()) 
print(df.dropna(how = "any"))  # any row that any null value
print(df.dropna(how = "all"))  # if all the values in any row are null then we dropped
# Duplicates:
df_dup = df[df.duplicated()]
print(df_dup)
df = df.drop_duplicates()
print(df)
# Invalid values:
# Lambda = python
df["Promoted salary"] = df["Promoted salary"].apply(lambda x : x/10 if x>65000 else x)
print(df)
# Joins & Merges:
department_info = {
    "Department" : ["HR", "IT", "Finance"],
    "Location" : ["New York", "San Francisco", "Chicago"],
    "Manager" : ["Laura", "steve", "Nina"]
}
df2 = pd.DataFrame(department_info)
print(df2)
# Concat:
print(pd.concat([df, df2]))
print(pd.concat([df, df2], axis = 1))


