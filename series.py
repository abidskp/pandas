import pandas as pd
s = pd.Series([10,20,30,40])
print(s)

# series with customisex index 
s1 = pd.Series([10,20,30,40], index=["a","b","c","d"])
print(s1)
s1 = pd.s