import numpy as np
def simulate(v0,angle_deg,k=0.0,g=9.8,dt=0.005,y0=0.0,max_time=60.0):
    # v0: initial launch velocity
    # angle_deg: launch angle on the horizontal
    # k: deag coefficient by air
    # g: gravitational acceleration
    # dt: time period
    # y0: initial height of position
    # max_time: safety time limit so that a bad input can not loop ever for a long time
    theta=np.radians(angle_deg)
    x,y=0.0,y0
    vx,vy=v0*np.cos(theta),v0*np.sin(theta)
    xs,ys,ts,vxs,vys=[x],[y],[0.0],[vx],[vy]
    t=0.0
    landed=False
    while t<max_time:
        speed=np.hypot(vx,vy)
        ax=-k*speed*vx
        ay=-g-k*speed*vy
        vx+=ax*dt
        vy+=ay*dt
        x_new=x+vx*dt
        y_new=y+vy*dt
        t+=dt
        if y_new<=0:
            f=y/(y-y_new) if y>y_new else 0.0
            xs.append(x+f*(x_new-x))
            ys.append(0.0)
            ts.append(t-dt+f*dt)
            vxs.append(vx)
            vys.append(vy)
            landed=True
            break
        x,y=x_new,y_new
        xs.append(x)
        ys.append(y)
        ts.append(t)
        vxs.append(vx)
        vys.append(vy)
    xs,ys,ts,vxs,vys=np.array(xs),np.array(ys),np.array(ts),np.array(vxs),np.array(vys)
    return{
        "xs":xs,"ys":ys,"ts":ts,"vxs":vxs,"vys":vys,
        "range":xs[-1],
        "flight_time":ts[-1],
        "max_height":ys.max(),
        "impact_speed": float(np.hypot(vxs[-1],vys[-1])),
        "landed":landed
    }

# print(list(simulate(20, 45).keys()))
# print(simulate(6,30,k=0.0,g=9.8,dt=0.005,y0=0.0,max_time=60.0))