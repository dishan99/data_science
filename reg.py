import numpy as np
import matplotlib.pyplot as plt

x_train = [1,2]
y_train = [12,15]

x_train = np.array(x_train)
y_train = np.array(y_train)

for i in range(len(x_train)):
    print(f"x_train^{i} : {x_train[i]}")
    print(f"y_train^{i} : {y_train[i]}")
plt.scatter(x_train,y_train,c = 'r')
plt.xlabel('Semester')
plt.ylabel('No of crush')
plt.title('No of crush at eacch semester')



w = 2
b = 1


f_wb = np.zeros(len(x_train))
for i in range(len(x_train)):
    f_wb[i] = w*x_train[i] + b

# x = np.linspace(0,10,100)
# y = m * x + b
# plt.plot(x,y)
# plt.xlabel('x')
# plt.ylabel('y')
# plt.title('y = mx + b')
# plt.show()


