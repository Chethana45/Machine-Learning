
import numpy as np
import matplotlib.pyplot as plt
from random import sample

# Creating data
x = np.linspace(0, 5, 11)
y = x ** 2

# Display data
print(x)
print(y)

# 1. Basic Line Plot
plt.plot(x, y, 'r')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Basic Line Plot')
plt.show()

# 2. Subplots
plt.subplot(1, 2, 1)
plt.plot(x, y, 'r--')

plt.subplot(1, 2, 2)
plt.plot(y, x, 'g*-')

plt.show()

# 3. Creating Figure and Axes
fig = plt.figure()

axes = fig.add_axes([0.1, 0.1, 0.8, 0.8])

axes.plot(x, y, 'b')
axes.set_xlabel('X Axis')
axes.set_ylabel('Y Axis')
axes.set_title('Figure and Axes')

plt.show()

# 4. Adding Multiple Axes
fig = plt.figure()

axes1 = fig.add_axes([0.1, 0.1, 0.8, 0.8])
axes2 = fig.add_axes([0.2, 0.5, 0.4, 0.3])

axes1.plot(x, y, 'b')
axes1.set_title('Main Plot')

axes2.plot(y, x, 'r')
axes2.set_title('Inset Plot')

plt.show()

# 5. Using Subplots Function
fig, axes = plt.subplots()

axes.plot(x, y, 'r')
axes.set_xlabel('x')
axes.set_ylabel('y')
axes.set_title('Subplots Example')

plt.show()

# 6. Multiple Subplots
fig, axes = plt.subplots(nrows=1, ncols=2)

for ax in axes:
    ax.plot(x, y, 'b')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title('Plot')

plt.tight_layout()
plt.show()

# 7. Figure Size
fig, axes = plt.subplots(figsize=(12, 3))

axes.plot(x, y, 'r')
axes.set_title('Custom Figure Size')

plt.show()

# 8. Saving Figure
fig.savefig('filename.png', dpi=200)

# 9. Legends
fig, ax = plt.subplots()

ax.plot(x, x**2, label='x squared')
ax.plot(x, x**3, label='x cubed')

ax.legend(loc=0)

plt.show()

# 10. Different Line Styles
fig, ax = plt.subplots()

ax.plot(x, x**2, 'b.-')
ax.plot(x, x**3, 'g--')

plt.show()

# 11. Colors and Transparency
fig, ax = plt.subplots()

ax.plot(x, x+1, color='blue', alpha=0.5)
ax.plot(x, x+2, color='#8B008B')
ax.plot(x, x+3, color='#FF8C00')

plt.show()

# 12. Line Width
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(x, x+1, linewidth=0.25)
ax.plot(x, x+2, linewidth=0.50)
ax.plot(x, x+3, linewidth=1.00)
ax.plot(x, x+4, linewidth=2.00)

plt.show()

# 13. Different Markers
fig, ax = plt.subplots()

ax.plot(x, x+9, marker='+')
ax.plot(x, x+10, marker='o')
ax.plot(x, x+11, marker='s')
ax.plot(x, x+12, marker='1')

plt.show()

# 14. Marker Size and Color
fig, ax = plt.subplots()

ax.plot(
    x, x+15,
    color='purple',
    marker='o',
    markersize=8,
    markerfacecolor='red'
)

plt.show()

# 15. Axis Limits
fig, axes = plt.subplots(1, 3, figsize=(12, 4))

axes[0].plot(x, x**2, x, x**3)
axes[0].set_title('Default Range')

axes[1].plot(x, x**2, x, x**3)
axes[1].axis('tight')
axes[1].set_title('Tight Range')

axes[2].plot(x, x**2, x, x**3)
axes[2].set_xlim([2, 5])
axes[2].set_ylim([0, 60])
axes[2].set_title('Custom Range')

plt.show()

# 16. Scatter Plot
plt.scatter(x, y)
plt.show()

# 17. Histogram
data = sample(range(1, 1000), 100)

plt.hist(data)
plt.show()

# 18. Box Plot
data = [
    np.random.normal(0, std, 100)
    for std in range(1, 4)
]

plt.boxplot(data, vert=True, patch_artist=True)
plt.show()
