from src.primality import is_prime

class PrimeGenerator:
    """
    Generates prime numbers sequentially.
    """
    def __init__(self):
        self.current = 2
    
    def next_prime(self):
        """
        Returns the next prime number.
        
        Returns:
            The next prime number in sequence
        """
        while not is_prime(self.current):
            self.current += 1
        result = self.current
        self.current += 1
        return result

def generate_first_n_primes(n):
    """
    Generates the first n prime numbers.
    
    Args:
        n: Number of primes to generate
        
    Returns:
        List containing the first n prime numbers
    """
    generator = PrimeGenerator()
    primes = []
    for _ in range(n):
        primes.append(generator.next_prime())
    return primes
