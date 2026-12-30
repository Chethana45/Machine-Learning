
import seaborn as sns
import matplotlib.pyplot as plt

# Load Iris dataset
iris = sns.load_dataset('iris')

print(iris.head())

# 1. Basic PairGrid
sns.PairGrid(iris)
plt.show()

# 2. PairGrid with Scatter Plot
g = sns.PairGrid(iris)

g.map(plt.scatter)

plt.show()

# 3. Different Plots in Grid
g = sns.PairGrid(iris)

g.map_diag(plt.hist)
g.map_upper(plt.scatter)
g.map_lower(sns.kdeplot)

plt.show()

# 4. Basic Pairplot
sns.pairplot(iris)
plt.show()

# 5. Pairplot with Hue
sns.pairplot(
    iris,
    hue='species',
    palette='rainbow'
)
plt.show()

# Load Tips dataset
tips = sns.load_dataset('tips')

print(tips.head())

# 6. FacetGrid
g = sns.FacetGrid(
    tips,
    col='time',
    row='smoker'
)

plt.show()

# 7. FacetGrid with Histograms
g = sns.FacetGrid(
    tips,
    col='time',
    row='smoker'
)

g.map(plt.hist, 'total_bill')

plt.show()

# 8. FacetGrid with Scatter Plot
g = sns.FacetGrid(
    tips,
    col='time',
    row='smoker',
    hue='sex'
)

g.map(
    plt.scatter,
    'total_bill',
    'tip'
)

g.add_legend()

plt.show()

# 9. JointGrid
g = sns.JointGrid(
    x='total_bill',
    y='tip',
    data=tips
)

plt.show()

# 10. JointGrid with Regression
g = sns.JointGrid(
    x='total_bill',
    y='tip',
    data=tips
)

g.plot(
    sns.regplot,
    sns.histplot
)

plt.show()
