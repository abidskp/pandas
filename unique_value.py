import pandas as pd
df = pd.read_csv(("E:\Abid\Pandas\dataset\\Employes.csv"))
print(df["Department"].unique())
print(df.describe())