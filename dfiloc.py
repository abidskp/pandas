import pandas as pd
df = pd.DataFrame({
    "Name": ["John","Kamal","Marn","Nawab"],
    "Age" : [23,43,40,33],
    "City" : ["Lahore","Dubai","Karachi","Sialkot"],
    "Salary": [10000,14000,12000,18000]
})
# print(df.loc[(df["Age"] >= 35),["Age","City"]])
print(df)

# df["Age"] = df["Age"].apply(lambda x: x+10)
# df["Name"] =  df["Name"].apply(str.upper)
# df["AgeGroup"] = df["Age"].apply(lambda x: "Young" if x < 43 else "Senior" )
# print(df["Age"])
# print(df["Name"])
# print(df["AgeGroup"])
# df["Age"] =df["Age"].apply(lambda x: "Young" if x<30 else "Senior")
# ========================================================================

# df["Salary_normalized"] = df["Salary"] / df["Salary"].max()

# df["Norm"] = (
#     (df["Salary"] - df["Salary"].min()) /
#     (df["Salary"].max() - df["Salary"].min())
# )
df["Norm"]=(
    (df["Salary"]-df["Salary"].min()) /
(df["Salary"].max()-df["Salary"].min())
)
print(df)