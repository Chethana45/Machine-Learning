
import numpy as np
import pandas as pd

# Creating DataFrame with missing values
df = pd.DataFrame({
    'A': [1, 2, np.nan],
    'B': [5, np.nan, np.nan],
    'C': [1, 2, 3]
})

print(df)

# Drop rows containing missing values
print(df.dropna())

# Drop columns containing missing values
print(df.dropna(axis=1))

# Keep rows having at least 2 non-missing values
print(df.dropna(thresh=2))

# Fill missing values
print(df.fillna(value='FILL VALUE'))

# Fill missing values with column mean
print(df['A'].fillna(value=df['A'].mean()))
