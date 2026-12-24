import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider

#region Details

v = 20
theta = 45
g = 9.81
data = {}
points = 50

def calculate(v, theta):

    theta = np.radians(theta)

    vx = v * np.cos(theta)
    vy = v * np.sin(theta)

    T = 2 * vy / g

    t = np.linspace(0, T, points)
    x = vx * t
    y = vy * t - 0.5 * g * t**2

    current_vy = vy - g * t
    current_v = np.sqrt(vx**2 + current_vy**2)
    
    distance = np.concatenate((
       [0],
        np.cumsum(
            (current_v[:-1] + current_v[1:]) / 2 * np.diff(t)
        )
    ))
  
    return t, x, y, current_v, distance

data["values"] = calculate(v, theta)
t, x, y, current_v, distance = data["values"]

#endregion

#region Graph_Layout

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 12))

plt.subplots_adjust(
    left=0.12,
    right=0.95,
    bottom=0.22,
    hspace=0.45
)

#endregion

#region Projectile_Motion_Graph

ax1.set_xlim(0, max(x) + 5)
ax1.set_ylim(0, max(y) + 5)
ax1.set_xlabel('Distance (m)')
ax1.set_ylabel('Height (m)')
ax1.set_title('Projectile Motion')

ax1.grid()

trajectory, = ax1.plot(x, y, "--", color="green")

projectile, = ax1.plot([], [], "ro", markersize=5)

#endregion
    
#region Velocity_Graph

ax2.set_xlim(0, max(t) + 0.1)
ax2.set_ylim(min(current_v) - 0.5, max(current_v) + 0.5)
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Velocity (m/s)')
ax2.set_title('VT Graph')

ax2.grid()

velocity_line, = ax2.plot(t, current_v, "--", color="green")

vgraph, = ax2.plot([], [], "ro", markersize=8)

#endregion

#region Distance_Graph

ax3.set_xlim(0, max(t) + 0.1)
ax3.set_ylim(0, max(distance) + 0.1)
ax3.set_xlabel('Time (s)')
ax3.set_ylabel('Distance (m)')
ax3.set_title('Total Distance Travelled')

ax3.grid()

distance_line, = ax3.plot(t, distance, "--", color="green")

distance_graph, = ax3.plot([], [], "ro", markersize=8)

#endregion

#region Sliders

# velocity slider

ax_velocity = plt.axes([0.20, 0.12, 0.65, 0.03])

velocity_slider = Slider(
    ax_velocity,
    "Velocity (m/s)",
    1,
    100,
    valinit = v
)

# angle slider

ax_angle = plt.axes([0.20, 0.06, 0.65, 0.03])

angle_slider = Slider(
    ax_angle,
    "Angel (degrees)",
    1,
    89,
    valinit = theta
)

#endregion

#region Update_Simulation

def update_simulation(val):

    v = velocity_slider.val
    theta = angle_slider.val

    # Recalculate projectile motion
    t, x, y, current_v, distance = calculate(v, theta)

    data["values"] = (t, x, y, current_v, distance)

    # Update projectile trajectory
    trajectory.set_data(x, y)

    ax1.set_xlim(0, max(x) + 5)
    ax1.set_ylim(0, max(y) + 5)

    # Update velocity graph
    velocity_line.set_data(t, current_v)

    ax2.set_xlim(0, max(t) + 0.1)
    ax2.set_ylim(0, max(current_v) + 5)

    # Update distance graph
    distance_line.set_data(t, distance)

    ax3.set_xlim(0, max(t) + 0.1)
    ax3.set_ylim(0, max(distance) + 5)

    # Reset animation markers
    projectile.set_data([x[0]], [y[0]])
    vgraph.set_data([t[0]], [current_v[0]])
    distance_graph.set_data([t[0]], [distance[0]])

    fig.canvas.draw_idle()


velocity_slider.on_changed(update_simulation)
angle_slider.on_changed(update_simulation)

#endregion

#region animation

def update(frame):
    t, x, y, current_v, distance = data["values"]
    
    projectile.set_data([x[frame]], [y[frame]])

    vgraph.set_data(
        [t[frame]], [current_v[frame]]
    )

    distance_graph.set_data(
        [t[frame]], [distance[frame]]
    )

    return projectile, vgraph, distance_graph


ani = FuncAnimation(
    fig,
    update,
    frames=points,
    interval=30,
    blit=False,
    repeat=True
)

#endregion

plt.show()