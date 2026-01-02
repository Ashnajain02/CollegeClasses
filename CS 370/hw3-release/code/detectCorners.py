#This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 3


import numpy as np
from skimage.color import rgb2gray
from scipy.ndimage.filters import convolve
from scipy.ndimage import gaussian_filter
from nms import nms
from scipy.ndimage.filters import convolve

from utils import gaussian


def detectCorners(I, is_simple, w, th):
#Convert to float
    I = I.astype(float)

    #Convert color to grayscale
    if I.ndim > 2:
        I = rgb2gray(I)

    # Step 1: compute corner score
    if is_simple:
        corner_score = simple_score(I, w)
    else:
        corner_score = harris_score(I, w)

    # Step 2: Threshold corner score and find peaks
    corner_score[corner_score < th] = 0

    cx, cy, cs = nms(corner_score)
    return cx, cy, cs, corner_score


#--------------------------------------------------------------------------
#                                    Simple score function (Implement this)
#--------------------------------------------------------------------------
def simple_score(I, w):
    corner_score = np.zeros(I.shape) #each pixel has a corner score 
    total_corner_score = np.zeros(I.shape) #corner score for the entire image 
    for x in range(I.shape[0]-1):
        for y in range(I.shape[1]-1):
            for i in range(-1, 2):
                for j in range(-1, 2):
                    #corner sore = sum of squared differences between the pixel and its
                    # eight neighboring pixels in eight possible directions
                    corner_score[x,y] += (I[x,y] - I[x+i, y+j]) ** 2
        total_corner_score = gaussian_filter(corner_score, sigma = w) 

    #corner_score = 0.051*np.random.random(I.shape)
    return total_corner_score

def simple_score(I, w):
    filterr = np.zeros((3, 3))
    filterr[1,1] = 1
    corner_score = np.zeros(I.shape)
    for u in range(-1, 2):
        for v in range(-1, 2):
            if u == 1 and v == 1:
                continue 
            filterr[u, v] = -1
            imdiff = convolve(I, filterr, mode='constant')
            corner_score = corner_score + gaussian_filter(imdiff**2, sigma=w, mode='constant')
            filterr[u, v] = 0
    return corner_score
#--------------------------------------------------------------------------
#                                    Harris score function (Implement this)
#--------------------------------------------------------------------------
def harris_score(I, w):
    k = 0.04
    # Ix = np.gradient(I)[1]  
    # Iy = np.gradient(I)[0]

    Ix = imageGradient(I)[1]  
    Iy = imageGradient(I)[0]

    IxIy = Ix * Iy
    Ix2 = Ix * Ix
    Iy2 = Iy * Iy

    IxIy = gaussian_filter(IxIy, sigma=w)
    Ix2 = gaussian_filter(Ix2, sigma=w)
    Iy2 = gaussian_filter(Iy2, sigma=w)

   # M = [[Ix2, IxIy], [IxIy, Iy2]]
    corner_score = (Ix2 * Iy2 - IxIy**2) - k * (Ix2 + Iy2)**2
    #corner_score = (M[0, 0] * M[1, 0] - M[0, 1]**2) - k * (M[0, 0] + M[1, 0])**2

    return corner_score

def imageGradient(im):
    #filters fx = [-1, 0, 1] and fy = Transpose([-1, 0, 1])
    fx = np.array([[-1, 0, 1]])
    fy = np.transpose(fx)
    
    #gradient in the x and y directions
    gx = convolve(im, fx, mode='nearest')
    gy = convolve(im, fy, mode='nearest')
    
    #magnitude and angle of the gradient
    m = np.sqrt(gx**2 + gy**2)
    gx[gx == 0] = 0.0001

    a = np.arctan(gy/gx)
    
    return m, a
