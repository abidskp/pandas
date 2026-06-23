import pandas as pd
df = pd.DataFrame({
    "Name": ["Amit","Ria"],
    "Age": [12,34]
})
print(df)

# list to Dataframe 
df =pd.DataFrame([[1,2],[3,4]], columns=["A","B"])
print(df)

df = pd.DataFrame([[1,2,3],[4,5,6]], columns=["A","B","C"])
print(df)

