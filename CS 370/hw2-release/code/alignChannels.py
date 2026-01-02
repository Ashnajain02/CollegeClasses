# This code is part of:
#
#   CMPSCI 370: Computer Vision, Spring 2023
#   University of Massachusetts, Amherst
#   Instructor: Subhransu Maji
#
#   Homework 2

import math
import numpy as np
from numpy import dot
from numpy.linalg import norm

#calculates cosine similarity between 2 vectors 
def cos_similarity(a, b):
    cos_sim = dot(a, b)/(norm(a) * norm(b))
    return cos_sim

def alignChannels(img, max_shift):
    # pred_shift is a 2x2 array with
    # pred_shift[0,0] -- shift needed along i (y axis) for G to align with R
    # pred_shift[0,1] -- shift needed along j (x axis) for G to align with R
    # pred_shift[1,0] -- shift needed along i (y axis) for B to align with R
    # pred_shift[1,1] -- shift needed along j (x axis) for B to align with R
    pred_shift = np.array([[0, 0], [0, 0]])

    #crop the aligned image
    img_aligned = img[max_shift[0]*3:-max_shift[0]*3, max_shift[1]*3:-max_shift[1]*3]

    #crop the red channel for later comparisons
    red = img[:,:,2]
    red = red[max_shift[0]*3:-max_shift[0]*3, max_shift[1]*3:-max_shift[1]*3]

    
   #initialize max similarity values to 0
    max_sim_B = 0
    max_sim_G = 0 

    #displacement range = [-15, 15]
    for i in range(-max_shift[0], max_shift[0]+1):
    	for j in range(-max_shift[1], max_shift[1]+1):

            # Apply the estimated shift to the G and B channels to align
            # BLUE 0 GREEN 1 RED 2
   
            #pick the displacement in BLUE + GREEN channel that maximizes similarity between channels
            #np.roll(array, shift, axis)
            blue = np.roll(img[:,:,0], [i, j], axis=[0,1])[max_shift[0]*3:-max_shift[0]*3, max_shift[1]*3:-max_shift[1]*3]
            green = np.roll(img[:,:,1], [i, j], axis=[0,1])[max_shift[0]*3:-max_shift[0]*3, max_shift[1]*3:-max_shift[1]*3]

            #calculate of the angle of similarity 
            B_angle = cos_similarity(red.flatten(), blue.flatten())
            G_angle = cos_similarity(red.flatten(), green.flatten())

            #if similar, then update as the best shift
            if B_angle > max_sim_B:
                max_sim_B = B_angle
                pred_shift[0][0] = i 
                pred_shift[0][1] = j

            if G_angle > max_sim_G:
                max_sim_G = G_angle
                pred_shift[1][0] = i 
                pred_shift[1][1] = j

    # align the image with the best alignment coordinates
    img_aligned[:,:,0] = np.roll(img_aligned[:,:,0], [pred_shift[0][0], pred_shift[0][1]], axis=[0,1])
    img_aligned[:,:,1] = np.roll(img_aligned[:,:,1], [pred_shift[1][0], pred_shift[1][1]], axis=[0,1])

    return (img_aligned, pred_shift)
