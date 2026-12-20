import numpy as np

study_hours = np.array([2, 4, 6, 8, 10, 25])

print("Mean with outlier:", np.mean(study_hours))

new_data = study_hours[study_hours != 25]

print("Mean without outlier:", np.mean(new_data))
