from src.prime_generator import PrimeNumberGenerator, generate_primes

def main() -> None:
    generator = PrimeNumberGenerator()
    generator.primes = generate_primes(10)
    generator.count = len(generator.primes)
    print(f"First {generator.count} prime numbers:")
    for prime in generator.primes:
        print(prime)


if __name__ == "__main__":
    main()
