
import pandas as pd

# Creating DataFrame
data = {
    'Company': ['GOOG', 'GOOG', 'MSFT', 'MSFT', 'FB', 'FB'],
    'Person': ['Sam', 'Charlie', 'Amy', 'Vanessa', 'Carl', 'Sarah'],
    'Sales': [200, 120, 340, 124, 243, 350]
}

df = pd.DataFrame(data)

print(df)

# Grouping by company
print(df.groupby('Company'))

by_comp = df.groupby("Company")

# Calculating mean
print(by_comp.mean(numeric_only=True))

print(df.groupby('Company').mean(numeric_only=True))

# Standard deviation
print(by_comp.std(numeric_only=True))

# Minimum values
print(by_comp.min())

# Maximum values
print(by_comp.max())

# Counting values
print(by_comp.count())

# Statistical summary
print(by_comp.describe())

# Transpose summary
print(by_comp.describe().transpose())

# Summary of GOOG
print(by_comp.describe().transpose()['GOOG'])
