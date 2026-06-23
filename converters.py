# Converters are used to convet vlues from the datafile
# import pandas as pd

# def customconverter(sal):
#     if sal == "37094":
#         return "10000"
#     return sal

# df = pd.read_csv("E:\\Abid\Pandas\\dataset\\company.csv", nrows=10,
#                  converters={'Salary':customconverter})
# print(df)

# ==========================================================================
# import pandas as pd
# # converter function
# def csutomconverter(dept):
#     if dept =='HR':
#         return 'HR1'
#     return dept

# df = pd.read_csv("E:\\Abid\Pandas\\dataset\\company.csv", nrows=10,
#                  converters={'Department':csutomconverter})
# print(df)
# =============================================================================
import pandas as pd
# to change the name from Dell to Del
# def customconverter(comp):
#     if comp == "Dell":
#         return "Del"
#     return comp
# df = pd.read_csv("E:\\Abid\Pandas\\dataset\\company.csv", nrows=10,
#                  converters={'Company':customconverter})
# print(df)

# # ==========================================================================
# import pandas as pd
# # to upper case 
# df = pd.read_csv("E:\\Abid\Pandas\\dataset\\company.csv", nrows=10,
#                  converters={'Name': lambda x: x.upper()})
# print(df)
# ============================================================================
import pandas as pd

# def customconverter(sal):
#     if sal == "69948":
#         return "10000"
#     return sal

df = pd.read_csv("E:\\Abid\Pandas\\dataset\\company.csv", nrows=10,
                 converters={'Company': lambda x: x.upper()})
print(df)