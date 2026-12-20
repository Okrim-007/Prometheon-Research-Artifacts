from src.primality import is_prime

def generate_first_n_primes(count: int) -> list[int]:
    """Generate the first n prime numbers.
    
    Args:
        count: Number of primes to generate
        
    Returns:
        List of the first n primes in ascending order
    """
    primes = []
    candidate = 2
    
    while len(primes) < count:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    
    return primes
