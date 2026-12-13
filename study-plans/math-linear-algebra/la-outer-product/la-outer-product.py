import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    m = np.zeros((len(u),len(v)))
    for i in range (0,len(u)):
        for j in range (0, len(v)):
            m[i,j] = u[i]*v[j]
    return m