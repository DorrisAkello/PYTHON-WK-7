#LOAD AND EXPLORE THE DATASET
# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset (replace 'your_dataset.csv' with your actual file)
data = pd.read_csv("your_dataset.csv")

# Display first few rows
print("First 5 rows of the dataset:")
display(data.head())

# Check dataset info
print("\nDataset Information:")
print(data.info())

# Check for missing values
print("\nMissing values per column:")
print(data.isnull().sum())

# Summary statistics
print("\nSummary Statistics:")
display(data.describe())


#BASIC DATA ANALYSIS
# Example: Check column names
print("Columns available in the dataset:")
print(data.columns)

# Example analysis - count unique values of a categorical column
if 'Category' in data.columns:
    print("\nValue counts for 'Category':")
    print(data['Category'].value_counts())

# Example analysis - mean of a numeric column
if 'Sales' in data.columns:
    avg_sales = data['Sales'].mean()
    print(f"\nAverage Sales: {avg_sales:.2f}")

#DATA VISUALIZATION 
# Histogram of a numeric column
if 'Sales' in data.columns:
    plt.hist(data['Sales'], bins=20, edgecolor='black')
    plt.title("Distribution of Sales")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.show()

# Bar chart of a categorical column
if 'Category' in data.columns:
    data['Category'].value_counts().plot(kind='bar')
    plt.title("Category Counts")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.show()

# Scatter plot between two numeric columns
if 'Sales' in data.columns and 'Profit' in data.columns:
    plt.scatter(data['Sales'], data['Profit'])
    plt.title("Sales vs Profit")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.show()
