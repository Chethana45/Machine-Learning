import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

mask = a > 5

print("boolean mask:")
print(mask)

print("filtered values:")
print(a[mask])

print("count:", np.sum(mask))
