import pandas as pd
df = pd.read_csv(("E:\Abid\Pandas\dataset\\ecommerce_sales_data.csv"))
# df = pd.read_csv('/dataset/ecommerce_sales_data.csv')

print(df.head())
print(df.tail())

print("Dsesribe command")
print(df.describe)

print("Columns Command")
print(df.columns)

