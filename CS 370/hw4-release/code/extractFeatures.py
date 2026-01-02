import numpy as np
from skimage.color import rgb2gray

#This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2021
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 4

def extractFeatures(im, c, patch_radius):
    r = int(patch_radius)
    #padding the image on all sides the length of the radius
    padded_gray = np.pad(rgb2gray(im), pad_width=((r, r), (r, r)))
    features = []

    for i in range(c.shape[1]):
        cx = int(c[0, i]) # x coordinate for ith center
        cy = int(c[1, i]) # y coordinate for ith center
        #extracting patch
        patch = padded_gray[cy-r:cy+r+1, cx-r:cx+r+1]
        #reshaping patch
        features.append(patch.reshape(-1))

    features = np.array(features).T
    return features