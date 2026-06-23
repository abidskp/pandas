import pandas as pd
df = pd.read_csv("E:\Abid\Pandas\dataset\\Employes.csv")
# removes space between column names of datasets
df.columns = df.columns.str.strip()
print(df.columns)