import math
import numpy as np

#1. create a mxn array of all zeros
print(np.zeros((2, 3)))

#2. Create a m × n array with each entry uniformly distributed in the interval [0, 1], i.e. each
#value between 0 and 1 is equally likely
print(np.random.rand(3, 2))

#Calculate Norm of a vector
from numpy.linalg import norm
u = np.random.rand(3,1)
norm_u = norm(u)
print(norm_u)

def norm(a):
    return np.sqrt(np.sum(np.square(a)))

a = [[1, 0], [0, 1]]
b = [[4, 1], [2, 2]]

#calculate Dot Product
def dot_product(a, b):
    return np.dot(a, b)
print(dot_product(a,b))

#calculate angle
def angle(a, b):
    val =  dot_product(a, b) / (norm(a) * norm(b))
    return np.arccos(val)

#calculate distance
def distance(a, b):
    return np.linalg.norm(a-b)

#reshape array of mxn to nmx1
arr1 = np.random.rand(3, 2)
arr2 = arr1.reshape(6, 1)
print("arr1: ", arr1)
print("arr2: ", arr2)
