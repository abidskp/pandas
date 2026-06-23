import pandas as pd
df = pd.read_csv(("E:\Abid\Pandas\dataset\\Employes.csv"))
# to count number of times a value appears
print(df["Department"].value_counts())