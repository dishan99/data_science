import pandas as pd
import numpy as np


data = np.arange(16).reshape(4,4)
df = pd.DataFrame(
    data,
    columns=['player','enemy','tree','house'],
    index=['x_position','y_position','scale','rotation']
)
print(df) 
print(df.loc['x_position'])
# df.loc['sum_position'] = df.loc['x_position'] + df.loc['y_position']
# print(df)

df.loc['sum_position'] = df.iloc[0] + df.iloc[1]
print(df)
print(df.transpose())

print(df.iloc[0:2][1:3])
# df.drop('sum_position', inplace=True)
# print(df)

# print(df.loc['y_position','Tree'])
print(df.iloc[1])
print(df.iloc[1:3,1:3])
print(df.loc[:,"player"])