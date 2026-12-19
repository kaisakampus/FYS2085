# 2D visualisation of the sun and jupiter positions over time
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# the output file will look like this:
# step time
# x1 y1 z1
# x2 y2 z2
with open("../run/output.dat") as f:
    lines = f.read().splitlines()

# every frame is 3 lines: step and time, sun, jupiter
sun = np.array([lines[i+1].split() for i in range(0, len(lines), 3)], dtype=float)
jupiter = np.array([lines[i+2].split() for i in range(0, len(lines), 3)], dtype=float)
# time unit is 1/2pi years because G=1
time = np.array([lines[i].split()[1] for i in range(0, len(lines), 3)], dtype=float)
# total number of steps stated in the last batch
nsteps = int(lines[-3].split()[0])

# the actual plotting of these objects in 2D space
plt.plot(sun[:, 0], sun[:, 1], "-", label="Sun")
plt.plot(jupiter[:, 0], jupiter[:, 1], "-", label="Jupiter")
plt.axis("equal")
plt.title(f"2D of Jupiter and Sun over {nsteps} steps")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()

fig, ax = plt.subplots()
ax.set_aspect("equal")
lim = 1.1 * np.max(np.abs(jupiter[:, :2]))
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Jupiter and Sun")

sun_dot, = ax.plot([], [], "o", color="gold", markersize=10, label="Sun")
jup_dot, = ax.plot([], [], "o", color="tab:orange", label="Jupiter")
trail, = ax.plot([], [], "-", color="tab:orange", alpha=0.5)
clock = ax.text(0.02, 0.95, "", transform=ax.transAxes)
ax.legend(loc="upper right")

def update(i):
    sun_dot.set_data([sun[i, 0]], [sun[i, 1]])
    jup_dot.set_data([jupiter[i, 0]], [jupiter[i, 1]])
    trail.set_data(jupiter[:i+1, 0], jupiter[:i+1, 1])
    clock.set_text(f"t = {time[i]:.1f}  ({time[i]/(2*np.pi):.2f} years)")
    return sun_dot, jup_dot, trail, clock

anim = FuncAnimation(fig, update, frames=len(time), interval=60, blit=True)

# optional: save it as a gif (needs pillow installed)
# anim.save("orbit.gif", writer="pillow", fps=15)

plt.figure()
for i in range(len(time)):
    plt.clf()                                              # clear the previous frame
    plt.plot(jupiter[:i+1, 0], jupiter[:i+1, 1], "-", color="tab:orange", alpha=0.5)
    plt.plot(sun[i, 0], sun[i, 1], "o", color="gold", markersize=10, label="Sun")
    plt.plot(jupiter[i, 0], jupiter[i, 1], "o", color="tab:orange", label="Jupiter")
    plt.xlim(-6, 6)
    plt.ylim(-6, 6)
    plt.gca().set_aspect("equal")
    plt.title(f"t = {time[i]:.1f}  ({time[i]/(2*np.pi):.2f} years)")
    plt.legend(loc="upper right")
    plt.pause(0.05)                                        # show the frame for 0.05 s


plt.show()