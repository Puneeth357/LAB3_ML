import pandas as pd
import numpy as np

df = pd.read_excel(
    r"C:\Users\punee\Downloads\Lab Session Data (2).xlsx",
    sheet_name="marketing_campaign"
)

data = df.select_dtypes(include=["int64", "float64"])
data = data.fillna(data.mean())

X = data.iloc[:, :5].values

def distance(a, b):
    s = 0
    for i in range(len(a)):
        s = s + (a[i] - b[i]) ** 2
    return s ** 0.5

def assign_clusters(X, centroids):
    clusters = []

    for point in X:
        d = []

        for c in centroids:
            d.append(distance(point, c))

        clusters.append(d.index(min(d)))

    return clusters

def update_centroids(X, clusters, k):
    centroids = []

    for i in range(k):
        points = []

        for j in range(len(X)):
            if clusters[j] == i:
                points.append(X[j])

        if len(points) == 0:
            centroids.append(X[np.random.randint(len(X))])
        else:
            centroids.append(np.mean(points, axis=0))

    return np.array(centroids)

def kmeans(X, k, iterations):
    centroids = X[:k].copy()

    for i in range(iterations):
        clusters = assign_clusters(X, centroids)
        centroids = update_centroids(X, clusters, k)

    return clusters, centroids

k = 3

clusters, centroids = kmeans(X, k, 10)

print("Cluster of first 20 records")
print(clusters[:20])

print("\nCentroids")
print(centroids)