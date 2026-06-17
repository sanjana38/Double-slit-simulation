import numpy as np
import matplotlib.pyplot as plt
d=2
wavelen=2
i0=1
pi=3.14
lamb=1
x=np.linspace(-10,10,1000)
y=np.linspace(-10,10,1000)
X,Y=np.meshgrid(x,y)
slit1_x = -d/2
slit1_y=0
slit2_x = d/2
slit2_y=0
r1=np.sqrt((X-slit1_x)**2+(Y-slit1_y)**2)
r2=np.sqrt((X-slit2_x)**2+(Y-slit2_y)**2)
w1=np.cos(2*np.pi*r1/wavelen)
w2=np.cos(2*np.pi*r2/wavelen)
tw=w1+w2
I=tw**2
#theta=x/d
#I=np.cos(x)**2
#cosexp=np.cos(pi*d*(np.sin(theta))/lamb)
#i=i0*(cosexp)**2
plt.imshow(I,cmap="inferno")
plt.colorbar()
plt.title("double slit experiment")
plt.show()