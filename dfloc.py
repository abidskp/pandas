import pandas as pd
df =pd.DataFrame({
    "Name" : ["Akmal","Man","Faisal","Rana"],
    "Dept" : ["IT","HR","Admin","Accounts"],
    "Age" : [23,43,34,23],
    "City" : ["Lahore","Karachi","Peshawar","Kasur"],
    "Position": ["1st", "2nd", "3rd", "4th"],
    "Salary": [8000,10000,9000,12000]

})
print(df.loc[
    (df["Age"]<=35) |
    (df["City"]=="Lahore"),["Age","Name","Salary"]])
# print(df.loc[[0,2], ["Name","Age"]])

# update salary to 30000 where dept is IT

df.loc[df["Dept"] == "HR", "Salary"] = 50000
print(df)