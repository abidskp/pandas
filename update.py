import pandas as pd
df = pd.DataFrame({
    "Name" : ["Akmal","Man","Faisal","Rana"],
    "Dept" : ["IT","HR","Admin","Accounts"],
    "Age" : [23,43,34,23],
    "City" : ["Lahore","Karachi","Peshawar","Kasur"],
    "Position": ["1st", "2nd", "3rd", "4th"],
    "Salary": [8000,10000,9000,12000]

})
df.loc[:,"Salary"] = 30000
print(df)
