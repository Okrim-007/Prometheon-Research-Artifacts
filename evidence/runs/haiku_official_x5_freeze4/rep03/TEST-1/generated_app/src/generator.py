from src.primality import is_prime

class PrimeGenerator:
    """
    Encapsulates state for prime number generation.
    Maintains count of primes found, current number being tested, and list of primes.
    """
    
    def __init__(self):
        self.count = 0
        self.current_number = 2
        self.primes_found = []
    
    def next_prime(self):
        """
        Finds and returns the next prime number.
        Updates internal state: increments count, advances current_number, appends to primes_found.
        
        Returns:
            The next prime number found
        """
        while not is_prime(self.current_number):
            self.current_number += 1
        
        prime = self.current_number
        self.primes_found.append(prime)
        self.count += 1
        self.current_number += 1
        
        return prime
    
    def get_primes(self):
        """
        Returns the list of primes found so far.
        
        Returns:
            List of prime numbers
        """
        return self.primes_found
