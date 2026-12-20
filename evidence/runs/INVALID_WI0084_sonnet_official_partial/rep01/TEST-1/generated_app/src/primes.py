def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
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


def main():
    """Entry point: generate and print the first 10 prime numbers."""
    primes = generate_primes(10)
    print("The first 10 prime numbers are:")
    for prime in primes:
        print(prime)


if __name__ == "__main__":
    main()
