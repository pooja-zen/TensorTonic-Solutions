import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    output = sum(x[i]*y[i] for i in range (0,len(x)))
    # Write code here
    return output