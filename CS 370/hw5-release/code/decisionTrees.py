# This code is part of:
#
#  CMPSCI 370: Computer Vision, Spring 2023
#  University of Massachusetts, Amherst
#  Instructor: Subhransu Maji
#
#  Homework 5

import pickle
import numpy as np
import matplotlib.pyplot as plt


def scoreFeatures(x, y):
	scores = np.zeros(x.shape[:2])
	bestScore = -1000
	bestScoreIndex = [-1000, -1000]
	
	for i in range(28): 
		for j in range(28): #i and j are iterating through all the pixels 
			filled = []
			not_filled = []
	
			for k in range(x.shape[2]): 
				if x[i, j, k] == 1: #white 
					filled.append(k) #assume they should be 5
				elif x[i, j, k] == 0: #black
					not_filled.append(k) #assume they should be 9

			count5filled = 0
			count9filled = 0
			for index in filled:
				if y[index] == 5:
					count5filled += 1 #correct under assumption
				if y[index] == 9:
					count9filled += 1
			
			count5notfilled = 0
			count9notfilled = 0
			for index in not_filled:
				if y[index] == 5:
					count5notfilled += 1
				if y[index] == 9:
					count9notfilled += 1 #correct under assumption

			split5and9 = count5filled + count9notfilled
			split9and5 = count9filled + count5notfilled

			if split5and9 > split9and5:
				bestSplit = "Filled in pixels are 5, and Not-Filled pixels are 9"
				scores[i, j] = split5and9
			else:
				bestSplit = "Filled in pixels are 9, and Not-Filled pixels are 5"
				scores[i, j] = split9and5

			if scores[i, j] > bestScore:
				bestScore = scores[i, j]
				bestScoreIndex = [i, j]
	
	print("bestSplit: ", bestSplit)
	print("bestScore: ", bestScore)
	print("bestScoreIndex: ", bestScoreIndex)
	plt.imshow(scores, cmap='gray')
	plt.axis('off')
	plt.show()
	return scores

def bestSplit(scores):
	bestScore = -1000
	bestScoreIndex = [-1000, -1000]
	for i in range(scores.shape[0]):
		for j in range(scores.shape[1]):
			if scores[i, j] > bestScore:
				bestScore = scores[i, j]
				bestScoreIndex = [i, j]
	return bestScore, bestScoreIndex
	
def calculateAccuracy1(x, y, i, j): 
	prediction = [] 
	for k in range(200):
		if x[i, j, k] == 1:
			prediction.append(9)
		elif x[i, j, k] == 0:
			prediction.append(5)
	
	accuracy = 0
	for i in range(200):
		if prediction[i] == y[i]:
			accuracy += 1

	accuracy = accuracy / 200
	print("accuracy: ", accuracy)
	return accuracy

def calculateAccuracy2(x, y, i, j, i1, j1, i2, j2): 
	prediction = [] 
	for k in range(200):
		if x[i, j, k] == 1:
			if x[i1, j1, k] == 1:
				prediction.append(9)
			else:
				prediction.append(5)
		else:
			if x[i2, j2, k] == 1:
				prediction.append(5)
			else:
				prediction.append(9)
	
	accuracy = 0
	for i in range(200):
		if prediction[i] == y[i]:
			accuracy += 1

	accuracy = accuracy / 200
	print("accuracy: ", accuracy)
	return accuracy

def main():
	data = pickle.load(open('data.pkl','rb'))
	xTrain = data['train']['x']
	yTrain = data['train']['y']
	xTest = data['test']['x']
	yTest = data['test']['y']

	
	# scores = scoreFeatures(xTrain, yTrain)
	# bestScore, bestScoreIndex = bestSplit(scores)
	# calculateAccuracy1(xTest, yTest, bestScoreIndex[0], bestScoreIndex[1])
	scoresTest = scoreFeatures(xTest, yTest)
	bestScore, bestScoreIndex = bestSplit(scoresTest)

	x1, x2, y1, y2= [], [], [], [] 

	for k in range(200):
		if xTrain[bestScoreIndex[0], bestScoreIndex[1], k] == 1:
			x1.append(xTrain[:, :, k])
			y1.append(yTrain[k])
		else:
			x2.append(xTrain[:, :, k])
			y2.append(yTrain[k])
	
	#reshape x1, x2 array since not in correct shape 
	X1, X2 = np.ndarray((28, 28, len(x1)), dtype=int), np.ndarray((28, 28, len(x2)), dtype=int)

	for i in range(len(x1)):
		X1[:,:,i] = x1[i]

	for i in range(len(x2)):
		X2[:,:,i] = x2[i]

	#change to numpy array
	Y1 = np.array(y1)
	Y2 = np.array(y2)

	scores1 = scoreFeatures(X1, Y1)
	scores2 = scoreFeatures(X2, Y2)

	bestScore1, bestScoreIndex1 = bestSplit(scores1)
	bestScore2, bestScoreIndex2 = bestSplit(scores2)

	calculateAccuracy2(xTest, yTest, bestScoreIndex[0], bestScoreIndex[1], bestScoreIndex1[0], bestScoreIndex1[1], bestScoreIndex2[0], bestScoreIndex2[1])

	#--------------------------------------------------------------------------
	# Your implementation to answer questions on Decision Trees
	#--------------------------------------------------------------------------

	return 

if __name__ == "__main__":
	main()
	