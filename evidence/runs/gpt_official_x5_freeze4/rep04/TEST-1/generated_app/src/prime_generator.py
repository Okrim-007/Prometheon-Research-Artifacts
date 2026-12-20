from typing import List

class PrimeNumberGenerator:
    def __init__(self):
        pass

    def is_prime(self, n: int) -> bool:
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    def generate_primes(self, limit: int) -> List[int]:
        primes = []
        for num in range(2, limit + 1):
            if self.is_prime(num):
                primes.append(num)
        return primes

# Expose functions for convenience

def is_prime(n: int) -> bool:
    generator = PrimeNumberGenerator()
    return generator.is_prime(n)


def generate_primes(limit: int) -> List[int]:
    generator = PrimeNumberGenerator()
    return generator.generate_primes(limit)
