from model import simulate
#1
r=simulate(20,45)
# print("Range: ",r["range"])
#2
for angle in (0,10,30,45,60,90):
    re=simulate(20,angle)
    # print(f"{angle} degrees-> {round(re["range"],2)} m will be the range")

#3
angles=list(range(0,90))
ranges=[]
for a in angles:
    res=simulate(20,a)
    ranges.append(res["range"])
best_range=max(ranges)
best_angle=angles[ranges.index(best_range)]
# print(f"best angle {best_angle} degrees")
# print(f"best range: {best_range} m")
import matplotlib.pyplot as plt
plt.plot(angles, ranges)
plt.plot(best_angle, best_range, "ro")    # red dot on the best point
plt.xlabel("launch angle (degrees)")
plt.ylabel("range (m)")
plt.title("Range vs launch angle")
plt.grid(alpha=0.3)
plt.show()

#4
def sweep(k):
    ang=list(range(5,85))
    rang=[simulate(20,a,k)["range"]for a in ang]
    return ang, rang
for k in (0.0, 0.005, 0.01):
    ang, rang = sweep(k)
    best_rang = max(rang)
    best_ang = ang[rang.index(best_rang)]
    plt.plot(ang, rang, label=f"k = {k}")
    print(f"k = {k}: best angle {best_ang}, best range {best_rang:.1f} m")
plt.xlabel("launch angle (degrees)")
plt.ylabel("range (m)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("angle_sweep.png", dpi=200)
plt.show()

#5
exact = 40.816          # the exact answer from the formula (400 / 9.8)

for dt in (0.02, 0.01, 0.005, 0.0025):
    r = simulate(20, 45, dt=dt)
    gap = exact - r["range"]
    print("dt =", dt, "  range =", round(r["range"], 3), "  gap =", round(gap, 3))

# test the "no landing" case from the typo fix
r = simulate(20, 45, max_time=1.0)
print("landed:", r["landed"], "  range:", round(r["range"], 1))