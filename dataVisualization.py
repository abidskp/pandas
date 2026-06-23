import pandas as pd
from matplotlib import pyplot as plt
df = pd.read_csv("E:\Abid\Pandas\dataset\company.csv", nrows=6)
plt.plot(df['Company'],df['Department'])
# plt.plot(df['company'],df['Operations'])

plt.show()
print(df)