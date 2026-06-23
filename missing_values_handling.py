import pandas as pd
# to handle missing values, we use dictionary key value paier. NaN will be replaced with all missing values
# that are written in key value pair
df = pd.read_csv("E:\\abid\pandas\\dataset\\Employes.csv", na_values={
    'Name': ["Not Available"],
    'Age':[0]})
print(df)