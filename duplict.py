import pandas as pd
df = pd.read_csv(("E:\Abid\Pandas\dataset\\Employes.csv"))
print(df.duplicated())
print(df.duplicated().sum())