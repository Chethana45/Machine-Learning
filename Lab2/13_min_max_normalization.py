import numpy as np
import matplotlib.pyplot as plt

hours = np.array([1, 2, 3, 4, 5])

attendance = np.array([60, 65, 70, 80, 90])

hours_norm = (
    (hours - np.min(hours)) /
    (np.max(hours) - np.min(hours))
)

attendance_norm = (
    (attendance - np.min(attendance)) /
    (np.max(attendance) - np.min(attendance))
)

print("Normalized Hours:", hours_norm)
print("Normalized Attendance:", attendance_norm)

plt.plot(hours_norm, label='Hours')
plt.plot(attendance_norm, label='Attendance')

plt.title("After Min-Max Normalization")

plt.legend()
plt.show()
