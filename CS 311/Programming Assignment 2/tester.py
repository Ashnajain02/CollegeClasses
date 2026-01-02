
from tkinter import W
import numpy as np

image = [  [[1,2,3],  [1,2,3], [1,2,3]],
            [[1,2,3], [1,1,3], [1,2,3]],
            [[1,2,3], [11,12,13], [1,2,3]] ]
image = [ [1, 1] , [100, 2], 0]
image[2] = [2,2]
table = []

table = []
for h in range(3):
    arr = []
    for w in range(3):
        arr += [[h,w]]
    table += [arr]
table[1][2] = [1000, 2000] 
print(table[1][2])

coordinates = [1, 2, 4, 5]

for i in range(len(coordinates)-1, -1, -1):
    print(coordinates[i])

print(coordinates[::-1])
