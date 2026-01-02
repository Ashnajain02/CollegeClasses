import math
import os
import time
import numpy as np
import matplotlib.pyplot as plt

from utils import *

def histogram(im):
    #probability density function (pdf) and cumulative distribution function (cdf) for an image
    #image is a grayscale image with brightness values ∈ [0, 255]
    #pdf is array size 256

    #pdf[i] = number of pixels in im with value = i, for i ∈ {0,1,...,255}.
    pdf = np.zeros(256)
    for i in range(im.shape[0]):
        for j in range(im.shape[1]):
            val = int(im[i][j])
            pdf[val] += 1

    #cdf[i] = number of pixels in image with value ≤ i, for i ∈ {0,1,...,255}.
    cdf = np.zeros(256)

    total = 0 
    for i in range(256):
        total = total + pdf[i]
        cdf[i] = total 

    return [pdf, cdf]

def contrastStretch(im):
    #maps the minimum pixel value to 0 and the maximum pixel value to 255 ?????????????????????
    #pixels inbetween are linearly iterpolated 
    min = np.amin(im) 
    max = np.amax(im)

    result = np.ndarray(shape=im.shape, dtype='int')

    for i in range(im.shape[0]):
        for j in range(im.shape[1]):
            result[i][j] = round(((im[i][j] - min) / (max - min)) * (255)) 
    
    return result

#plt.subplot(1, 3, 1) #number of rows, number of columns, index of columns 
#PDF, CDF, IMAGE
#plt.imshow(im, vmin=0, vmax=255, cmap='gray')

def plot(im):
    pdf, cdf = histogram(im)
    plt.subplot(1, 3, 1)
    plt.title("Image")
    plt.imshow(im, vmin=0, vmax=255, cmap='gray')

    x = [i for i in range(256)]
    plt.subplot(1, 3, 2)
    plt.title("PDF")
    plt.bar(x, pdf)
    plt.subplot(1, 3, 3)
    plt.plot(cdf)
    plt.show()

def gammaStretch(im, r):
    result = np.zeros(im.shape)
    for i in range(im.shape[0]):
        for j in range(im.shape[1]):
            result[i][j] = round((((im[i][j]/255) ** (1/r)) * 255))
    
    return result

def histogramEqualization(im, cdf):
    result = np.zeros(im.shape)
    N = im.shape[0] * im.shape[1] #number of pixels in the image
    # [0, 0, 0, 8, 2, 6] -> 0 #first
    i = 0
    cdf_min = 0 #cdf_min : number of pixels in the first non-zero bin
    while cdf[i] == 0:
        i += 1
        if cdf[i] != 0:
            cdf_min = cdf[i]
            break
    
    for i in range(im.shape[0]):
        for j in range(im.shape[1]):
            result[i][j] = (((cdf[int(im[i][j])] - cdf_min) / (N - cdf_min)) * (255)).astype(np.uint8)
    
    return result

data_dir = os.path.join('data', 'contrast')


imgname = 'forest.png'
imgpath = os.path.join(data_dir, imgname)
img = imread(imgpath)
img = (img * 255).astype(np.uint8)

plot(img)
plot(contrastStretch(img))
plot(gammaStretch(img, 2))
plot(gammaStretch(img, 0.5))
pdf, cdf = histogram(img)
plot(histogramEqualization(img, cdf))