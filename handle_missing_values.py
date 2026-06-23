import pandas as pd
df = pd.read_csv("E:\Abid\Pandas\dataset\\Employes.csv", na_values=[""," ","NA"])
print(df.head())