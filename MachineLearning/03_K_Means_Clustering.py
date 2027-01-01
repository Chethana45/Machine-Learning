
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Generate sample dataset
X, y = make_blobs(
    n_samples=300,
    centers=4,
    cluster_std=0.60,
    random_state=42
)

# Display original data
plt.scatter(X[:, 0], X[:, 1])

plt.title('Original Dataset')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')

plt.show()

# Create K-Means model
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

# Train model
kmeans.fit(X)

# Predict clusters
y_pred = kmeans.predict(X)

# Cluster centres
centroids = kmeans.cluster_centers_

print("Cluster Labels:")
print(y_pred)

print("\nCluster Centroids:")
print(centroids)

# Inertia
print("\nInertia:", kmeans.inertia_)

# Silhouette Score
print("Silhouette Score:", silhouette_score(X, y_pred))

# Visualize clusters
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y_pred,
    cmap='viridis'
)

# Plot centroids
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    color='red',
    marker='X',
    s=200,
    label='Centroids'
)

plt.title('K-Means Clustering')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.legend()

plt.show()

# Elbow Method
inertia_values = []

for k in range(1, 11):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    inertia_values.append(model.inertia_)

# Plot Elbow Curve
plt.plot(
    range(1, 11),
    inertia_values,
    marker='o'
)

plt.xlabel('Number of Clusters (K)')
plt.ylabel('Inertia')
plt.title('Elbow Method')

plt.show()
