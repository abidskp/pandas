import pandas as pd
df_employee = pd.read_csv("E:\Abid\Pandas\dataset\employes.csv")
df_company = pd.read_csv("E:\Abid\Pandas\dataset\company.csv")
# print(df_employee)
# print(df_company)
df_merged = pd.merge(df_company, df_company, on="ID" )
pd.set_option('display.max_columns', None)
print(df_merged[["ID","Salary_y"]])

df_merged.to_csv("merged_company_employee.csv", index=False) 