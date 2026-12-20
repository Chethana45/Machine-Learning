import numpy as np
import matplotlib.pyplot as plt

test1_marks = np.array([35, 40, 45, 48])

test2_marks = np.array([60, 70, 80, 90])

test1_norm = (
    (test1_marks - np.min(test1_marks)) /
    (np.max(test1_marks) - np.min(test1_marks))
)

test2_norm = (
    (test2_marks - np.min(test2_marks)) /
    (np.max(test2_marks) - np.min(test2_marks))
)

print("Test 1:", test1_norm)
print("Test 2:", test2_norm)

plt.plot(test1_norm, label='Test 1')
plt.plot(test2_norm, label='Test 2')

plt.title("Marks After Normalization")

plt.legend()
plt.show()
