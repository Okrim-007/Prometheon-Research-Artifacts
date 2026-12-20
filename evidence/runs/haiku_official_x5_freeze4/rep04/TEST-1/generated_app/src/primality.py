import math

def is_prime(candidate):
    """
    Determines if a number is prime using trial-division algorithm.
    Tests divisors from 3 to sqrt(candidate) by step 2.
    
    Args:
        candidate: Integer to test for primality
        
    Returns:
        Boolean indicating if candidate is prime
    """
    if candidate < 2:
        return False
    if candidate == 2:
        return True
    if candidate % 2 == 0:
        return False
    
    sqrt_candidate = int(math.sqrt(candidate))
    for divisor in range(3, sqrt_candidate + 1, 2):
        if candidate % divisor == 0:
            return False
    
    return True
