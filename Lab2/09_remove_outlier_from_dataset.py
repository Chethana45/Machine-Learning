import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'study_hours': [2, 4, 6, None, 8, 10, 25],
    'marks': [35, 45, 55, 60, None, 85, 95]
})

df = df.dropna()

df = df[df['study_hours'] != 25]

print("Dataset after removing outlier:")
print(df)

plt.scatter(df['study_hours'], df['marks'])

plt.title("After Removing Outliers")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()
