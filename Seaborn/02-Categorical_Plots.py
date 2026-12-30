
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset('tips')

print(tips.head())

# 1. Bar Plot
sns.barplot(
    x='sex',
    y='total_bill',
    data=tips
)
plt.show()

# 2. Bar Plot using Standard Deviation
sns.barplot(
    x='sex',
    y='total_bill',
    data=tips,
    estimator=np.std
)
plt.show()

# 3. Count Plot
sns.countplot(
    x='sex',
    data=tips
)
plt.show()

# 4. Box Plot
sns.boxplot(
    x='day',
    y='total_bill',
    data=tips,
    palette='rainbow'
)
plt.show()

# 5. Horizontal Box Plot
sns.boxplot(
    data=tips,
    palette='rainbow',
    orient='h'
)
plt.show()

# 6. Box Plot with Hue
sns.boxplot(
    x='day',
    y='total_bill',
    hue='smoker',
    data=tips,
    palette='coolwarm'
)
plt.show()

# 7. Violin Plot
sns.violinplot(
    x='day',
    y='total_bill',
    data=tips,
    palette='rainbow'
)
plt.show()

# 8. Violin Plot with Hue
sns.violinplot(
    x='day',
    y='total_bill',
    data=tips,
    hue='sex',
    palette='Set1'
)
plt.show()

# 9. Split Violin Plot
sns.violinplot(
    x='day',
    y='total_bill',
    data=tips,
    hue='sex',
    split=True,
    palette='Set1'
)
plt.show()

# 10. Strip Plot
sns.stripplot(
    x='day',
    y='total_bill',
    data=tips
)
plt.show()

# 11. Strip Plot with Jitter
sns.stripplot(
    x='day',
    y='total_bill',
    data=tips,
    jitter=True
)
plt.show()

# 12. Strip Plot with Hue
sns.stripplot(
    x='day',
    y='total_bill',
    data=tips,
    jitter=True,
    hue='sex',
    palette='Set1'
)
plt.show()

# 13. Swarm Plot
sns.swarmplot(
    x='day',
    y='total_bill',
    data=tips
)
plt.show()

# 14. Swarm Plot with Hue
sns.swarmplot(
    x='day',
    y='total_bill',
    hue='sex',
    data=tips,
    palette='Set1',
    dodge=True
)
plt.show()

# 15. Combining Violin and Swarm
sns.violinplot(
    x='tip',
    y='day',
    data=tips,
    palette='rainbow'
)

sns.swarmplot(
    x='tip',
    y='day',
    data=tips,
    color='black',
    size=3
)

plt.show()

# 16. Factor Plot - Modern replacement
sns.catplot(
    x='sex',
    y='total_bill',
    data=tips,
    kind='bar'
)
plt.show()
