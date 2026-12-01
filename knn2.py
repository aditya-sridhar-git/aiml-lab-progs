import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix,classification_report
from sklearn.model_selection import train_test_split

from collections import Counter

iris=load_iris()
X=iris.data
y=iris.target

class_names = iris.target_names

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

class KNN:
    def __init__(self,k): 
        self.k=k
    def fit(self,X_train,y_train):
        self.X_train=X
        self.y_train=y

    def predict(self,X):
        predictions=[]
        for point in X:
            predictions.append(self._predict(point))

        return np.array(predictions)
    
    def _predict(self,point):
        distances=[]

        for i in range(len(X_train)):
            dist=np.linalg.norm(point-self.X_train[i])
            distances.append(dist)
        k_indices=np.argsort(distances)[:self.k]

        k_labels=[]
        for i in k_indices:
            k_labels.append(self.y_train[i])

        most_common=Counter(k_labels).most_common(1)

        return most_common[0][0]


knn = KNN(3)

knn.fit(X_train,y_train)

y_pred = knn.predict(X_test)

print("Accuracy",np.mean(y_pred==y_test))

print("Predictions",class_names[y_pred])

print("Confusion Matrix")
print(confusion_matrix(y_test,y_pred))

print("Classification Report")
print(classification_report(y_test,y_pred))

    