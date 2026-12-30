
import pandas as pd
import numpy as np

df = pd.DataFrame({
    'col1': [1, 2, 3, 4],
    'col2': [444, 555, 666, 444],
    'col3': ['abc', 'def', 'ghi', 'xyz']
})

print(df.head())

# Unique values
print(df['col2'].unique())

# Number of unique values
print(df['col2'].nunique())

# Frequency of values
print(df['col2'].value_counts())

# Filtering using multiple conditions
newdf = df[(df['col1'] > 2) & (df['col2'] == 444)]

print(newdf)

# Creating a function
def times2(x):
    return x * 2

# Applying function
print(df['col1'].apply(times2))

# Applying length function
print(df['col3'].apply(len))

# Sum of column
print(df['col1'].sum())

# Deleting column
del df['col1']

print(df)

# Display columns
print(df.columns)

# Display index
print(df.index)

# Sorting values
print(df.sort_values(by='col2'))

# Checking missing values
print(df.isnull())

# Dropping missing values
print(df.dropna())

# Creating DataFrame with NaN
df = pd.DataFrame({
    'col1': [1, 2, 3, np.nan],
    'col2': [np.nan, 555, 666, 444],
    'col3': ['abc', 'def', 'ghi', 'xyz']
})

print(df.head())

# Filling missing values
print(df.fillna('FILL'))

# Pivot table
data = {
    'A': ['foo', 'foo', 'foo', 'bar', 'bar', 'bar'],
    'B': ['one', 'one', 'two', 'two', 'one', 'one'],
    'C': ['x', 'y', 'x', 'y', 'x', 'y'],
    'D': [1, 3, 2, 5, 4, 1]
}

df = pd.DataFrame(data)

print(df)

print(df.pivot_table(
    values='D',
    index=['A', 'B'],
    columns=['C']
))
