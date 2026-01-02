# This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 5

import pickle
from matplotlib import pyplot as plt
import numpy as np


def softmax(z):
    return 1.0/(1+np.exp(-z))

def linearTrain(x, y):
    #Training parameters
    maxiter = 50
    lamb = 0.01
    eta = 0.01
    
    #Add a bias term to the features
    x = np.concatenate((x, np.ones((1, x.shape[1]))), axis=0)
    
    class_labels = np.unique(y)
    num_class = class_labels.shape[0]
    assert(num_class == 2) # Binary labels
    num_feats = x.shape[0]
    num_data = x.shape[1]
    
    true_prob = np.zeros(num_data)
    true_prob[y == class_labels[0]] = 1
    
    #Initialize weights randomly
    model = {}
    model['weights'] = np.random.randn(num_feats)*0.01
    # print('w', model['weights'].shape)
    #Batch gradient descent
    verbose_output = False
    for it in range(maxiter):
        prob = softmax(model['weights'].dot(x))
        delta = true_prob - prob
        gradL = delta.dot(x.T)
        model['weights'] = (1 - eta*lamb)*model['weights'] + eta*gradL
    model['classLabels'] = class_labels

    return model


def linearPredict(model, x):
    #Add a bias term to the features
    x = np.concatenate((x, np.ones((1, x.shape[1]))), axis=0)

    prob = softmax(model['weights'].dot(x))
    ypred = np.ones(x.shape[1]) * model['classLabels'][1]
    ypred[prob > 0.5] = model['classLabels'][0]

    return ypred


def testLinear():
    #--------------------------------------------------------------------------
    # Your implementation to answer questions on Linear Classifier
    #--------------------------------------------------------------------------
    #Import Data and split
    data = pickle.load(open('data.pkl','rb'))
    xTrain = data['train']['x']
    yTrain = data['train']['y']
    xTest = data['test']['x']
    yTest = data['test']['y']

    #Reshape xTrain and xTest: (28 x 28 x 200) to (784 X 200)
    xTrain = np.reshape(xTrain, (28 * 28, 200))
    xTest = np.reshape(xTest, (28 * 28, 200))

    #Training Model
    model = linearTrain(xTrain, yTrain)
    
    #Testing Model
    yPred = linearPredict(model, xTest)
    
    #Computing Model accuracy
    accuracy = 0
    for i in range(200):
        if yPred[i] == yTest[i]:
            accuracy += 1
    accuracy = accuracy / 200
    print("accuracy: ", accuracy)   

    #Visualizing +/- Weights
    numDimensions = len(model['weights']) - 1 #785 (d+1)
    weights = model['weights'][:numDimensions]
    weights = np.reshape(weights, (28, 28))
    
    wp = np.clip(weights, 0, None)
    wn = np.clip(weights, None, 0)

    plt.subplot(1, 2, 1)
    plt.title('Positive Weights')
    plt.imshow(wp, cmap='gray')

    plt.subplot(1, 2, 2)
    plt.title('Negative Weights')
    plt.imshow(wn, cmap='gray')
    plt.show()
    return


if __name__ == "__main__":
    testLinear()


