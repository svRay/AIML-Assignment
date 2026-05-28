import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Marks": [78, 85, 92, 70, 88],
    "Study_Hours": [2, 3, 5, 1, 4]
}

df = pd.DataFrame(data)


plt.figure()
plt.bar(df["Name"], df["Marks"])
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

plt.figure()
plt.pie(df["Marks"], labels=df["Name"], autopct="%1.1f%%")
plt.title("Marks Distribution")
plt.show()

plt.figure()
plt.hist(df["Study_Hours"], bins=5)
plt.title("Distribution of Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Frequency")
plt.show()