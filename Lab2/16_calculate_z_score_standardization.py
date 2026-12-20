import numpy as np

height = np.array([150, 155, 160, 165, 170, 175])

weight = np.array([50, 55, 60, 68, 72, 78])

print("Height Mean:", np.mean(height))
print("Height SD:", np.std(height))

print("Weight Mean:", np.mean(weight))
print("Weight SD:", np.std(weight))

height_std = (
    (height - np.mean(height)) / np.std(height)
)

weight_std = (
    (weight - np.mean(weight)) / np.std(weight)
)

print("Standardized Height:")
print(height_std)

print("Standardized Weight:")
print(weight_std)
