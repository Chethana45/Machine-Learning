
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib import ticker
import matplotlib.gridspec as gridspec

# Creating data
x = np.linspace(0, 5, 11)
y = x ** 2

# 1. Normal and Logarithmic Scale
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(x, x**2, x, np.exp(x))
axes[0].set_title('Normal Scale')

axes[1].plot(x, x**2, x, np.exp(x))
axes[1].set_yscale('log')
axes[1].set_title('Logarithmic Scale')

plt.show()

# 2. Custom Tick Labels
fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(x, x**2, x, x**3)

ax.set_xticks([1, 2, 3, 4, 5])

ax.set_xticklabels([
    r'$\alpha$',
    r'$\beta$',
    r'$\gamma$',
    r'$\delta$',
    r'$\epsilon$'
], fontsize=18)

yticks = [0, 50, 100, 150]

ax.set_yticks(yticks)

ax.set_yticklabels(
    ["$%.1f$" % y for y in yticks],
    fontsize=18
)

plt.show()

# 3. Scientific Notation
fig, ax = plt.subplots()

ax.plot(x, x**2, x, np.exp(x))

ax.set_title('Scientific Notation')

ax.set_yticks([0, 50, 100, 150])

formatter = ticker.ScalarFormatter(useMathText=True)

formatter.set_scientific(True)
formatter.set_powerlimits((-1, 1))

ax.yaxis.set_major_formatter(formatter)

plt.show()

# 4. Label and Axis Spacing
matplotlib.rcParams['xtick.major.pad'] = 5
matplotlib.rcParams['ytick.major.pad'] = 5

fig, ax = plt.subplots()

ax.plot(x, x**2, x, np.exp(x))

ax.set_yticks([0, 50, 100, 150])

ax.set_title('Label and Axis Spacing')

ax.xaxis.labelpad = 5
ax.yaxis.labelpad = 5

ax.set_xlabel('x')
ax.set_ylabel('y')

plt.show()

# Restore defaults
matplotlib.rcParams['xtick.major.pad'] = 3
matplotlib.rcParams['ytick.major.pad'] = 3

# 5. Adjusting Subplot Spacing
fig, ax = plt.subplots()

ax.plot(x, x**2, x, np.exp(x))

ax.set_title('Title')
ax.set_xlabel('x')
ax.set_ylabel('y')

fig.subplots_adjust(
    left=0.15,
    right=0.9,
    bottom=0.1,
    top=0.9
)

plt.show()

# 6. Grid Customization
fig, axes = plt.subplots(1, 2, figsize=(10, 3))

axes[0].plot(x, x**2, x, x**3, lw=2)
axes[0].grid(True)

axes[1].plot(x, x**2, x, x**3, lw=2)

axes[1].grid(
    color='b',
    alpha=0.5,
    linestyle='dashed',
    linewidth=0.5
)

plt.show()

# 7. Axis Spines
fig, ax = plt.subplots(figsize=(6, 2))

ax.spines['bottom'].set_color('blue')
ax.spines['top'].set_color('blue')

ax.spines['left'].set_color('red')
ax.spines['left'].set_linewidth(2)

ax.spines['right'].set_color('none')

ax.yaxis.tick_left()

plt.show()

# 8. Twin Axes
fig, ax1 = plt.subplots()

ax1.plot(x, x**2, lw=2, color='blue')

ax1.set_ylabel(
    'Area (m²)',
    fontsize=18,
    color='blue'
)

for label in ax1.get_yticklabels():
    label.set_color('blue')

ax2 = ax1.twinx()

ax2.plot(x, x**3, lw=2, color='red')

ax2.set_ylabel(
    'Volume (m³)',
    fontsize=18,
    color='red'
)

for label in ax2.get_yticklabels():
    label.set_color('red')

plt.show()

# 9. Moving Axes to Origin
fig, ax = plt.subplots()

ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')

ax.xaxis.set_ticks_position('bottom')
ax.spines['bottom'].set_position(('data', 0))

ax.yaxis.set_ticks_position('left')
ax.spines['left'].set_position(('data', 0))

xx = np.linspace(-0.75, 1, 100)

ax.plot(xx, xx**3)

plt.show()

# 10. Different Types of Plots
n = np.array([0, 1, 2, 3, 4, 5])

fig, axes = plt.subplots(1, 4, figsize=(12, 3))

# Scatter
axes[0].scatter(
    xx,
    xx + 0.25 * np.random.randn(len(xx))
)
axes[0].set_title('Scatter')

# Step
axes[1].step(n, n**2, lw=2)
axes[1].set_title('Step')

# Bar
axes[2].bar(
    n,
    n**2,
    align='center',
    width=0.5,
    alpha=0.5
)
axes[2].set_title('Bar')

# Fill Between
axes[3].fill_between(
    x,
    x**2,
    x**3,
    color='green',
    alpha=0.5
)

axes[3].set_title('Fill Between')

plt.tight_layout()
plt.show()

# 11. Text Annotations
fig, ax = plt.subplots()

ax.plot(xx, xx**2, xx, xx**3)

ax.text(
    0.15,
    0.2,
    r'$y=x^2$',
    fontsize=20,
    color='blue'
)

