import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X = iris.data[:,0:2]
y = iris.target

knn = KNeighborsClassifier()
sc = StandardScaler()

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

knn.fit(X_train,y_train)
y_pred = knn.predict(X_test)

from sklearn.metrics import confusion_matrix,classification_report

cm = confusion_matrix(y_test,y_pred)
cr = classification_report(y_test,y_pred,target_names=iris.target_names)
print(cm)
print(cr)

for i,name in enumerate(iris.target_names):
    plt.scatter(X[y==i,0],X[y==i,1],label=name)


plt.xlabel("Sepal length")
plt.ylabel("Sepal Width")
plt.title("KNN")
plt.legend()
plt.show()


