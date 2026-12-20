import math

def is_prime(number: int) -> bool:
    """Determine if a number is prime using trial division.
    
    Args:
        number: Integer candidate to test for primality
        
    Returns:
        True if number is prime, False otherwise
    """
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    
    # Trial division up to sqrt(number)
    limit = int(math.sqrt(number)) + 1
    for divisor in range(3, limit, 2):
        if number % divisor == 0:
            return False
    
    return True
