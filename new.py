import pandas as pd
df = pd.DataFrame({
    "Name" : ["Akmal", "Babar","Kamal","Moon"],
    "Age" : [23,25,34,31],
    "City" : ["Lahore", "Karachi", "Peshawar", "Pindi"]
})
print(df.loc[[0,2],["Name","Age"]])
print()
print(df.loc[df["Age"]>25,["Name","Age"]])

print(df.loc[df["Age"]>32,["Name","Age"]])

print(df.loc[(df["Age"]>30) &
             (df["City"]=="Pindi")
             ])

print(df.loc[(df["Name"]=="Akmal") & (df["City"]=="Lahore")])

df = df.loc[0, "Age"]=32
print(df)