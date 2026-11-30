import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A1 = np.zeros((len(A[0]),len(A)))
    for i in range (0, len(A[0])):
        for j in range (0,len(A)):
            A1[i,j] = A[j][i]
    return A1
