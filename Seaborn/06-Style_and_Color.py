
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset('tips')

# 1. Basic Count Plot
sns.countplot(
    x='sex',
    data=tips
)
plt.show()

# 2. White Style
sns.set_style('white')

sns.countplot(
    x='sex',
    data=tips
)
plt.show()

# 3. Ticks Style
sns.set_style('ticks')

sns.countplot(
    x='sex',
    data=tips,
    palette='deep'
)
plt.show()

# 4. Remove Spines
sns.countplot(
    x='sex',
    data=tips
)

sns.despine()

plt.show()

# 5. Remove Left Spine
sns.countplot(
    x='sex',
    data=tips
)

sns.despine(left=True)

plt.show()

# 6. Figure Size
plt.figure(figsize=(12, 3))

sns.countplot(
    x='sex',
    data=tips
)

plt.show()

# 7. Grid Type Plot
sns.lmplot(
    x='total_bill',
    y='tip',
    data=tips,
    height=2,
    aspect=4
)

plt.show()

# 8. Context - Poster
sns.set_context(
    'poster',
    font_scale=4
)

sns.countplot(
    x='sex',
    data=tips,
    palette='coolwarm'
)

plt.show()

# 9. Available Styles
print(sns.axes_style())

# 10. Available Contexts
print(sns.plotting_context())

# 11. Reset Style
sns.set_style('darkgrid')
sns.set_context('notebook')

sns.countplot(
    x='sex',
    data=tips
)

plt.show()
