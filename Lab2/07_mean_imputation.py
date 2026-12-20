import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'study_hours': [2, 4, 6, None, 8, 10, 25],
    'marks': [35, 45, 55, 60, None, 85, 95]
})

# Replace missing values with column mean

df['study_hours'] = df['study_hours'].fillna(
    df['study_hours'].mean()
)

df['marks'] = df['marks'].fillna(
    df['marks'].mean()
)

print("After Replacing Missing Values:")
print(df)

# Scatter plot

plt.scatter(df['study_hours'], df['marks'])

plt.title("After Mean Imputation")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()
