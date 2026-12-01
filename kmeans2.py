import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

iris = load_iris()
X=iris.data

def kmeans(X,k):
    centroids = X[np.random.choice(len(X),k,replace=False)]
    for _ in range(100):


        labels=[]

        

        for point in X:
            distances=[]
            for centroid in centroids:
                distances.append(np.linalg.norm(point-centroid))
            labels.append(np.argmin(distances))

        labels=np.array(labels)


        new_centroids=[]

        for i in range(k):
            cluster_points=[]
            for j in range(len(X)):
                if (labels[j]==i):
                    cluster_points.append(X[j])
            mean = np.mean(cluster_points,axis=0)
            new_centroids.append(mean)

        centroids=np.array(new_centroids)
    return centroids,labels

k=3
centroids,labels=kmeans(X,k)

colors=['r','g','b']

for i in range(k):
    plt.scatter(X[labels==i,0],X[labels==i,1],c=colors[i],label=f"Cluster{i+1}")

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("KMeans")
plt.legend()
plt.show()


                

    
