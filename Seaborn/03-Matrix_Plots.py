
import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
flights = sns.load_dataset('flights')
tips = sns.load_dataset('tips')

# Display datasets
print(tips.head())
print(flights.head())

# 1. Correlation Matrix
print(tips.corr(numeric_only=True))

# 2. Basic Heatmap
sns.heatmap(
    tips.corr(numeric_only=True)
)
plt.show()

# 3. Heatmap with Colours and Annotations
sns.heatmap(
    tips.corr(numeric_only=True),
    cmap='coolwarm',
    annot=True
)
plt.show()

# 4. Pivot Table
pvflights = flights.pivot_table(
    values='passengers',
    index='month',
    columns='year'
)

print(pvflights)

# 5. Basic Flight Heatmap
sns.heatmap(pvflights)
plt.show()

# 6. Customized Heatmap
sns.heatmap(
    pvflights,
    cmap='magma',
    linecolor='white',
    linewidths=1
)
plt.show()

# 7. Cluster Map
sns.clustermap(pvflights)
plt.show()

# 8. Cluster Map with Normalization
sns.clustermap(
    pvflights,
    cmap='coolwarm',
    standard_scale=1
)
plt.show()
