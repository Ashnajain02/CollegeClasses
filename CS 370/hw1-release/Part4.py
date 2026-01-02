
from PIL import Image
import skimage.io as io
import matplotlib.pyplot as plt
import numpy as np

def grayworld(I):
    #returns L (light) and C (color)
    C = np.zeros((I.shape[0], I.shape[1], I.shape[2]))
    C = C.astype(np.float64)
    R_avg = np.mean(I[:,:,0])
    G_avg = np.mean(I[:,:,1])
    B_avg = np.mean(I[:,:,2])

    L_red = R_avg / 128
    L_green = G_avg / 128
    L_blue = B_avg / 128
    L = [L_red, L_green, L_blue]
    print('L: ', L)

    C[:,:,0] = I[:,:,0] * (128/R_avg)
    C[:,:,1] = I[:,:,1] * (128/G_avg)
    C[:,:,2] = I[:,:,2] * (128/B_avg)

    #scale back color corrected image!!
    maxPixValue = np.amax(C)
    C = (C / maxPixValue) * 255
    C = C.astype('uint8')

    C = Image.fromarray(C)
    C.show()

    return L, C

im = io.imread('wb_sardmen-incorrect.jpg')
grayworld(im)

