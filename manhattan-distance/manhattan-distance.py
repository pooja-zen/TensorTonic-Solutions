import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    return float( sum( abs(x[i] - y[i])for i in range (0,len(x))))