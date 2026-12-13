import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 projection of u onto v.
    """
    num = np.dot(u,v)
    denom = np.dot(v,v)

    result = np.zeros((len(v)))
    for i in range (0,len(v)):
        result[i] = num/denom * v[i]
        
    return result