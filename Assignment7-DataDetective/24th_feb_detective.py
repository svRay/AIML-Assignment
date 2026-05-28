import pandas as pd

data = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Marks': [85, 90, None, 78, 88],
    'Age': [20, 21, 19, None, 22],
    'Score': [200, 250, 180, 220, None]
})

print("Top Rows:")
print(data.head())

print("\nColumn with Highest Average:")
print(data.mean(numeric_only=True).idxmax())

print("\nMissing Values Count:")
print(data.isnull().sum())

print("\nInsights:")
print("1. Dataset contains missing values in multiple columns.")
print("2. 'Score' has highest average among numeric columns.")
print("3. Most students have marks above 80.")
print("4. Age values are mostly between 19 and 22.")
print("5. Data cleaning is required before analysis.")