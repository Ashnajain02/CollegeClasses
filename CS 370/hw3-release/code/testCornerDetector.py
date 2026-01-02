#  This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 3


import numpy as np
import matplotlib.pyplot as plt
import utils
from skimage import data
from detectCorners import detectCorners

I = data.checkerboard()
#I = utils.imread('data/polymer-science-umass.jpg')
#I = utils.imread('data/box.jpg')

plt.figure(1)
cx, cy, cs, score1 = detectCorners(I, True, 1.5, 0.005)
plt.subplot(141)
#from IPython import embed; embed(); exit(-1)
if I.ndim == 2:
    plt.imshow(I, cmap='gray')
else:
    plt.imshow(I)
plt.plot(cx, cy, 'r.')
plt.title('Simple Corners')
plt.axis('off')

cx, cy, cs, score2 = detectCorners(I, False, 1.5, 0.0001)
plt.subplot(142)
if I.ndim == 2:
    plt.imshow(I, cmap='gray')
else:
    plt.imshow(I)
plt.plot(cx, cy, 'g.')
plt.title('Harris Corners')
plt.axis('off')

# plt.subplot(143)
# plt.imshow(score1, cmap=plt.get_cmap('viridis'))

# plt.subplot(144)
# plt.imshow(score2, cmap=plt.get_cmap('viridis'))

plt.show()

