import numpy as np

height = np.array([150, 155, 167, 173])
weight = np.array([50, 55, 67, 43])

h = height / 100

bmi = weight / (h ** 2)

print("BMI:", bmi)
