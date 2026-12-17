import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    mean = sum(x[i] for i in range (0,len(x))) / len(x)
    variance = 1/ (len(x)-1) * sum( (x[i] - mean)**2 for i in range (0,len(x)))
    sd = variance ** 0.5
    output = {"variance":variance,
             "standard_deviation":sd}
    return output