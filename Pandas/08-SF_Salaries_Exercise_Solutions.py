
import pandas as pd

# Read dataset
sal = pd.read_csv('Salaries.csv')

# Display first five rows
print(sal.head())

# Dataset information
sal.info()

# Average BasePay
print(sal['BasePay'].mean())

# Maximum OvertimePay
print(sal['OvertimePay'].max())

# Job title of Joseph Driscoll
print(
    sal[sal['EmployeeName'] == 'JOSEPH DRISCOLL']['JobTitle']
)

# TotalPayBenefits of Joseph Driscoll
print(
    sal[sal['EmployeeName'] == 'JOSEPH DRISCOLL']['TotalPayBenefits']
)

# Highest paid employee
print(
    sal[sal['TotalPayBenefits'] ==
        sal['TotalPayBenefits'].max()]
)

# Lowest paid employee
print(
    sal[sal['TotalPayBenefits'] ==
        sal['TotalPayBenefits'].min()]
)

# Average BasePay by year
print(sal.groupby('Year').mean(numeric_only=True)['BasePay'])

# Number of unique job titles
print(sal['JobTitle'].nunique())

# Top five common job titles
print(sal['JobTitle'].value_counts().head(5))

# Number of job titles appearing once in 2013
print(
    sum(
        sal[sal['Year'] == 2013]['JobTitle'].value_counts() == 1
    )
)

# Function to identify Chief in job title
def chief_string(title):
    if 'chief' in title.lower():
        return True
    else:
        return False

# Count employees with Chief in job title
print(
    sum(sal['JobTitle'].apply(lambda x: chief_string(x)))
)

# Calculate job title length
sal['title_len'] = sal['JobTitle'].apply(len)

# Correlation between title length and salary
print(
    sal[['title_len', 'TotalPayBenefits']].corr()
)
