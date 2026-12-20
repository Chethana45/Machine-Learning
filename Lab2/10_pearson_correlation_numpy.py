import numpy as np

study_hours = np.array([2, 4, 6, 10])
marks = np.array([35, 45, 55, 85])

correlation = np.corrcoef(study_hours, marks)

print("Correlation Matrix:")
print(correlation)

print("Pearson Correlation:", correlation[0, 1])
