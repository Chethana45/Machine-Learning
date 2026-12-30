
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Load dataset
tips = sns.load_dataset('tips')

# Display first five rows
print(tips.head())

# 1. Distribution Plot
sns.histplot(data=tips, x='total_bill', kde=True)
plt.show()

# 2. Histogram without KDE
sns.histplot(data=tips, x='total_bill', bins=30)
plt.show()

# 3. Joint Plot - Scatter
sns.jointplot(
    x='total_bill',
    y='tip',
    data=tips,
    kind='scatter'
)
plt.show()

# 4. Joint Plot - Hex
sns.jointplot(
    x='total_bill',
    y='tip',
    data=tips,
    kind='hex'
)
plt.show()

# 5. Joint Plot - Regression
sns.jointplot(
    x='total_bill',
    y='tip',
    data=tips,
    kind='reg'
)
plt.show()

# 6. Pair Plot
sns.pairplot(tips)
plt.show()

# 7. Pair Plot with Hue
sns.pairplot(
    tips,
    hue='sex',
    palette='coolwarm'
)
plt.show()

# 8. Rug Plot
sns.rugplot(x=tips['total_bill'])
plt.show()

# 9. Creating random dataset
dataset = np.random.randn(25)

sns.rugplot(x=dataset)
plt.show()

# 10. Kernel Density Estimation
sns.kdeplot(x=tips['total_bill'])
sns.rugplot(x=tips['total_bill'])
plt.show()

# 11. KDE for Tips
sns.kdeplot(x=tips['tip'])
sns.rugplot(x=tips['tip'])
plt.show()

# 12. Manual KDE illustration
x_min = dataset.min() - 2
x_max = dataset.max() + 2

x_axis = np.linspace(x_min, x_max, 100)

bandwidth = (
    (4 * dataset.std()**5) /
    (3 * len(dataset))
)**0.2

kernel_list = []

for data_point in dataset:

    kernel = stats.norm(
        data_point,
        bandwidth
    ).pdf(x_axis)

    kernel_list.append(kernel)

    kernel = kernel / kernel.max()
    kernel = kernel * 0.4

    plt.plot(
        x_axis,
        kernel,
        color='grey',
        alpha=0.5
    )

plt.ylim(0, 1)
plt.show()

# 13. Sum of KDE basis functions
sum_of_kde = np.sum(kernel_list, axis=0)

plt.plot(
    x_axis,
    sum_of_kde,
    color='indianred'
)

sns.rugplot(
    x=dataset,
    color='indianred'
)

plt.yticks([])
plt.suptitle('Sum of the Basis Functions')
plt.show()
