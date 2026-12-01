import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report,confusion_matrix

def sigmoid(z):
    return 1.0/(1+np.exp(-z))

def fit_logistic_regression(X,y,num_iter=5000,learning_rate=0.1):
    weights=np.zeros(X.shape[1])
    for _ in range(num_iter):
        h=sigmoid(X@weights)
        grad=(X.T@(h-y))/len(y)
        weights-=learning_rate*grad
    return weights

iris=load_iris()
X=iris.data[:,:2]
y=(iris.target!=0).astype(int)

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
scaler = StandardScaler()
X_train_std = scaler.fit_transform(X_train)
X_test_std = scaler.transform(X_test)

weights = fit_logistic_regression(X_train_std,y_train)

y_pred = (sigmoid(X_test_std@weights)>0.5).astype(int)
print(np.mean(y_pred==y_test))


x_min,x_max = X_train_std[:,0].min()-1,X_train_std[:,0].max()+1
y_min,y_max = X_train_std[:,1].min()-1,X_train_std[:,1].max()+1

xx,yy=np.meshgrid(np.arange(x_min,x_max,0.1),np.arange(y_min,y_max,0.1))
grid=np.c_[xx.ravel(),yy.ravel()]
Z = (sigmoid(grid@weights)>0.5).reshape(xx.shape)

plt.contourf(xx,yy,Z,alpha=0.4)
plt.scatter(X_train_std[:,0],X_train_std[:,1],c=y_train,alpha=0.8)
plt.title('LR')
plt.xlabel("Sepal Length Norm")
plt.ylabel("Sepal Width Norm")

plt.show()