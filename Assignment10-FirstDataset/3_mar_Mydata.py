import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# Step 1: Create Dataset
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [35, 40, 45, 50, 60, 65, 70, 78, 85, 92]
}

df = pd.DataFrame(data)

# Step 2: Identify Features and Label
X = df[["Study_Hours"]]   # Feature
y = df["Marks"]           # Label

# Step 3: Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Train Model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Predict
predictions = model.predict(X_test)

# Step 6: Evaluate
score = r2_score(y_test, predictions)

print("Predicted Marks:", predictions)
print("R2 Score:", score)

# Step 7: Visualize Relationship
plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()