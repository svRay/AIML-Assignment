import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Creating sample dataset
data = pd.DataFrame({
    'Annual Income (k$)': [15, 16, 17, 20, 23, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80],
    'Spending Score (1-100)': [39, 81, 6, 77, 40, 76, 6, 94, 3, 72, 14, 99, 15, 90, 10]
})

# Display dataset
print(data)

# Selecting features
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]

# Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=42)
y_kmeans = kmeans.fit_predict(X)

# Add cluster labels
data['Cluster'] = y_kmeans

# Display result
print(data)

# Plot clusters
plt.scatter(X.iloc[:, 0], X.iloc[:, 1], c=y_kmeans)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=200)
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.title('Customer Segmentation')
plt.show()