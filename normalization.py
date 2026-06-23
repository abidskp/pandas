import pandas as pd
df = pd.DataFrame({
    "Name": ["John","Kamal","Marn","Nawab"],
    "Age" : [23,43,40,33],
    "City" : ["Lahore","Dubai","Karachi","Sialkot"],
    "Salary": [10000,14000,12000,18000]
})
print(df)
#  min max normalization
df["Norm"] = (
    (df["Salary"]-df["Salary"].min()) / 
    (df["Salary"].max()-df["Salary"].min())
              )
print(df)

# max normalization
df["Norm1"] =df["Salary"] / df["Salary"].max()
print(df)
