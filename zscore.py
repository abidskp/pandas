import pandas as pd
df = pd.DataFrame({
    "Name": ["John","Kamal","Marn","Nawab"],
    "Age" : [23,43,40,33],
    "City" : ["Lahore","Dubai","Karachi","Sialkot"],
    "Salary": [10000,14000,12000,18000]
})
print(df)

# Zscore tells How far a value is from the average
df["Zscore"] =(
    (df["Salary"]-df["Salary"].mean())/
    (df["Salary"].std())
    )
# Standard daviation of salary column
df["STD"] = df["Salary"].std()
print(df)