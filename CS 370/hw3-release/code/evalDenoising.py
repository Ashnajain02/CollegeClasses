#  This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 3

import os
import time
import numpy as np
import matplotlib.pyplot as plt 
import sys

from scipy.ndimage import gaussian_filter
from scipy.ndimage import median_filter
from utils import imread

im = imread('data/peppers.png')
noise1 = imread('data/peppers_g.png')
noise2 = imread('data/peppers_sp.png')

error1 = ((im - noise1)**2).sum()
error2 = ((im - noise2)**2).sum()

print('Input, Errors: {:.2f} {:.2f}'.format(error1, error2))

plt.figure(1)

plt.subplot(131)
plt.imshow(im, cmap="gray")
plt.title('Input')

plt.subplot(132)
plt.imshow(noise1, cmap="gray")
plt.title('SE {:.2f}'.format(error1))

plt.subplot(133)
plt.imshow(noise2, cmap="gray")
plt.title('SE {:.2f}'.format(error2))

plt.show()

def gaussianFilterr(im, noise1, noise2, sigma):
    bestSigma = -1
    bestImg1 = noise1
    error1Min = 100000000
    for s in range(1, sigma):
        print("s: ", s)
        img1 = gaussian_filter(noise1, sigma = s)
        img2 = gaussian_filter(noise2, sigma = s)
        error1 = ((im - img1) ** 2).sum()
        print("error1: ", error1)
        
        if(error1 < error1Min):
            error1Min = error1
            bestSigma = s
            bestImg1 = img1

    print("bestSigma: ", bestSigma)
    plt.subplot(1, 2, 1)
    plt.title('Guassian Noise w/ No Filter')
    plt.imshow(noise1, cmap = "gray")
    plt.subplot(1, 2, 2)
    plt.title('Guassian Noise w/ Guassian Filter')
    plt.imshow(bestImg1, cmap = "gray")
    plt.axis('off')
    plt.show()

# Denoising algorithm (Gaussian filtering)
def gaussianFilter(im, noise1, noise2):
    bestSigma1 = -1
    bestSigma2 = -1
    bestImg1 = noise1
    bestImg2 = noise2
    error1Min = 100000000
    error2Min = 100000000
    sigmaRange = np.arange(0.0, 10.0, 0.1)
    for s in sigmaRange:
        img1 = gaussian_filter(noise1, sigma = s)
        img2 = gaussian_filter(noise2, sigma = s)
        error1 = ((im - img1) ** 2).sum()
        error2 = ((im - img2) ** 2).sum()
        
        if(error1 < error1Min):
            error1Min = error1
            bestSigma1 = s
            bestImg1 = img1

        if(error2 < error2Min):
            error2Min = error2
            bestSigma2 = s
            bestImg1 = img1
    print(" ")
    print("Guassian Noise w/ Guassian Filter: ")
    print("bestSigma1: ", bestSigma1, ", error: ", error1Min)
    print("------------------------------------------------------")
    print("Salt+Pepper Noise w/ Guassian Filter: ")
    print("bestSigma2: ", bestSigma2, ", error: ", error2Min)
    print(" ")

    return bestSigma1, bestSigma2

    # plt.subplot(1, 2, 1)
    # plt.title('Guassian Noise w/ No Filter')
    # plt.imshow(noise1, cmap = "gray")
    # plt.subplot(1, 2, 2)
    # plt.title('Guassian Noise w/ Guassian Filter')
    # plt.imshow(bestImg1, cmap = "gray")
    # plt.axis('off')
    # plt.show()

    # plt.subplot(1, 2, 1)
    # plt.title('Salt+Pepper Noise w/ No Filter')
    # plt.imshow(noise2, cmap = "gray")
    # plt.subplot(1, 2, 2)
    # plt.title('Salt+Pepper Noise w/ Gaussian Filter')
    # plt.imshow(bestImg2, cmap = "gray")
    # plt.axis('off')
    # plt.show()

# Denoising algorithm (Median filtering)
def medianFilter(im, noise1, noise2):
    bestSigma1 = -1
    bestSigma2 = -1
    bestImg1 = noise1
    bestImg2 = noise2
    error1Min = 100000000
    error2Min = 100000000
    sigmaRange = np.arange(1, 10, 1)
    for s in sigmaRange:
        img1 = median_filter(noise1, size = s)
        img2 = median_filter(noise2, size = s)
        error1 = ((im - img1) ** 2).sum()
        error2 = ((im - img2) ** 2).sum()
        
        if(error1 < error1Min):
            error1Min = error1
            bestSigma1 = s
            bestImg1 = img1

        if(error2 < error2Min):
            error2Min = error2
            bestSigma2 = s
            bestImg1 = img1

    print(" ")
    print("Gaussian Noise w/ Median Filter: ")
    print("bestSize1: ", bestSigma1, ", error: ", error1Min)
    print("------------------------------------------------------")
    print("Salt+Pepper Noise w/ Median Filter: ")
    print("bestSize2: ", bestSigma2, ", error: ", error2Min)
    print(" ")

    return bestSigma1, bestSigma2
    
    # plt.subplot(1, 2, 1)
    # plt.title('Guassian Noise w/ No Filter')
    # plt.imshow(noise1, cmap = "gray")
    # plt.subplot(1, 2, 2)
    # plt.title('Guassian Noise w/ Median Filter')
    # plt.imshow(bestImg1, cmap = "gray")
    # plt.axis('off')
    # plt.show()

    # plt.subplot(1, 2, 1)
    # plt.title('Salt+Pepper Noise w/ No Filter')
    # plt.imshow(noise2, cmap = "gray")
    # plt.subplot(1, 2, 2)
    # plt.title('Salt+Pepper Noise w/ Median Filter')
    # plt.imshow(bestImg2, cmap = "gray")
    # plt.axis('off')
    # plt.show()

#Apply guassianFilter method to image
bestSigma1, bestSigma2 = gaussianFilter(im, noise1, noise2)
bestSize1, bestSize2 = medianFilter(im, noise1, noise2)

plt.subplot(1, 3, 1)
plt.title('Guassian Noise w/ No Filter')
plt.imshow(noise1, cmap = "gray")
plt.subplot(1, 3, 2)
plt.title('Guassian Noise w/ Guassian Filter')
bestImgG = gaussian_filter(noise1, sigma = bestSigma1)
plt.imshow(bestImgG, cmap = "gray")
plt.subplot(1, 3, 3)
plt.title('Guassian Noise w/ Median Filter')
bestImgM = median_filter(noise1, size = bestSize1)
plt.imshow(bestImgM, cmap = "gray")
plt.axis('off')
plt.show()

plt.subplot(1, 3, 1)
plt.title('Salt+Pepper Noise w/ No Filter')
plt.imshow(noise2, cmap = "gray")
plt.subplot(1, 3, 2)
plt.title('Salt+Pepper Noise w/ Guassian Filter')
bestImgG = gaussian_filter(noise2, sigma = bestSigma2)
plt.imshow(bestImgG, cmap = "gray")
plt.subplot(1, 3, 3)
plt.title('Salt+Pepper Noise w/ Median Filter')
bestImgM = median_filter(noise2, size = bestSize2)
plt.imshow(bestImgM, cmap = "gray")
plt.axis('off')
plt.show()
