import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix,classification_report,accuracy_score


iris = load_iris()
print(iris)
X,y = iris.data,iris.target
target_names = iris.target_names


X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,stratify=y)



nb = GaussianNB()
nb.fit(X_train,y_train)

y_pred = nb.predict(X_test)



#Accuracy
print("Accuracy:")
print(accuracy_score(y_test,y_pred))


#Confusion Matrix
print("\nConfusion Matrix")
print(confusion_matrix(y_pred,y_test))

#Classification Report
print("\nClassification Report")
print(classification_report(y_test,y_pred,target_names = target_names))


