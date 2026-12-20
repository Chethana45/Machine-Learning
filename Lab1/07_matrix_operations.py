import numpy as np

a = np.array([[6, 7],
              [8, 9]])

b = np.array([[2, 3],
              [4, 5]])

print("determinant:", np.linalg.det(a))
print("addition:\n", a + b)
print("subtraction:\n", a - b)
print("multiplication:\n", a * b)
print("division:\n", a / b)

print("cross product:\n", np.cross(a[0], b[0]))
print("dot product:\n", np.dot(a, b))
