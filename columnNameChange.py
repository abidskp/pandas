import pandas as pd
df = pd.read_csv("E:\\abid\pandas\\dataset\\Employes.csv",nrows=10, names=["ID", "Emp Name", "Age", "Department"], header=1)
print(df)
