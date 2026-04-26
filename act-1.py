import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[3,5,7,8,6]
plt.plot(x,y,marker="o",color="red",linestyle="--")
plt.title("my first graph")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.legend()
plt.show()