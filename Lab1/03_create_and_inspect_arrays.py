import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([[10, 20, 30, 40],
              [12, 23, 34, 45]])

print("Array 1:")
print(a)
print("datatype:", a.dtype)
print("shape:", a.shape)
print("dimension:", a.ndim)

print("\nArray 2:")
print(b)
print("datatype:", b.dtype)
print("shape:", b.shape)
print("dimension:", b.ndim)
