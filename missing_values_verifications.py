import pandas as pd
df = pd.read_csv("E:\Abid\Pandas\dataset\\Employes.csv")

# True = missing values
# False = value present
print(df.isnull())
