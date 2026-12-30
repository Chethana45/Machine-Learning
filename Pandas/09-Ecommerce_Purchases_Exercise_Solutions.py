
import pandas as pd

# Read dataset
ecom = pd.read_csv('Ecommerce Purchases')

# Display first five rows
print(ecom.head())

# Dataset information
ecom.info()

# Average purchase price
print(ecom['Purchase Price'].mean())

# Maximum purchase price
print(ecom['Purchase Price'].max())

# Minimum purchase price
print(ecom['Purchase Price'].min())

# Number of customers using English
print(ecom[ecom['Language'] == 'en'].count())

# Information about people whose job is Lawyer
ecom[ecom['Job'] == 'Lawyer'].info()

# Number of AM and PM purchases
print(ecom['AM or PM'].value_counts())

# Top five most common jobs
print(ecom['Job'].value_counts().head(5))

# Purchase price for Lot 90 WT
print(ecom[ecom['Lot'] == '90 WT']['Purchase Price'])

# Email associated with a particular credit card
print(
    ecom[ecom['Credit Card'] == 4926535242672853]['Email']
)

# American Express purchases above 95
print(
    ecom[
        (ecom['CC Provider'] == 'American Express') &
        (ecom['Purchase Price'] > 95)
    ].count()
)

# Number of credit cards expiring in 2025
print(
    sum(ecom['CC Exp Date'].apply(lambda x: x[3:]) == '25')
)

# Top five email providers
print(
    ecom['Email']
    .apply(lambda x: x.split('@')[1])
    .value_counts()
    .head(5)
)
