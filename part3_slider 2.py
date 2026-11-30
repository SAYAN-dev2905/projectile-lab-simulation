import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from model import simulate

fig, ax=plt.subplots(figsize=(9,6))
fig.subplots_adjust(bottom=0.25)
ax.set(xlim=(0,50),ylim=(0,25),xlabel="x(m)",ylabel="y(m)")
ax.set_aspect("equal")
ax.axhline(0, color="black")
path,=ax.plot([],[],color="tab:blue")
info=ax.text(0.02,0.95,"",transform=ax.transAxes, va="top")

s_angle=Slider(fig.add_axes([0.15,0.15,0.7,0.04]),"Angle (deg)", 5, 85, valinit=45)
s_speed=Slider(fig.add_axes([0.15,0.10,0.7,0.04]),"Speed (m/s)", 5, 40, valinit=20)
s_drag=Slider(fig.add_axes([0.15,0.05,0.7,0.04]),"Drag k", 0, 0.02, valinit=0, valfmt="%.4f")

def redraw(_=None):
    r=simulate(s_speed.val, s_angle.val, k=s_drag.val)
    path.set_data(r["xs"],r["ys"])
    ax.set_xlim(0,max(10, r["range"]*1.1))
    ax.set_ylim(0,max(5,r["max_height"]*1.3))
    info.set_text(f"range {r['range']:.1f} m\nmax height {r['max_height']:.1f} m\nflight time {r['flight_time']:.2f} s")
    fig.canvas.draw_idle()

for s in (s_speed, s_angle, s_drag):
    s.on_changed(redraw)   
redraw()
plt.show()