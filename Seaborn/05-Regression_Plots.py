
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset('tips')

print(tips.head())

# 1. Basic Regression Plot
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips
)
plt.show()

# 2. Regression with Hue
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    hue='sex'
)
plt.show()

# 3. Regression with Color Palette
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    hue='sex',
    palette='coolwarm'
)
plt.show()

# 4. Regression with Different Markers
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    hue='sex',
    palette='coolwarm',
    markers=['o', 'v'],
    scatter_kws={'s': 100}
)
plt.show()

# 5. Regression using Columns
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    col='sex'
)
plt.show()

# 6. Regression using Rows and Columns
sns.lmplot(
    x='total_bill',
    y='tip',
    row='sex',
    col='time',
    data=tips
)
plt.show()

# 7. Regression by Day
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    col='day',
    hue='sex',
    palette='coolwarm'
)
plt.show()

# 8. Change Aspect Ratio and Height
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    col='day',
    hue='sex',
    palette='coolwarm',
    aspect=0.6,
    height=8
)
plt.show()
