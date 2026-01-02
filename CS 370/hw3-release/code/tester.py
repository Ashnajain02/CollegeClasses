#Denoising algorithm (Gaussian filtering)
def gaussianFilter(im, noise1, noise2, sigma):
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

def imageGradient1(im):
    # Define the filter kernels for the x and y directions
    fx = np.array([[-1, 0, 1]])
    fy = np.transpose(fx)
    
    # Pad the image using the "replicate" option
    im_pad = np.pad(im, ((1, 1), (1, 1)), mode='edge')
    
    # Convolve the image with the filter kernels in the x and y directions
    gx = convolve(im_pad, fx)
    gy = convolve(im_pad, fy)
    
    # Compute the gradient magnitude and angle
    m = np.sqrt(gx**2 + gy**2)
    a = np.arctan2(gy, gx) * 180 / np.pi
    
    # Zero out the gradient responses near the image boundary
    #return m[1:-1, 1:-1], a[1:-1, 1:-1]

    return m, a

import numpy as np

M = np.zeros((2, 2))
print(M)