def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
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


def main():
    """Main execution function."""
    print("Computing the first 10 prime numbers...")
    primes = generate_primes(10)
    print("The first 10 prime numbers are:")
    for i, prime in enumerate(primes, 1):
        print(f"{i}. {prime}")


if __name__ == "__main__":
    main()
