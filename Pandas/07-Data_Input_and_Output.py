
import numpy as np
import pandas as pd

# Reading CSV file
df = pd.read_csv('example')

print(df)

# Writing CSV file
df.to_csv('example', index=False)

# Reading Excel file
df = pd.read_excel(
    'Excel_Sample.xlsx',
    sheet_name='Sheet1'
)

print(df)

# Writing Excel file
df.to_excel(
    'Excel_Sample.xlsx',
    sheet_name='Sheet1'
)

# Reading HTML tables
df = pd.read_html(
    'http://www.fdic.gov/bank/individual/failed/banklist.html'
)

print(df[0])

# SQL database operations
from sqlalchemy import create_engine

engine = create_engine('sqlite:///:memory:')

df[0].to_sql('data', engine, index=False)

sql_df = pd.read_sql('data', con=engine)

print(sql_df)
