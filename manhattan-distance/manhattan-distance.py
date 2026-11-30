import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    dis = sum(abs(x[i]-y[i]) for i in range (0,len(x)))
    return dis