import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    b= 0
    for i in range (0,len(A)):
        for j in range (0,len(A[0])):
            if i == j:
                b = b+ A[i][j]
    return b