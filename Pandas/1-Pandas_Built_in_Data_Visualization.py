
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Read datasets
df1 = pd.read_csv('df1', index_col=0)
df2 = pd.read_csv('df2')

# Histogram
df1['A'].hist()

# Change plotting style
plt.style.use('ggplot')
df1['A'].hist()

plt.style.use('bmh')
df1['A'].hist()

plt.style.use('dark_background')
df1['A'].hist()

plt.style.use('fivethirtyeight')
df1['A'].hist()

plt.style.use('ggplot')

# Area plot
df2.plot.area(alpha=0.4)

print(df2.head())

# Bar plot
df2.plot.bar()

# Stacked bar plot
df2.plot.bar(stacked=True)

# Histogram
df1['A'].plot.hist(bins=50)

# Line plot
df1.plot.line(
    x=df1.index,
    y='B',
    figsize=(12, 3),
    lw=1
)

# Scatter plot
df1.plot.scatter(x='A', y='B')

# Scatter plot with color
df1.plot.scatter(
    x='A',
    y='B',
    c='C',
    cmap='coolwarm'
)

# Scatter plot with variable marker sizes
df1.plot.scatter(
    x='A',
    y='B',
    s=df1['C'] * 200
)

# Box plot
df2.plot.box()

# Creating random DataFrame
df = pd.DataFrame(
    np.random.randn(1000, 2),
    columns=['a', 'b']
)

# Hexbin plot
df.plot.hexbin(
    x='a',
    y='b',
    gridsize=25,
    cmap='Oranges'
)

# Kernel Density Estimation
df2['a'].plot.kde()

# Density plot
df2.plot.density()

plt.show()
