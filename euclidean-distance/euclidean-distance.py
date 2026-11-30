import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    dis = (sum((x[i]-y[i])**2 for i in range (0,len(x))))**0.5
    # Write code here
    return dis