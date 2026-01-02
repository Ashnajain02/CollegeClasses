# This code is part of:
#
#   CMPSCI 370: Computer Vision, Spring 2023
#   University of Massachusetts, Amherst
#   Instructor: Subhransu Maji
#
#   Homework 2

import numpy as np

def mosaicImage(img):
    image_height, image_width, num_channels = img.shape
    assert(num_channels == 3) #Checks if it is a color image

    mosaic = np.zeros((image_height, image_width))

    # red is all the even rows and columns
    # blue is all odd rows and columns
    # green is the rest
    for x in range(image_height):
        for y in range(image_width):
            if x % 2 == 0 and y % 2 == 0:
                mosaic[x,y] = img[x,y,0] #setting red pixels
            elif x % 2 != 0 and y % 2 != 0:
                mosaic[x,y] = img[x,y,2] #setting blue pixels
            else:
                mosaic[x,y] = img[x,y,1] #setting green pixels
    return mosaic

