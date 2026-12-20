import numpy as np
import matplotlib.pyplot as plt

study_hours = np.array([2, 4, 6, None, 8, 10, 25])
marks = np.array([35, 45, 55, 60, None, 85, 95])

study_hours = np.array(
    [np.nan if x is None else x for x in study_hours],
    dtype=float
)

marks = np.array(
    [np.nan if x is None else x for x in marks],
    dtype=float
)

print("study hours mean:", np.nanmean(study_hours))
print("marks mean:", np.nanmean(marks))

plt.scatter(study_hours, marks)

plt.title("study_hours vs marks")
plt.xlabel("study hours")
plt.ylabel("marks")

plt.show()
