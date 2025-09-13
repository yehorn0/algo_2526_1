import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

L = 1.0
c = 1.0
nx = 100
dx = L / nx
dt = 0.005
steps = 100


print(CFL_const := c * dt / dx)

x = np.linspace(0, L, nx)

u_prev = np.zeros(nx)             # u^{n-1}
u = np.exp(-1000 * (x - 0.5)**2)  # u^{n} - initial condition
u_next = np.zeros(nx)             # u^{n+1}

frames = []

# Time complexity : O(nx * steps)
# Space: O(nx)
for n in range(steps):
    for i in range(1, nx-1):
        u_next[i] = 2*u[i] - u_prev[i] + (u[i+1] - 2*u[i] + u[i-1]) * (CFL_const ** 2)

    u_next[0] = u_next[-1] = 0

    frames.append(u.copy())
    u_prev, u = u, u_next.copy()


fig, ax = plt.subplots()
line, = ax.plot(x, frames[0])
ax.set_ylim(-0.5, 25)


def update(frame):
    line.set_ydata(frame)
    return line,


ani = animation.FuncAnimation(fig, update, frames=frames, interval=30, blit=True)
plt.show()
