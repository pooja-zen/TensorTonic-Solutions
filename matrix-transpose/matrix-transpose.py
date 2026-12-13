import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    b = np.zeros((len(A[0]),len(A)))
    for i in range (0,len(A)):
        for j in range (0,len(A[0])):
            b[j,i] = A[i][j]
    return b
