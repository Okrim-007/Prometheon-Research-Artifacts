from prime_generator import PrimeNumberGenerator

def main() -> None:
    limit = 100
    generator = PrimeNumberGenerator(limit)
    primes = generator.generate_primes()
    for prime in primes:
        print(prime)

if __name__ == "__main__":
    main()
