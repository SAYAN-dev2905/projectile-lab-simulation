# import matplotlib.pyplot as plt

# fig = plt.figure(figsize=(7, 6))
# ax = fig.add_subplot(projection="3d")
# ax.set(xlim=(0, 50), ylim=(0, 50), zlim=(0, 50),
#        xlabel="x (m)", ylabel="y (m)", zlabel="height (m)")
# ax.set_box_aspect((1, 1, 1))
# plt.show()

import numpy as np
import matplotlib.pyplot as plt
from model import simulate
from matplotlib.animation import FuncAnimation

r=simulate(20,50,k=0.003)
phi=np.radians(30)
wind = 1.5                                       # sideways acceleration, m/s^2
X=r["xs"]*np.cos(phi)
Y = r["xs"] * np.sin(phi) + 0.5 * wind * r["ts"]**2
Z=r["ys"]

fig=plt.figure(figsize=(7,6))
ax=fig.add_subplot(projection="3d")
ax.plot(X,Y,Z,color="tab:blue")
ax.plot(X,Y,np.zeros_like(Z),color="gray",linestyle="--")
L=max(X.max(),Y.max(),Z.max())*1.1
ax.set(xlim=(0,L),ylim=(0,L),zlim=(0,L),xlabel="x (m)",ylabel="y (m)",zlabel="height(m)")
ax.set_box_aspect((1,1,1))
print("distance from origin:", np.hypot(X[-1], Y[-1]), "  range from model:", r["range"])

trail,=ax.plot([],[],[],color="tab:blue")
ball,=ax.plot([],[],[],"o",color="tab:red",markersize=9)
shadow,=ax.plot([],[],[],"o",color="gray",markersize=5)

def update(i):
    ax.view_init(elev=25, azim=-60 + 0.4 * i)
    trail.set_data(X[:i+1],Y[:i+1]); trail.set_3d_properties(Z[:i+1])
    ball.set_data([X[i]],[Y[i]]); ball.set_3d_properties([Z[i]])
    shadow.set_data([X[i]],[Y[i]]); shadow.set_3d_properties([0])
    return trail,ball,shadow
frames = list(range(0, len(X), 4)) + [len(X) - 1]
ani = FuncAnimation(fig, update, frames=frames, interval=20, blit=False)
plt.show()
