import numpy as np 

F1 = [0.00, 0.00, 0.00, 0.00, 0.01, 0.02, 0.08, 0.29, 0.37, 0.14]
F2 = [0.00, 0.01, 0.02, 0.06, 0.20, 0.28, 0.18, 0.12, 0.04, 0.00]
F3 = [0.03, 0.18, 0.22, 0.26, 0.13, 0.03, 0.01, 0.01, 0.00, 0.00]

Sr = [0.16, 0.26, 0.28, 0.15, 0.10, 0.03, 0.02, 0.00, 0.00, 0.00]
Sg = [0.00, 0.03, 0.06, 0.20, 0.31, 0.21, 0.15, 0.03, 0.01, 0.00]
Sb = [0.00, 0.00, 0.00, 0.00, 0.01, 0.04, 0.08, 0.23, 0.35, 0.29]

def calculate_R(F, S):
    sum = 0
    for i in range(0, 10):
        sum += F[i] * S[i]
    return sum

R = np.zeros((3, 3))
S = [Sr, Sg, Sb]

for i in range(0, 3):
    R[i][0] = calculate_R(F1, S[i])
    R[i][1] = calculate_R(F2, S[i])
    R[i][2] = calculate_R(F3, S[i])

print("R: ", R)

Cturquoise = [0.2509, 0.8784, 0.8156]
Cgoldenrod = [0.6470, 0.8549, 0.1254]

#In Python, you can use the function np.linalg.inv(R) to compute the inverse of a matrix R.
R_inv = np.linalg.inv(np.array(R))
print("R_inv: ", R_inv)

bturquoise = np.matmul(R_inv, Cturquoise)
bgoldenrod = np.matmul(R_inv, Cgoldenrod)
print("bturquoise: ", bturquoise)
print("bgoldenrod: ", bgoldenrod)
