class PrimeNumberGenerator:
    def __init__(self):
        self.primes = []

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

    def generate_primes(self, count: int) -> list[int]:
        self.primes.clear()
        num = 2
        while len(self.primes) < count:
            if self.is_prime(num):
                self.primes.append(num)
            num += 1
        return self.primes


def is_prime(n: int) -> bool:
    generator = PrimeNumberGenerator()
    return generator.is_prime(n)


def generate_primes(count: int) -> list[int]:
    generator = PrimeNumberGenerator()
    return generator.generate_primes(count)
