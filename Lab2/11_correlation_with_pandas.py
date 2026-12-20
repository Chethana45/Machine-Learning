import pandas as pd

raw = pd.DataFrame({
    'study_hours': [2, 4, 6, None, 8, 10, 25],
    'marks': [35, 45, 55, 60, None, 85, 95]
})

raw = raw.dropna()

correlation = raw['study_hours'].corr(raw['marks'])

print("Raw Correlation:", correlation)
