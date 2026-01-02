# This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 5

import math
import pickle
import numpy as np
import matplotlib.pyplot as plt


def visualizeNeighbors(imgs, topk_idxs, topk_distances, title):
	'''
	Visualize the query image as well as its nearest neighbors
	Input:
		imgs: a list or numpy array, with length k+1.
			imgs[0] is the query image with shape hxw
			imgs[k] is k-th nearest neighbor image
		topk_idxs: a list or numpy array, with length k+1.
			topk_idxs[k] is the index in training set of the k-th nearest image 
			topk_idxs[0] is the query image index in the test set
		topk_distances: a list or numpy array, with length k+1.
			topk_idxs[k] is the distance of the k-th nearest image to the query
			topk_idxs[0] is 0
	'''
	n = len(imgs)
	fig, axs = plt.subplots(1, n, figsize=(2 * n, 3))
	fig.suptitle(title)
	for k in range(n):
		if k == 0:
			ax_title = 'query: test_idx=%d' % topk_idxs[0]
		else:
			ax_title = '%d: idx=%d,d=%.2e' %(k, topk_idxs[k], topk_distances[k])
		axs[k].set_title(ax_title)
		axs[k].imshow(imgs[k], cmap='gray')
		axs[k].axis('off')
	fig.tight_layout()
	plt.show() 

	return 		


def knn(visualize):
	data = pickle.load(open('data.pkl','rb'))

	# distances = np.zeros((len(data['test']['y']), len(data['train']['y'])))
	#--------------------------------------------------------------------------
	# Your implementation to calculate and sort distances
	#--------------------------------------------------------------------------

	testDataDict = {}
	for i in range(200): #every testing image:
		testImg = data['test']['x'][:, :, i]  
		distances = {}
		for k in range(200): #every training image:
			trainImg = data['train']['x'][:, :, k]
			dist = np.linalg.norm(trainImg - testImg) #calculating euclidean distance
			distances[k] = dist
		
		distances = sorted(distances.items(), key=lambda item: item[1])
		testDataDict[i] = distances #storing the distances dict for each test image

	if visualize:
		k = 5
		imgs = np.random.randint(2, size=(k+1, 28, 28))
		topk_idxs = [0] * (k+1) # 1D of 6 elems
		topk_distances = [0] * (k+1) # 1D array of 6 elems
		for test_i in [10, 20, 110, 120]: #for each test image
			topk_idxs[0] = test_i 
			#------------------------------------------------------------------
			# Prepare imgs, topk_idxs and topk_distances
			#------------------------------------------------------------------
			imgs[0] = data['test']['x'][:, :, test_i]
			i = 1
			count5 = 0
			count9 = 0
			for elem in testDataDict[test_i]:
				imgs[i] = data['train']['x'][:, :, elem[0]]
				label = data['train']['y'][elem[0]]
				topk_distances[i] = elem[1]
				topk_idxs[i] = elem[0]

				if label == 5:
					count5 += 1
				elif label == 9:
					count9 += 1
			
				i += 1
				if i == k+1:
					if count5 > count9:
						print("prediction: 5")
					else:
						print("prediction: 9")
					break

			visualizeNeighbors(imgs, topk_idxs, topk_distances, 
				title='Test img %d: Top %d Neighbors' % (test_i, k))

	k_list = [1, 3, 5, 7, 9]
	accuracy_list = [0.0] * len(k_list)
	#--------------------------------------------------------------------------
	# Your implementation to calculate knn accuracy
	#--------------------------------------------------------------------------

	for k, acc in zip(k_list, accuracy_list):
		for i in range(200):
			count5 = 0
			count9 = 0
			j = 1
			for elem in testDataDict[i]:
				idx = elem[0]
				num = data['train']['y'][idx] #this is the correct num of the image
				
				if num == 5:
					count5 += 1
				elif num == 9:
					count9 += 1

				j += 1
				if j == k+1:
					break

			if count5 > count9 and data['test']['y'][i] == 5:
				acc += 1
			elif count9 > count5 and data['test']['y'][i] == 9:
				acc += 1
		
		acc = acc / 200
		print('k=%d: accuracy=%.2f%%' % (k, acc * 100))

	return


if __name__ == "__main__":
	knn(visualize=True)
	