import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    num = sum(a[i] * b[i] for i in range (0,len(a)))
    denom = (sum(a[i] **2 for i in range (0,len(a))) * sum(b[i] **2 for i in range (0,len(a))))**0.5
    if denom != 0:
        return float(num/denom)
    else:
        return float(0)