import numpy as np
import matplotlib.pyplot as plt

marks = np.array([45, 50, 55, 67, 89, 78, 65, 32])

student = np.arange(1, 9)

plt.plot(student, marks, marker='o')

plt.title("student index vs marks")
plt.xlabel("student index")
plt.ylabel("marks")

plt.grid(True)
plt.show()
