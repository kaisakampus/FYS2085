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
'''
# the actual plotting of these objects in 2D space
plt.plot(sun[:, 0], sun[:, 1], "-", label="Sun")
plt.plot(jupiter[:, 0], jupiter[:, 1], "-", label="Jupiter")
plt.axis("equal")
plt.title(f"2D of Jupiter and Sun over {nsteps} steps")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
'''
# computing axes length (this is AI addition)
lim = 1.1 * np.max(np.abs(jupiter[:, :2]))
plt.figure()
# looping through each frame
for i in range(len(time)):
    # once the loop is done, the simulation will restart
    plt.clf()
    # jupiter is the one that moves so i+1 keeps the previous data point and adds new one to the trajectory
    plt.plot(jupiter[:i+1, 0], jupiter[:i+1, 1], "-", color="black", alpha=0.5)
    plt.plot(sun[i, 0], sun[i, 1], "o", color="yellow", markersize=10, label="Sun")
    # the planet on its trajectory
    plt.plot(jupiter[i, 0], jupiter[i, 1], "o", color="pink", label="Jupiter")
    # AI addition
    plt.xlim(-lim, lim)
    plt.ylim(-lim, lim)
    # axes equal length
    plt.gca().set_aspect("equal")
    # time in 1/2pi and then in the brackets converted into years
    plt.title(f"t = {time[i]:.1f} 1/2pi  ({time[i]/(2*np.pi):.2f} years)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    # keeps each frame for 0.05 seconds
    plt.pause(0.05)
plt.show()

# optional: save it as a gif (needs pillow installed)
# anim.save("orbit.gif", writer="pillow", fps=15)
'''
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

'''
plt.show()