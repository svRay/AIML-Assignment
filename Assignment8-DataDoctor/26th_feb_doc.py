import pandas as pd
import numpy as np

data = {
    "Name": ["Alice", "Bob", "Charlie", "Alice", None],
    "Age": [25, 30, None, 25, 28],
    "City": ["New York", "Los Angeles", "Chicago", "New York", None],
    "Salary": [50000, None, 60000, 50000, 52000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

for col in df.select_dtypes(include=np.number).columns:
    df[col].fillna(df[col].mean(), inplace=True)

for col in df.select_dtypes(include='object').columns:
    df[col].fillna("Unknown", inplace=True)

df.drop_duplicates(inplace=True)

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.lower().str.strip()


print("\nCleaned Dataset:")
print(df)