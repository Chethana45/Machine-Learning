
import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df3 = pd.read_csv('df3')

# Dataset information
df3.info()

# Display first five rows
print(df3.head())

# Scatter plot
df3.plot.scatter(
    x='a',
    y='b',
    c='red',
    s=50,
    figsize=(12, 3)
)

# Histogram
df3['a'].plot.hist()

# Change plotting style
plt.style.use('ggplot')

# Histogram with transparency and bins
df3['a'].plot.hist(
    alpha=0.5,
    bins=25
)

# Box plot
df3[['a', 'b']].plot.box()

# KDE plot
df3['d'].plot.kde()

# Density plot
df3['d'].plot.density(
    lw=5,
    ls='--'
)

# Area plot
df3.iloc[0:30].plot.area(alpha=0.4)

# Area plot with legend positioning
f = plt.figure()

df3.iloc[0:30].plot.area(
    alpha=0.4,
    ax=f.gca()
)

plt.legend(
    loc='center left',
    bbox_to_anchor=(1.0, 0.5)
)

plt.show()
