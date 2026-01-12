import numpy as np

N = 4

A = [
    [3, 8, 9, 0],
    [1, 7, 3, 2],
    [5, 6, 4, 7],
    [9, 7, 5, 5]
]

B = [
    [6, 0, 5, 6],
    [5, 0, 9, 9],
    [3, 1, 9, 3],
    [5, 4, 1, 1]
]

npA = np.array(A)
npB = np.array(B)

print(np.matmul(npA, npB))

C = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]

for i in range(0,N):
    for j in range(0,N):
       sum = 0
       for k in range(0,N):
            sum += A[i][k]*B[k][j]    
       C[i][j] = sum


print(np.array(C))

