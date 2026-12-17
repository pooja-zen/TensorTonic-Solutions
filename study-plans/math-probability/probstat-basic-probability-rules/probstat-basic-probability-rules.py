def basic_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns four probability values in the required order. Rounding them to four decimals is optional.
    """
    union = p_a + p_b - p_a_and_b
    comp_a = 1- p_a
    comp_b = 1- p_b
    a_b_c = p_a - p_a_and_b
    return [union, comp_a, comp_b, a_b_c]