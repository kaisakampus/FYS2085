# 2D visualisation of the sun and jupiter positions over time
import numpy as np
import matplotlib.pyplot as plt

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
plt.plot(sun[:, 0], sun[:, 1], "o-", label="Sun")
plt.plot(jupiter[:, 0], jupiter[:, 1], "o-", label="Jupiter")
plt.axis("equal")
plt.title(f"2D of Jupiter and Sun over {nsteps} steps")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

# magnitude of each position vector (x and y only, the third column is the 0.0)
sun_r = np.linalg.norm(sun[:, :2], axis=1)
jupiter_r = np.linalg.norm(jupiter[:, :2], axis=1)

# magnitude of each objects position over time
plt.figure(2)
plt.plot(time, sun_r, label="Sun")
plt.plot(time, jupiter_r, label="Jupiter")
plt.title("d from CoM over time")
plt.xlabel("time")
plt.ylabel("|r|")
plt.legend()