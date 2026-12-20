import numpy as np
import matplotlib.pyplot as plt

height = np.array([150, 155, 160, 165, 170])
weight = np.array([50, 55, 60, 65, 72])

plt.scatter(height, weight)

plt.title("height vs weight")
plt.xlabel("Height (cm)")
plt.ylabel("weight (kg)")

plt.show()
