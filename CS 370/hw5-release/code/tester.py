import random

# testDataDict = {}
# for i in [10, 20]:
#     testImg = 1000 + i
#     #every training image: 
#     distances = {}
#     for k in range(20):
#         img = 2000 + random.randint(0, 100) 
#         dist = img - testImg
#         distances[dist] = k #key = distance, value = index of image

#     distances = sorted(distances.items()) #will sort on key !! check this !!
#     testDataDict[i] = distances #storing the distances dict for each test image

# print("testDataDict: ", testDataDict)

# for key in testDataDict[10]:
#     print("testDataDict[10][key]: ", testDataDict[10][key])
#     print("key[0]: ", key[0])
#     print("key[1]: ", key[1])

# for i in range(testDataDict[10]):
#     print(i)


testDataDict = {}
for i in range(5):
    testImg =random.randint(0, 10) 
    #every training image: 
    distances = {}
    for k in range(5):
        trainImg = random.randint(100, 200)
        dist = (trainImg - testImg) #calculating euclidean distance
        # distances[dist] = k #key = distance, value = index of training image
        distances[k] = dist

    # distances = sorted(distances.items()) #will sort on key ascending !! check this !!
    distances = sorted(distances.items(), key=lambda item: item[1])
    testDataDict[i] = distances #storing the distances dict for each test image

print("testDataDict: ", testDataDict)


# distances = [{}] * 5
# for i in range(5):
# 	diction = {}
# 	for j in range(5):
# 		diction[i, j] = random.randint(0, 10) + random.randint(100, 200)
# 		diction = dict(sorted(diction.items(), key=lambda item: item[1]))
# 		distances[i] = diction
# 	print('diction: ', diction)
# print("distances: ", distances)
	

    