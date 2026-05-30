import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# x = np.array([1,2,3,4,5,6,7])
# y = np.array([1,3,5,4,6,8,9])

# x_bar = sum(x)/len(x)
# y_bar = sum(y)/len(y)

# n = len(x)
# cov_sum = 0
# for i in range(n):
#     cov_sum += (x[i] - x_bar) * (y[i] - y_bar)

# covariance = cov_sum/(n-1)
# print(f"Covariance: {covariance}")

# var_x_sum = 0
# for i in range(n):
#     var_x_sum += (x[i] - x_bar)**2

# variance_x = var_x_sum/(n-1)
# print(f"Variance of x: {variance_x}")

# var_y_sum = 0
# for i in range(n):
#     var_y_sum += (y[i] - y_bar)**2

# variance_y = var_y_sum/(n-1)
# print(f"Variance of y: {variance_y}")

# mean_x = sum(x)/len(x)
# mean_y = sum(y)/len(y)

# cov_sum = 0
# for i in x:
#     cov_sum += (i - mean_x) * (i - mean_x)
# cov_xx = cov_sum/(len(x)-1)
# print(f"Mean of x: {mean_x}")
# print(f"Covariance of x with itself: {cov_xx}")

# cov_sum1 = 0
# for i in y:
#     cov_sum1 += (i - mean_y) * (i - mean_y)

# cov_yy = cov_sum1/(len(y)-1)
# print(f"Mean of y : {mean_y}")
# print(f"Covariance of y : {cov_yy}")

# df = pd.DataFrame({
#     'x' : [1,2,3,4,5,6,7],
#     'y' : [2,3,5,4,6,8,9]
# })
# print("Dataframe : \n")
# print(df)

# df.plot(
#     x = 'x',
#     y = 'y',
#     kind = 'line',
#     marker = 'o',
#     figsize = (8,5)
# )

# x_mean = df['x'].mean()
# y_mean = df['y'].mean()

# plt.xlabel("x values")
# plt.ylabel("y values")
# plt.title("Graph of DataFrame")
# plt.grid(True)
# plt.show()

# cov_xx = ((df['x']- x_mean)*(df['x']-x_mean).sum()/len(df)-1)

# cov_yy = ((df['y']- y_mean)*(df['y']-y_mean).sum()/len(df)-1)

# cov_xy = ((df['x']-x_mean)*(df['y']-y_mean).sum()/len(df)-1)

# # print(cov_xx)
# # print(cov_yy)
# # print(cov_xy)

# row_wise = df.sum(axis=1)
# print(row_wise)


# x=np.array([1,2,3,4,5,6,7])
# y=np.array([2,3,5,4,6,8,9])
# def make_df(x,y):
#     x_mean=np.mean(x)
#     y_mean=np.mean(y)
#     df=pd.DataFrame({
#     'x':x,
#     'y':y,
#     'x-x_mean':x- x_mean,
#     'y-y_mean':y- y_mean.round(2),
#     '(x-x_mean)(y-y_mean)':(x-x_mean)*(y-y_mean)
# })
#     df.loc['sum']=df.sum()
#     return df
# print(make_df(x,y))

# def make_df(x,y) :
#     x_mean = np.mean(x)
#     y_mean = np.mean(y)
#     x_minus_x_mean = x - x_mean
#     y_minus_y_mean = y - y_mean
#     df = pd.DataFrame({
#         'x': x,
#         'y': y,
#         'x-x_mean': (x_minus_x_mean).round(2),
#         'y-y_mean': (y_minus_y_mean).round(2),
#         '(x-x_mean)(y-y_mean)': (x_minus_x_mean * y_minus_y_mean).round(2)
#     })
#     df.loc['sum'] = df.sum()
#     return df
# print(make_df(x,y))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
x = np.array([1,2,3,4,5,6,7])
y = np.array([2,3,5,4,6,8,9])
x_minus_x_mean = x - np.mean(x)
y_minus_y_mean = y - np.mean(y)
contributions = x_minus_x_mean * y_minus_y_mean

cov_xy = np.sum(contributions) / (len(x) - 1)
print("Covariance :", cov_xy)
plt.axhline(np.mean(y), color='r', linestyle='--', label='Mean of y')
plt.axvline(np.mean(x), color='g', linestyle='--', label='Mean of x')
for xi,yi in zip(x,y):
    plt.plot([xi, xi], [np.mean(y), yi], color='blue', linestyle='--')

for xi, yi in zip(x, y):
    plt.plot([xi, xi], [np.mean(y), yi], color='blue', linestyle='--')

for xi,yi,contributioni in zip(x,y,contributions):
    plt.text(xi,yi,f"({xi-np.mean(x)}*{(yi-np.mean(y)).round(2)})")

plt.grid(True)
plt.scatter(x,y)

plt.legend()
plt.show()