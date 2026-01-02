import random
import numpy as np
import time
import math

# This code is part of:
#
#   CMPSCI 370: Computer Vision, Spring 2021
#   University of Massachusetts, Amherst
#   Instructor: Subhransu Maji
#
#   Homework 4

def ransac(matches, c1, c2):
    inlier_list = []
    best_transf = None
    max_inlier = 0
    threshold=10
    max_iterations=1000

    for i in range(max_iterations):
        # Randomly sample two matches
        match1, match2 = np.random.choice(len(matches), size=2, replace=False)
        #Aquire all 4 points needed for calculations
        x1, y1, a = c1[:, match1]
        x2, y2, b = c1[:, match2]
        x1_prime, y1_prime, c = c2[:, matches[match1]]
        x2_prime, y2_prime, d = c2[:, matches[match2]]
        # Compute the scale and translation parameters
        s = (np.sqrt((x1_prime - x2_prime)**2 + (y1_prime - y2_prime)**2)) / (np.sqrt((x1 - x2)**2 + (y1 - y2)**2))
        tx = x1_prime - (s * x1)
        ty = y1_prime - (s * y1)
        translation = [tx, ty, s]

        inliers = []
        inlier_count = 0
        
        #Compute the number of inliers based of the translation of each point: 
        for j in range(len(matches)):
            x, y, a = c1[:, j]
            x_prime, y_prime, b = c2[:, matches[j]]
            transformed_x = (x_prime - tx) / s
            transformed_y = (y_prime - ty) / s
            distance = (x - transformed_x)**2 + (y-transformed_y)**2 
            if distance < threshold:
                inlier_count += 1
                inliers.append(j)
        if inlier_count > max_inlier:
            max_inlier = inlier_count
            inlier_list = inliers
            best_transf = translation
    return [inlier_list, best_transf]
