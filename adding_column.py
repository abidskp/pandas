import pandas as pd
df = pd.read_excel('Cost_Revenue.xlsx')
df["Tax"] = df['Cost'] * 0.05
df.to_csv("Cost_Revenue_WithTax1.csv", index=False)
print(df) 