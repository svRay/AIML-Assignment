from sklearn.neighbors import NearestNeighbors
import numpy as np

data = np.array([
    [5, 3],
    [4, 2],
    [1, 1],
    [4, 4],
    [5, 5]
])

model = NearestNeighbors(n_neighbors=2)
model.fit(data)

query = np.array([[4, 3]])
distances, indices = model.kneighbors(query)

print("Nearest Neighbors:", data[indices])
print("Distances:", distances)