ax.text(
    0.65,
    0.1,
    r'$y=x^3$',
    fontsize=20,
    color='green'
)

plt.show()

# 12. Multiple Subplots
fig, ax = plt.subplots(2, 3)

fig.tight_layout()

plt.show()

# 13. Subplot2Grid
fig = plt.figure()

ax1 = plt.subplot2grid(
    (3, 3),
    (0, 0),
    colspan=3
)

ax2 = plt.subplot2grid(
    (3, 3),
    (1, 0),
    colspan=2
)

ax3 = plt.subplot2grid(
    (3, 3),
    (1, 2),
    rowspan=2
)

ax4 = plt.subplot2grid(
    (3, 3),
    (2, 0)
)

ax5 = plt.subplot2grid(
    (3, 3),
    (2, 1)
)

fig.tight_layout()

plt.show()

# 14. GridSpec
fig = plt.figure()

gs = gridspec.GridSpec(
    2,
    3,
    height_ratios=[2, 1],
    width_ratios=[1, 2, 1]
)

for g in gs:
    ax = fig.add_subplot(g)

fig.tight_layout()

plt.show()

# 15. Inset Plot
fig, ax = plt.subplots()

ax.plot(xx, xx**2, xx, xx**3)

fig.tight_layout()

inset_ax = fig.add_axes([
    0.2, 0.55, 0.35, 0.35
])

inset_ax.plot(xx, xx**2, xx, xx**3)

inset_ax.set_title('Zoom Near Origin')

inset_ax.set_xlim(-0.2, 0.2)
inset_ax.set_ylim(-0.005, 0.01)

inset_ax.set_yticks([0, 0.005, 0.01])
inset_ax.set_xticks([-0.1, 0, 0.1])

plt.show()

# 16. Quantum Flux Qubit Potential
alpha = 0.7
phi_ext = 2 * np.pi * 0.5

def flux_qubit_potential(phi_m, phi_p):
    return (
        2 + alpha
        - 2 * np.cos(phi_p) * np.cos(phi_m)
        - alpha * np.cos(phi_ext - 2 * phi_p)
    )

phi_m = np.linspace(0, 2*np.pi, 100)
phi_p = np.linspace(0, 2*np.pi, 100)

X, Y = np.meshgrid(phi_p, phi_m)

Z = flux_qubit_potential(X, Y).T

# 17. Pseudocolor Plot
fig, ax = plt.subplots()

p = ax.pcolor(
    X / (2*np.pi),
    Y / (2*np.pi),
    Z,
    cmap=matplotlib.cm.RdBu,
    vmin=abs(Z).min(),
    vmax=abs(Z).max()
)

fig.colorbar(p, ax=ax)

plt.show()

# 18. Image Plot
fig, ax = plt.subplots()

im = ax.imshow(
    Z,
    cmap=matplotlib.cm.RdBu,
    vmin=abs(Z).min(),
    vmax=abs(Z).max(),
    extent=[0, 1, 0, 1]
)

im.set_interpolation('bilinear')

fig.colorbar(im, ax=ax)

plt.show()

# 19. Contour Plot
fig, ax = plt.subplots()

cnt = ax.contour(
    Z,
    cmap=matplotlib.cm.RdBu,
    vmin=abs(Z).min(),
    vmax=abs(Z).max(),
    extent=[0, 1, 0, 1]
)

plt.show()

# 20. 3D Surface Plot
fig = plt.figure(figsize=(14, 6))

ax = fig.add_subplot(
    1, 2, 1,
    projection='3d'
)

p = ax.plot_surface(
    X,
    Y,
    Z,
    rstride=4,
    cstride=4,
    linewidth=0
)

ax = fig.add_subplot(
    1, 2, 2,
    projection='3d'
)

p = ax.plot_surface(
    X,
    Y,
    Z,
    rstride=1,
    cstride=1,
    cmap=matplotlib.cm.coolwarm,
    linewidth=0,
    antialiased=False
)

fig.colorbar(p, shrink=0.5)

plt.show()

# 21. Wireframe Plot
fig = plt.figure(figsize=(8, 6))

ax = fig.add_subplot(
    1, 1, 1,
    projection='3d'
)

ax.plot_wireframe(
    X,
    Y,
    Z,
    rstride=4,
    cstride=4
)

plt.show()

# 22. 3D Surface with Contours
fig = plt.figure(figsize=(8, 6))

ax = fig.add_subplot(
    1, 1, 1,
    projection='3d'
)

ax.plot_surface(
    X,
    Y,
    Z,
    rstride=4,
    cstride=4,
    alpha=0.25
)

ax.contour(
    X, Y, Z,
    zdir='z',
    offset=-np.pi,
    cmap=matplotlib.cm.coolwarm
)

ax.contour(
    X, Y, Z,
    zdir='x',
    offset=-np.pi,
    cmap=matplotlib.cm.coolwarm
)

ax.contour(
    X, Y, Z,
    zdir='y',
    offset=3*np.pi,
    cmap=matplotlib.cm.coolwarm
)

ax.set_xlim3d(-np.pi, 2*np.pi)
ax.set_ylim3d(0, 3*np.pi)
ax.set_zlim3d(-np.pi, 2*np.pi)

plt.show()
