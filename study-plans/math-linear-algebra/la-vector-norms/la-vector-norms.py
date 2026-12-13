import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    l1 = sum(abs(v[i]) for i in range (0,len(v)))
    l2 = sum(abs(v[i] )** 2 for i in range (0,len(v))) ** 0.5
    linf = max(abs(v[i]) for i in range (0,len(v)))
    return [float(l1),float(l2),float(linf)] 