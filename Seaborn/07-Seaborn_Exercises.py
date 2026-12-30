
import seaborn as sns
import matplotlib.pyplot as plt

# Set style
sns.set_style('whitegrid')

# Load Titanic dataset
titanic = sns.load_dataset('titanic')

# Display first five rows
print(titanic.head())

