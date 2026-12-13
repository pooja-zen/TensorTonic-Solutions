import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    c = np.zeros((len(A),len(B[0])))
    for i in range (0,len(A)):
        for j in range (0,len(B[0])):
            c[i,j] = sum(A[i][l] * B[l][j] for l in range (0,len(A[0])))
    return c