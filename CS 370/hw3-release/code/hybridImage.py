import numpy as np
import matplotlib.pyplot as plt 
import utils
from scipy.ndimage import convolve
from skimage.filters import gaussian
from vis_hybrid_image import * 


def hybrid_image(im1, im2, sigma1, sigma2):
    blurry1 = gaussian(im1, sigma1)
    blurry2 = gaussian(im2, sigma2)
    hybrid = blurry1 + im2 - blurry2
    hybrid = np.clip(hybrid, a_min = 0, a_max = 1)
    return hybrid


if __name__ == '__main__':
    # im1 = utils.imread('data/dog.jpg')
    # im2 = utils.imread('data/cat.jpg')
    im1 = utils.imread('data/flower.jpg')
    im2 = utils.imread('data/tire.jpg')
    hybrid = hybrid_image(im1, im2, 3.0, 8.0)
    plt.imshow(vis_hybrid_image(hybrid))
    plt.show()



    
