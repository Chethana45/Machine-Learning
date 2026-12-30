
import numpy as np
import matplotlib.pyplot as plt

# Creating data
x = np.arange(0, 100)
y = x * 2
z = x ** 2

# 1. Import Matplotlib
# plt.show() displays plots outside notebooks.

# 2. Create a figure and axes
fig = plt.figure()

ax = fig.add_axes([0, 0, 1, 1])

ax.plot(x, y)

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('title')

plt.show()

# 3. Create two axes
fig = plt.figure()

ax1 = fig.add_axes([0, 0, 1, 1])
ax2 = fig.add_axes([0.2, 0.5, 0.2, 0.2])

plt.show()

# 4. Plot on both axes
ax1.plot(x, y)
ax1.set_xlabel('x')
ax1.set_ylabel('y')

ax2.plot(x, y)
ax2.set_xlabel('x')
ax2.set_ylabel('y')

plt.show()

# 5. Create main plot and zoomed plot
fig = plt.figure()

ax = fig.add_axes([0, 0, 1, 1])
ax2 = fig.add_axes([0.2, 0.5, 0.4, 0.4])

# Main plot
ax.plot(x, z)
ax.set_xlabel('X')
ax.set_ylabel('Z')

# Zoomed plot
ax2.plot(x, y)
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_title('Zoom')

ax2.set_xlim(20, 22)
ax2.set_ylim(30, 50)

plt.show()

# 6. Create two subplots
fig, axes = plt.subplots(nrows=1, ncols=2)

plt.show()

# 7. Different plots and styles
axes[0].plot(x, y, color='blue', lw=3, ls='--')

axes[1].plot(x, z, color='red', lw=3, ls='-')

plt.show()

# 8. Custom figure size
fig, axes = plt.subplots(
    nrows=1,
    ncols=2,
    figsize=(12, 2)
)

axes[0].plot(x, y, color='blue', lw=5)
axes[0].set_xlabel('x')
axes[0].set_ylabel('y')

axes[1].plot(x, z, color='red', lw=3, ls='--')
axes[1].set_xlabel('x')
axes[1].set_ylabel('z')

plt.tight_layout()
plt.show()
