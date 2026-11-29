def quadratic_minimum(a: float, b: float, c: float) -> dict:
    """
    Returns the minimizer and minimum value in a dictionary.
    """
    

        # 2ax + b = 0
    x_star = -b / 2 / a
    f_min = a * (x_star) ** 2 + b * x_star + c 
    
    output = {"x_star":x_star, "f_min":f_min}
    return output