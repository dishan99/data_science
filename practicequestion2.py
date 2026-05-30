# import numpy as np

# arr = np.random.rand(3,3)
# print(arr)

# import numpy as num

# arr = num.arange(1,11)
# print(arr)

# arr[:3] = 0
# print("\nAfter broadcasting first three element to 0\n")
# print(arr)

# result = arr/arr
# print("\nAfter broadcasting the division of array by itself\n")
# print(result)


# import numpy as np
# arr = np.random.randint(1,10,(3,3))
# print(arr)

# sumarray = np.sum(arr)
# print(sumarray)

# row_wise = np.sum(arr,axis=1)
# print("Sum of row wise : ",row_wise)
# column_wise = np.sum(arr,axis=0)
# print("Sum of column wise : ",column_wise)

import numpy as np
A = np.array([[1,2],[3,4]])

B = np.array([[5,6],[7,8]])

result = np.dot(A,B)

print("Matrix A : ")
print(A)
print("Matrix B : ")
print(B)
print("Result : ")
print(result)
