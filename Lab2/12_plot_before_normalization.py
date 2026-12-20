import numpy as np
import matplotlib.pyplot as plt

hours = np.array([1, 2, 3, 4, 5])

attendance = np.array([60, 65, 70, 80, 90])

plt.plot(hours, label='Hours')
plt.plot(attendance, label='Attendance')

plt.title("Before Normalization")

plt.legend()
plt.show()
