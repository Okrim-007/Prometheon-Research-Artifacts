import math

def is_prime(n):
    """
    Determines if a number is prime using trial division with sqrt optimization.
    
    Args:
        n: Integer to test for primality
        
    Returns:
        Boolean indicating whether n is prime
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    sqrt_n = int(math.sqrt(n))
    for i in range(3, sqrt_n + 1, 2):
        if n % i == 0:
            return False
    return True
