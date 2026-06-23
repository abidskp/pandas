import pandas as pd
# handling all missing values in one go
# we will write all the 
df = pd.read_csv("E:\\abid\pandas\\dataset\\Employes.csv",na_values=['N.A', 'Not Available','N/A'])
print(df)