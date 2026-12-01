import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()

X = iris.data[:,0:2]
y = iris.target

scaler = StandardScaler()


X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train,y_train)

y_pred = model.predict(X_test)

from sklearn.metrics import confusion_matrix,classification_report

confusionMatrix = confusion_matrix(y_test,y_pred)
print(confusionMatrix)
accuracy = np.trace(confusionMatrix)/len(X_test)
print(len(X_test)==len(y_test))
print("Accuracy=" , accuracy)


for class_id,name in enumerate(iris.target_names):
    plt.scatter(
        X[y==class_id,0],X[y==class_id,1],label=name
    )
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.title("Logistic Regression")
plt.legend()
plt.show()

