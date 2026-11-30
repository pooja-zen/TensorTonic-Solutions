import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a2 = sum(a[i]**2 for i in range (0,len(a)))
    b2 = sum(b[i]**2 for i in range (0,len(a)))
    if a2 and b2 != 0:
        sim = sum(a[i]*b[i] for i in range (0, len(a)))/(a2*b2)**0.5
    else:
        sim = float(0)
    return sim