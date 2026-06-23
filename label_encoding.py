import pandas as pd
df = pd.DataFrame()
df["Gender"] = ["Male","Female","Female","Male","Female"]
df["Gender_code"] = df["Gender"].map({
    "Male": 1,
    "Female": 0
    
})
print(df[["Gender","Gender_code"]])