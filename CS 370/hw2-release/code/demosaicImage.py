# This code is part of:
#
#   CMPSCI 370: Computer Vision, Spring 2023
#   University of Massachusetts, Amherst
#   Instructor: Subhransu Maji
#
#   Homework 2

import numpy as np

def demosaicImage(image, method):
    ''' Demosaics image.

    Args:
        img: np.array of size NxM.
        method: demosaicing method (baseline or nn).

    Returns:
        Color image of size NxMx3 computed using method.
    '''

    if method.lower() == "baseline":
        return demosaicBaseline(image.copy())
    elif method.lower() == 'nn':
        return demosaicNN(image.copy()) # Implement this
    else:
        raise ValueError("method {} unkown.".format(method))


def demosaicBaseline(img):
    '''Baseline demosaicing.
    
    Replaces missing values with the mean of each color channel.
    
    Args:
        img: np.array of size NxM.

    Returns:
        Color image of sieze NxMx3 demosaiced using the baseline 
        algorithm.
    '''
    mos_img = np.tile(img[:, :, np.newaxis], [1, 1, 3])
    image_height, image_width = img.shape

    red_values = img[0:image_height:2, 0:image_width:2]
    mean_value = red_values.mean()
    mos_img[:, :, 0] = mean_value
    mos_img[0:image_height:2, 0:image_width:2, 0] = img[0:image_height:2, 0:image_width:2]

    blue_values = img[1:image_height:2, 1:image_width:2]
    mean_value = blue_values.mean()
    mos_img[:, :, 2] = mean_value
    mos_img[1:image_height:2, 1:image_width:2, 2] = img[1:image_height:2, 1:image_width:2]

    mask = np.ones((image_height, image_width))
    mask[0:image_height:2, 0:image_width:2] = -1
    mask[1:image_height:2, 1:image_width:2] = -1
    green_values = mos_img[mask > 0]
    mean_value = green_values.mean()

    green_channel = img
    green_channel[mask < 0] = mean_value
    mos_img[:, :, 1] = green_channel

    return mos_img

def demosaicNN(img):
    image_height, image_width = img.shape
    demosaic = np.zeros((image_height, image_width, 3))
    for i in range(image_height):
        for j in range(image_width): 
            if i % 2 == 0 and j % 2 == 0: #even i and j -> we know we are red color pixel
                    #print("i: ", i, "j: ", j)
                    demosaic[i, j, 0] = img[i, j] # red channel stays the same
                    if i == 0 and j == image_width-1: #top left corner red
                        demosaic[i, j, 1] = img[i+1, j] # green channel is below
                        demosaic[i, j, 2] = img[i+1, j-1] #blue channel is downwards-back diagonal color
                    elif i == image_height - 1 and j == 0: #bottom right red
                         demosaic[i, j, 1] = img[i-1, j] # green channel is above
                         demosaic[i, j, 2] = img[i-1, j+1] #blue channel is upwards-front diagonal color
                    elif i == image_height - 1 or j == image_width - 1: #bottom row
                         demosaic[i, j, 1] = img[i-1, j] # green channel is above
                         demosaic[i, j, 2] = img[i-1, j-1] #blue channel is upwards-back diagonal color

                    else: #everything else including top right
                          demosaic[i, j, 1] = img[i+1, j] # green channel is below
                          demosaic[i, j, 2] = img[i+1, j+1] #blue channel is downwards-front diagonal color

            elif i % 2 != 0 and j % 2 != 0: #odd => we are at a blue color pixel
                demosaic[i, j, 2] = img[i, j] #blue channel stays the same
                demosaic[i, j, 0] = img[i-1, j-1] #red channel is upwards-back color (should always exist)
                demosaic[i, j, 1] = img[i-1, j] #green color channel is above

            elif i % 2 != 0 and j % 2 == 0 : #we are at a green color pixel (odd i even j)
                if i == image_height-1 or j == image_width - 1:
                    demosaic[i, j, 0] = img[i-1, j] #red channel is above
                    demosaic[i, j, 1] = img[i, j] #green channel stays the same
                    demosaic[i, j, 2] = img[i, j-1] #blue channel is the right
                else:
                    demosaic[i, j, 0] = img[i-1, j] #red channel is above
                    demosaic[i, j, 1] = img[i, j] #green channel stays the same
                    demosaic[i, j, 2] = img[i, j+1] #blue channel is the left

            elif i % 2 == 0 and j % 2 != 0: #we are at a green color pixel (even i odd j)
                if i == 0:
                    demosaic[i, j, 0] = img[i, j-1] #red channel is to the right
                    demosaic[i, j, 1] = img[i, j] #green channel stays the same
                    demosaic[i, j, 2] = img[i+1, j] #blue channel is below 
                else:
                    demosaic[i, j, 0] = img[i, j-1] #red channel is to the right
                    demosaic[i, j, 1] = img[i, j] #green channel stays the same
                    demosaic[i, j, 2] = img[i-1, j] #blue channel is above 

    return demosaic
  

    