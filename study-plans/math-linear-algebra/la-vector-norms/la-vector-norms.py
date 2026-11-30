import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    v1 =  sum(abs(v[i]) for i in range (0,len(v)))
    v2 = np.sqrt(sum(v[i]**2 for i in range (0,len(v))))
    v_inf = max(abs(v[i]) for i in range (0,len(v)))
    output = np.array([v1, v2, v_inf])
    return output