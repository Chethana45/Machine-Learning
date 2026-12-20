import numpy as np
import matplotlib.pyplot as plt

height = np.array([150, 155, 160, 165, 170, 175])

weight = np.array([50, 55, 60, 68, 72, 78])

height_std = (
    (height - np.mean(height)) / np.std(height)
)

weight_std = (
    (weight - np.mean(weight)) / np.std(weight)
)

plt.plot(height_std, label='Height')
plt.plot(weight_std, label='Weight')

plt.title("Standardized Height and Weight")
plt.xlabel("Index")
plt.ylabel("Z-score")

plt.axhline(0)

plt.legend()
plt.grid(True)

plt.show()
