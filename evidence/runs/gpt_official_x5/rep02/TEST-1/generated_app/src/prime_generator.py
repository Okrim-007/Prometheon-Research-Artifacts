from typing import List

class PrimeNumberGenerator:
    def __init__(self, count: int):
        self.count = count
        self.primes: List[int] = []

    def generate_primes(self) -> None:
        self.primes = []
        num = 2
        while len(self.primes) < self.count:
            if is_prime(num):
                self.primes.append(num)
            num += 1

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
