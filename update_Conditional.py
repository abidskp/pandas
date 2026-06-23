import pandas as pd
df = pd.DataFrame({
    "Name" : ["Akmal","Man","Faisal","Rana"],
    "Dept" : ["IT","HR","Admin","Accounts"],
    "Age" : [23,43,34,23],
    "City" : ["Lahore","Karachi","Peshawar","Kasur"],
    "Position": ["1st", "2nd", "3rd", "4th"],
    "Salary": [8000,10000,9000,12000]

})
df.loc[df["Age"] > 40, "Salary"] = 500000
print(df)