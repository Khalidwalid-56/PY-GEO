import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D







print("****************************************")




#             valeus , 100 shot
x= np.linspace(-5,5,100)
print("x",x)

#            range,100 shot
y= np.linspace(-5,5,100)
print("y",y)
 #              import all valeus between x,y
x,y = np.meshgrid (x,y)

print("NEW X" ,x)
print("NEW Y", y)

z = np.sin(np.sqrt(x**2 + y**2))
print("z:" ,z)


# 3D plot drawing

fig = plt.figure(figsize =( 10,8))

ax = fig.add_subplot(111,projection="3d")
                           #viridis
ax.plot_surface(x,y,z,cmap='plasma' , edgecolor= 'k' , alpha=0.8)
ax.set_title('3D serface plot')
ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_zlabel('Z Axis')
plt.show()




