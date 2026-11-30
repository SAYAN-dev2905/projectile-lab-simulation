import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, CheckButtons
from model import simulate
from matplotlib.animation import FuncAnimation

fig, ax=plt.subplots(figsize=(9,6))
fig.subplots_adjust(left=0.08, right=0.78, bottom=0.30)
ax.set(xlim=(0,50),ylim=(0,25),xlabel="x(m)",ylabel="y(m)")
ax.set_aspect("equal")
ax.axhline(0, color="black")
# path,=ax.plot([],[],color="tab:blue")
ghost, = ax.plot([], [], "--", color="gray")    ##
info=ax.text(0.02,0.95,"",transform=ax.transAxes, va="top")

check = CheckButtons(fig.add_axes([0.80, 0.60, 0.18, 0.12]), ["Compare:\nno drag"], [False])    ##
reset_btn = Button(fig.add_axes([0.82, 0.45, 0.14, 0.06]), "Reset")     ##
s_angle=Slider(fig.add_axes([0.15,0.15,0.7,0.04]),"Angle (deg)", 5, 85, valinit=45)
s_speed=Slider(fig.add_axes([0.15,0.10,0.7,0.04]),"Speed (m/s)", 5, 40, valinit=20)
s_drag=Slider(fig.add_axes([0.15,0.05,0.7,0.04]),"Drag k", 0, 0.02, valinit=0, valfmt="%.4f")

def redraw(_=None):
    stop_shot()
    r=simulate(s_speed.val, s_angle.val, k=s_drag.val)
    # path.set_data(r["xs"],r["ys"])
    xmax,ymax=r["range"],r["max_height"]
    if check.get_status()[0]:                                # is the box ticked?
        r0 = simulate(s_speed.val, s_angle.val, k=0.0)
        ghost.set_data(r0["xs"], r0["ys"])
        xmax, ymax = max(xmax, r0["range"]), max(ymax, r0["max_height"])
    else:
        ghost.set_data([],[])

    ax.set_xlim(0,max(10, r["range"]*1.1))
    ax.set_ylim(0,max(5,r["max_height"]*1.3))
    info.set_text(f"range {r['range']:.1f} m\nmax height {r['max_height']:.1f} m\nflight time {r['flight_time']:.2f} s")
    fig.canvas.draw_idle()

for s in (s_speed, s_angle, s_drag):
    s.on_changed(redraw)   
check.on_clicked(redraw)
reset_btn.on_clicked(lambda event: [s.reset() for s in (s_speed, s_angle, s_drag)])

# fire the ball
target, = ax.plot([], [], "x", color="green", markersize=10, markeredgewidth=3)
state = {"ani": None, "target_x": None, "target_y": None}
def on_click(event):
    # print("clicked: x= ", event.xdata, "clicked: y= ", event.ydata, "inside the plot: ", event.inaxes is ax)
    if event.inaxes is ax and event.button == 1:        # left click inside the plot
        state["target_x"] = event.xdata
        # state["target_y"] = event.ydata
        target.set_data([event.xdata], [0])              # put the target on the ground
        # target.set_data([event.xdata], [event.ydata])
        result_text.set_text("")
        fig.canvas.draw_idle()
fig.canvas.mpl_connect("button_press_event", on_click)
ball, = ax.plot([], [], "o", color="tab:red", markersize=12)
trail, = ax.plot([], [], "-", color="tab:blue", linewidth=2)
result_text=ax.text(0.5,0.88,"",transform=ax.transAxes, ha="center",fontsize=14)
fire_btn = Button(fig.add_axes([0.82, 0.32, 0.14, 0.06]), "Fire")
def stop_shot():
    ani=state["ani"]
    if ani is not None and ani.event_source is not None:
        ani.event_source.stop()
        state["ani"]=None
        ball.set_data([], [])
        trail.set_data([], [])
        result_text.set_text("")
def fire(event):
    stop_shot()
    r=simulate(s_speed.val,s_angle.val,k=s_drag.val)
    xs, ys=r["xs"], r["ys"]
    last=len(xs)-1
    def update(i):
        ball.set_data([xs[i]], [ys[i]])
        trail.set_data(xs[:i + 1], ys[:i + 1])
        if i == last:                                        # the ball has landed
            tx = state["target_x"]
            if tx is None:
                result_text.set_text(f"landed at {xs[-1]:.1f} m")
            elif abs(xs[-1] - tx) <= 1.0:
                result_text.set_text(f"HIT!  (landed {xs[-1]:.1f} m, target {tx:.1f} m)")
            else:
                result_text.set_text(f"MISS  (landed {xs[-1]:.1f} m, target {tx:.1f} m)")
        return ball,trail,
    frames = list(range(0, last, 4)) + [last]                # every 4th step, plus the landing
    state["ani"] = FuncAnimation(fig, update, frames=frames, interval=20,repeat=False, blit=False)  
    fig.canvas.draw_idle()
fire_btn.on_clicked(fire)

redraw()
plt.show()