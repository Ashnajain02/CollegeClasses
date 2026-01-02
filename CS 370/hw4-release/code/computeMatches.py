import numpy as np

# This code is part of:
#
#   CMPSCI 370: Computer Vision, Spring 2021
#   University of Massachusetts, Amherst
#   Instructor: Subhransu Maji
#
#   Homework 4

def computeMatches(f1, f2):
    matches = []
    for i in range(f1.shape[1]):
        #current feature
        feature = f1[:, i]
        min_distance = float('inf')
        best_match = -1
        for j in range(f2.shape[1]):
            #taking sum of square difference 
            distance = np.sum((feature - f2[:, j]) ** 2)
            #finding best match
            if distance < min_distance:
                min_distance = distance
                best_match = j
        if best_match != -1:
            matches.append(best_match)
        else:
            matches.append(-1)
    matches = np.array(matches)
    return matches

