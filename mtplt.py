# 

# import numpy as np
# import matplotlib.pyplot as plt

# x= np.linspace(-5,5,100)
# y = x**3 + 2
# plt.plot(x,y,label = "f(x) = x**3+2")
# plt.axhline(0,color = "black")
# plt.axvline(0,color = "black")
# plt.title("Graph of f(x) = x**3+2 on [-5,5]")
# plt.xlabel("x")
# plt.ylabel("f(x)")

# plt.legend()

# plt.grid(True)

# plt.show()



import matplotlib.pyplot as plt

friends = ['Sanam','Sijan','Agrash']
crushes = [20,4,9999]

fig, ax = plt.subplots(figsize = (8,5))
colors = ['#ff6b6b','#4dadf7','#ffd43b']
bars = ax.bar(friends,crushes,color = colors,edgecolor = 'black')

ax.set_yscale('log')

ax.set_title("Number of crushes per friend",fontsize = 14,fontweight = 'bold',pad = 15)
ax.set_xlabel("Friends",fontsize = 12)
ax.set_ylabel("Number of Crushes(Log-Scale)",fontsize = 12)
ax.grid(axis='y',linestyle = '--',alpha = 0.7)

for bar in bars:
    height = bar.get_height()
    ax.annotate(f'{height}',xy= (bar.get_x() + bar.get_width()/2, height),
                xytext=(0,3),textcoords="offset points",
                ha = 'center',va = 'bottom', fontsize = 10,fontweight = 'bold')
    

plt.tight_layout()
plt.show()


