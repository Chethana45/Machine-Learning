
import pandas as pd
import numpy as np
from numpy.random import randn

np.random.seed(101)

# Creating DataFrame
df = pd.DataFrame(
    randn(5, 4),
    index='A B C D E'.split(),
    columns='W X Y Z'.split()
)

print(df)

# Selecting columns
print(df['W'])

print(df[['W', 'Z']])

# SQL-style column selection
print(df.W)

print(type(df['W']))

# Adding a new column
df['new'] = df['W'] + df['Y']
print(df)

# Removing a column
print(df.drop('new', axis=1))

df.drop('new', axis=1, inplace=True)

# Removing a row
print(df.drop('E', axis=0))

# Selecting rows
print(df.loc['A'])

print(df.iloc[2])

# Selecting individual values
print(df.loc['B', 'Y'])

print(df.loc[['A', 'B'], ['W', 'Y']])

# Conditional selection
print(df > 0)

print(df[df > 0])

print(df[df['W'] > 0])

print(df[df['W'] > 0]['Y'])

print(df[df['W'] > 0][['Y', 'X']])

print(df[(df['W'] > 0) & (df['Y'] > 1)])

# Resetting index
print(df.reset_index())

# Setting a new index
newind = 'CA NY WY OR CO'.split()

df['States'] = newind

print(df)

print(df.set_index('States'))

df.set_index('States', inplace=True)

print(df)

# MultiIndex
outside = ['G1', 'G1', 'G1', 'G2', 'G2', 'G2']
inside = [1, 2, 3, 1, 2, 3]

hier_index = list(zip(outside, inside))
hier_index = pd.MultiIndex.from_tuples(hier_index)

print(hier_index)

df = pd.DataFrame(
    np.random.randn(6, 2),
    index=hier_index,
    columns=['A', 'B']
)

print(df)

# Accessing MultiIndex
print(df.loc['G1'])

print(df.loc['G1'].loc[1])

print(df.index.names)

df.index.names = ['Group', 'Num']

print(df)

print(df.xs('G1'))

print(df.xs(['G1', 1]))

print(df.xs(1, level='Num'))
