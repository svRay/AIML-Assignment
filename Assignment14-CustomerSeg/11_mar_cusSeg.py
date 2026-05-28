import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "AnnualIncome":[15,16,17,18,19,20,60,62,63,65,67,70],
    "SpendingScore":[39,81,6,77,40,76,55,52,51,49,48,47]
}

df = pd.DataFrame(data)

X = df[["AnnualIncome","SpendingScore"]]

kmeans = KMeans(n_clusters=3)
df["Cluster"] = kmeans.fit_predict(X)

print(df)

plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Cluster"])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.show()