import pandas as pd
df = pd.DataFrame({
    "Cities" : ["Lahore","Karachi","Peshawar", "Quetta","Lahore"],
    "Product" : ["Laptop","Mobile","Mobile","Laptop","Mobile"],
    "Sales" : [10000,15000,32000,25000,31000],
    "Quantity": [4,2,7,8,9]
})
print(df.groupby("Cities")["Sales"].sum().sort_values(ascending=False))

print(df.groupby("Product")["Sales"].sum().sort_values(ascending=True)) 