from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.sort(x)
    n = len(x)
    mean = sum(x[i] for i in range (0,len(x))) / len(x)
    if n%2!=0:
        median = x[int(n/2+0.5-1)]
    else:
        median = (x[int(n/2-1)] + x[int(n/2)])/2
   
    counts =Counter(x)
    mode = counts.most_common(1)[0][0]
            
        
    output = {"mean":mean,
             "median":median,
             "mode":mode}
    return output