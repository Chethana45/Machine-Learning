import numpy as np
import matplotlib.pyplot as plt

test1_marks = np.array([35, 40, 45, 48])

test2_marks = np.array([60, 70, 80, 90])

plt.plot(test1_marks, label='Test 1')
plt.plot(test2_marks, label='Test 2')

plt.title("Marks Before Normalization")

plt.legend()
plt.show()
