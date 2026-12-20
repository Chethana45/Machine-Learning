import numpy as np
from scipy import stats

a = np.array([1, 2, 3, 4, 5])

print("minimum:", np.min(a))
print("maximum:", np.max(a))
print("mean:", np.mean(a))
print("median:", np.median(a))
print("mode:", stats.mode(a, keepdims=True).mode[0])
print("standard deviation:", np.std(a))
print("sum:", np.sum(a))
