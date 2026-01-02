import numpy as np
import matplotlib.pyplot as plt
import utils
from scipy.ndimage.filters import convolve
from scipy.ndimage import gaussian_filter
from skimage.color import rgb2gray

def binAngles(m, a):
    #Bin the range of angles between [-90 90] degrees into 9 equal sized bins. 
    # For example the first bin corresponds to angles [-90 -70) degrees 1, 
    # the second bin corresponds to angles [-70 -50), 
    # till the last bin that corresponds to angles [70 90].
    a = np.rad2deg(a)
    bins = np.zeros(9)
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            angle = a[i][j]
            if angle >= -90 and angle < -70:
                bins[0]+= m[i,j] # bin 1
            elif angle >= -70 and angle < -50:
                bins[1]+= m[i,j] # bin 2
            elif angle >= -50 and angle < -30:
                bins[2]+= m[i,j] # bin 3
            elif angle >= -30 and angle < -10:
                bins[3]+= m[i,j] # bin 4
            elif angle >= -10 and angle < 10:
                bins[4]+= m[i,j] # bin 5
            elif angle >= 10 and angle < 30:
                bins[5]+= m[i,j] # bin 6
            elif angle >= 30 and angle < 50:
                bins[6]+= m[i,j] # bin 7
            elif angle >= 50 and angle < 70:
                bins[7]+= m[i,j] # bin 8
            elif angle >= 70 and angle <= 90:
                bins[8]+= m[i,j] # bin 9
    return bins 
    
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


if __name__ == '__main__':
   
    smoothing = False
    #im = rgb2gray(utils.imread('data/butterfly.png'))
    im = rgb2gray(utils.imread('data/parrot.jpg'))
    im_smoothed = gaussian_filter(im, sigma=2)
    m = im.copy()
    a = im.copy()

    m, a = imageGradient(im)
    m_smoothed, a_smoothed = imageGradient(im_smoothed)    
    
    aHist = np.arange(1,10)
    aHist = binAngles(m,a)

    plt.figure()
    plt.subplot(2, 2, 1)
    plt.imshow(im, cmap=plt.get_cmap('gray'))
    plt.title('Image')
    plt.axis('off')

    plt.subplot(2, 2, 2)
    plt.imshow(m_smoothed, cmap=plt.get_cmap('gray'))
    plt.title('Gradient magnitue')
    plt.axis('off')

    plt.subplot(2, 2, 3)
    plt.imshow(a_smoothed, cmap=plt.get_cmap('viridis'))
    plt.colorbar()
    plt.title('Gradient angle')
    plt.axis('off')
    
    plt.subplot(2, 2, 4)
    plt.bar(np.arange(1,10), aHist.tolist())
    plt.title('Gradient histogram')
    plt.xlabel('Bin')
    plt.ylabel('Total magnitude')
    plt.tight_layout()
    plt.show()
