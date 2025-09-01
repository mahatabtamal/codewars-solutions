import math

def find_polynomial_root(n):
    """
    This is equivalent to finding roots of:
    (1 - x^(n+1)) / (1 - x) = 0
    
    Which means x^(n+1) = 1, excluding x = 1
    
    The roots are the (n+1)-th roots of unity except 1.
    We return the first non-trivial root: e^(2πi/(n+1))
    which translates to e^theta = cos(theta) + isin(theta).
    """
    if n == 1:
        # Special case: 1 + x = 0 has real root x = -1
        return complex(-1, 0)
    
    theta = 2 * math.pi / (n + 1)
    real = math.cos(theta)
    imaginary = math.sin(theta)
    
    return complex(real, imaginary)
