from typing import List

class PrimeNumberGenerator:
    def __init__(self):
        self._primes = []

    def generate_primes(self, limit: int) -> List[int]:
        self._primes = []
        for num in range(2, limit + 1):
            if is_prime(num):
                self._primes.append(num)
        return self._primes


def is_prime(n: int) -> bool:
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


def generate_primes(limit: int) -> List[int]:
    generator = PrimeNumberGenerator()
    return generator.generate_primes(limit)
