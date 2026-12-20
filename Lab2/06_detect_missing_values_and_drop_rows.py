import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'study_hours': [2, 4, 6, None, 8, 10, 25],
    'marks': [35, 45, 55, 60, None, 85, 95]
})

print("missing values")
print(df.isnull())

cleaned = df.dropna()

print("\ncleaned dataset:")
print(cleaned)

print("\nMean:")
print(cleaned.mean())

plt.scatter(cleaned['study_hours'], cleaned['marks'])

plt.title("After Removing Missing Values")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()
