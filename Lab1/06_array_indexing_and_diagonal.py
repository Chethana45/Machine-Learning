import numpy as np

a = np.array([[5, 6, 7],
              [8, 9, 6],
              [2, 3, 4]])

print("diagonal:", np.diag(a))
print("first element:", a[0])
print("last element:", a[-1])
print("size:", a.size)
print("second row:", a[1])
print("second column:", a[:, 1])
