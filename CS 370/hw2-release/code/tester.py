import numpy as np

arr = np.zeros((2, 4, 3))
# print(arr)
# print("///////////////////")
# arr[:,:,0] = 10
# # arr[:,2] = 20

# print(arr)


  
array = np.arange(12).reshape(6, 2)
print("Original array : \n", array)
print("\n")

# for x in range(3):
#     for y in range(2):
#         print(np.roll(array, x+y))
#         print()
#         print(np.roll(array, [x,y]))
#         print("__________________________________")
  
# Rolling array; Shifting one place
# print("\nRolling with 1 shift : \n", np.roll(array, 3, axis = [0,1]))
# print("\nRolling with 1 shift : \n", np.roll(array, 3, axis = 0))
#print("\nRolling with 1 shift : \n", np.roll(array, [1,2]))


 
# # Rolling array; Shifting five places
# print("\nRolling with 5 shift : \n", np.roll(array, 5))
 
# # Rolling array; Shifting five places with 0th axis
# print("\nRolling with 2 shift with 0 axis : \n", np.roll(array, 2, axis = 0))

arr = [[7, 7, 3, 3, 4],
       [8, 7, 3, 8, 4],
       [3, 6, 6, 7, 3],
       [8, 8, 8, 8, 4]]

pdf = np.zeros(20)
for i in range(len(arr)):
    for j in range(len(arr[0])):
        val = int(arr[i][j])
        pdf[val] += 1

print("pdf: ", pdf)
print("pdf:  [0, 0, 0, 5, 3, 0, 2, 4, 6, 0]")
pdf = [0, 0, 0, 5, 3, 0, 2, 4, 6, 0]

cdf = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
sum = 0
for i in range(len(pdf)):
    sum = sum + pdf[i]
    cdf[i] = sum

print("cdf: ", cdf)

i = 0 
cdf_min = 0 #cdf_min : number of pixels in the first non-zero bin
while cdf[i] == 0:
    i += 1
    if cdf[i] != 0:
        cdf_min = cdf[i]
        break
    

print("cdf_min: ", cdf_min)

arr100 = [0,0, 0, 8, 2, 6]
print("nonzero: ", arr100[np.nonzero(arr100)[0][0]])
