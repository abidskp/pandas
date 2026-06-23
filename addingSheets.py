import pandas as pd
df_cost = pd.DataFrame({
    'Category':["Computer","Mobile","Laptop"],
    'Unit' : [10,21,13],
    'Cost': [5000,4000,3000]
})

df_reveneu = pd.DataFrame({
    'Category':["Computer","Mobile","Laptop"],
    'Unit' :[10,21,13],
    'Revenue':[100,140,300]
})
print(df_cost)
print(df_reveneu)

# with pd.ExcelWriter("Cost_Revenue.xlsx") as writer:
#     df_cost.to_excel(writer,sheet_name = "cost")
#     df_reveneu.to_excel(writer, sheet_name = "revenue")

with pd.ExcelWriter("report.xlsx")as writer:
    df_cost.to_excel(writer,sheet_name="cost")
    df_reveneu.to_excel(writer,sheet_name="revenue")