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

# the actual plotting part
# computing axes length (this is AI addition)
lim = 1.1 * np.max(np.abs(jupiter[:, :2]))
fig = plt.figure()

# looping through each frame
# for i in range(len(time)):
def draw(i):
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
    # plt.pause(0.1)

# this is AI input so that I can save the moving figure because my previous version did not have that option
anim = FuncAnimation(fig, draw, frames=len(time), interval=100)
anim.save("../run/sunjupiter.mp4", writer="ffmpeg", fps=10)

plt.show()