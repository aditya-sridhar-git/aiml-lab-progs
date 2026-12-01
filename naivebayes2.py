import numpy as np
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,classification_report

class NaiveBayes():
    def fit(self,X,y):
        self.classes = np.unique(y)
        self.mean = np.array([X[y==c].mean(axis=0) for c in self.classes])
        self.var = np.array([X[y==c].var(axis=0) for c in self.classes])
        self.priors = np.array([np.mean(y==c) for c in self.classes])
    def predict(self,X):
        return np.array([self._predict_one(x) for x in X])
    def _predict_one(self,x):
        scores = [
            np.log(prior)+self._log_likelihood(i,x)
            for i,prior in enumerate(self.priors)
        ]
        return self.classes[np.argmax(scores)]
    def _log_likelihood(self,idx,x):
        mean,var = self.mean[idx],self.var[idx]
        long_prob=-(0.5)*(np.log(2*np.pi*var)+((x-mean)**2)/var)
        return np.sum(long_prob)
iris = load_iris()
X,y= iris.data,iris.target
class_names=iris.target_names
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

nb = NaiveBayes()
nb.fit(X_train,y_train)

y_pred = nb.predict(X_test)

print(np.mean(y_pred==y_test))
print(iris.target_names[y_pred])
print(confusion_matrix(y_test,y_pred))
print(classification_report(y_test,y_pred,target_names = iris.target_names))


