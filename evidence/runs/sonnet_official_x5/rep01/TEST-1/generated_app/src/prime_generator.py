def is_prime(n):
    """Check if a number is prime using trial division."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_primes(count):
    """Generate the first 'count' prime numbers."""
    primes = []
    candidate = 2
    while len(primes) < count:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes


if __name__ == "__main__":
    target_count = 10
    primes = generate_primes(target_count)
    print(f"The first {target_count} prime numbers are:")
    for prime in primes:
        print(prime)
