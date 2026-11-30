import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    trace = 0
    for i in range (0,len(A)):
        for j in range (0,len(A[0])):
            if i == j :
                trace = trace + A[i][j]
    # Write code here
    return trace