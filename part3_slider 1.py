# import matplotlib.pyplot as plt
# from matplotlib.widgets import Slider

# fig,ax=plt.subplots()
# fig.subplots_adjust(bottom=0.25)

# slider_ax=fig.add_axes([0.2,0.1,0.6,0.04])
# angle_slider=Slider(slider_ax,"Angle",5,85,valinit=45)
# def on_change(value):
#     print("Slider is now ",value)

# angle_slider.on_changed(on_change)
# plt.show()


import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.25)
ax.set(xlim=(0, 1.2), ylim=(0, 1.2))
ax.set_aspect("equal")
barrel, = ax.plot([0, 1], [0, 0], linewidth=5)     # a line, created once

angle_slider = Slider(fig.add_axes([0.2, 0.1, 0.6, 0.04]), "Angle", 5, 85, valinit=45)

def on_change(value):
    th = np.radians(value)
    barrel.set_data([0, np.cos(th)], [0, np.sin(th)])   # move the line
    fig.canvas.draw_idle()                              # ask for a redraw

angle_slider.on_changed(on_change)
on_change(45)                                           # draw the starting picture
plt.show()
