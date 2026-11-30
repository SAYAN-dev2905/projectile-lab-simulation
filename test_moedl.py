import numpy as np
from model import simulate

def theory(v0, deg, g=9.8):
    th = np.radians(deg)
    return {"range":       v0**2 * np.sin(2 * th) / g,
            "flight_time": 2 * v0 * np.sin(th) / g,
            "max_height":  (v0 * np.sin(th))**2 / (2 * g)}

def check(name, got, want, rel=0.01, abs_tol=0.02):
    ok = abs(got - want) <= max(rel * abs(want), abs_tol)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got:.3f}, want {want:.3f}")
    assert ok

# 1. no drag matches the formulas
for v0, deg in [(20, 45), (30, 60), (10, 20), (25, 75)]:
    r, t = simulate(v0, deg), theory(v0, deg)
    for key in t:
        check(f"{key} (v0={v0}, {deg} deg)", r[key], t[key])

# 2. complementary angles give the same range
check("30 vs 60 deg", simulate(20, 30)["range"], simulate(20, 60)["range"])

# 3. launch from a height
v0, deg, h = 20, 45, 10
vy0 = v0 * np.sin(np.radians(deg))
t_f = (vy0 + np.sqrt(vy0**2 + 2 * 9.8 * h)) / 9.8
r = simulate(v0, deg, y0=h)
check("flight time from 10 m", r["flight_time"], t_f)
check("range from 10 m", r["range"], v0 * np.cos(np.radians(deg)) * t_f)

# 4. drag must reduce range and impact speed
a, b = simulate(20, 45, k=0.0), simulate(20, 45, k=0.005)
assert b["range"] < a["range"] and b["impact_speed"] < a["impact_speed"]
print("PASS  drag reduces range and impact speed")

# 5. energy per unit mass: nearly constant without drag, decreasing with drag
def energy(r):
    return (0.5 * (r["vxs"]**2 + r["vys"]**2) + 9.8 * r["ys"])[:-1]   # skip interpolated last point

E0, E1 = energy(a), energy(b)
print("no-drag energy drift:", (E0.max() - E0.min()) / E0[0])        # well under 1%
assert np.all(np.diff(E1) < 1e-9)
print("PASS  energy decreases with drag")
