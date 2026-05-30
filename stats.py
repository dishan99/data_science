import numpy as np
import pandas as pd

# data = [10,20,30,40,50,60]

# mean = np.mean(data)
# median = np.median(data)
# variance = np.var(data)

# print("Mean is : ",mean)
# print("Median is : ",median)
# print("Variance is : ",variance)

# x = [1,2,3]
# mean = np.mean(x)
# deviation = x - mean
# squared_deviation = deviation**2
# variance = np.mean(squared_deviation)
# standard_deviation = np.sqrt(variance)



x = [10,20,30,40,50]
y = [15,15,35,45,55]

# matrix = np.cov(x,y)
# covariance = matrix[0,1]
# print(matrix)
# print(covariance)


# df = pd.DataFrame({'x': x, 'y': y})
# df.head()
# df.describe()
# print(df.describe())


cof = np.corrcoef(x,y)
print(cof)



