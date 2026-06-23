import pandas as pd
# excel dataset 
# df = pd.read_excel("E:\Abid\Pandas\dataset\Cola.xlsx")
# # print(df)
# print(df)

# # json dataset 
# df = pd.read_json("train.json")
# print(df.describe)

# csv dataset 
df = pd.read_csv("E:\Abid\Pandas\dataset\\Employes.csv", sep=",")  
print(df.info())
print(df.shape)
print(df.describe())
print(df)