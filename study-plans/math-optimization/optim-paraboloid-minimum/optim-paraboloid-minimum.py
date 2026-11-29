def paraboloid_minimum(a: float, b: float, c: float, d: float, e: float) -> dict:
    """
    Returns the minimizer coordinates and minimum value in a dictionary.
    """
    # 2ax + c = 0
    x_star = -c / 2 / a
    y_star = -d / 2 / b
    f_min = a * (x_star) ** 2 + c * x_star + e + b * (y_star)**2 + d * y_star
    
    output = {"x_star":x_star,"y_star":y_star, "f_min":f_min}
    return output