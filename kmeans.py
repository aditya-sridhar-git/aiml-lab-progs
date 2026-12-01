import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score,silhouette_score

iris = load_iris()
X=iris.data
y=iris.target

k=3
model = KMeans(n_clusters=k,init='random',n_init=1,max_iter=100,random_state=42)
labels=model.fit_predict(X)
centroids=model.cluster_centers_

print(model.inertia_)
print(silhouette_score(X,labels))
print(adjusted_rand_score(y,labels))

colors=["r","g","b"]
for i in range(k):
    plt.scatter(X[labels==i,0],X[labels==i,1],c=colors[i],label = f"Cluster{i+1}")

plt.scatter(centroids[:,0],centroids[:,1],marker='x',c = 'black',label='Centroids')
plt.title('Answer')
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.legend()
plt.show()
