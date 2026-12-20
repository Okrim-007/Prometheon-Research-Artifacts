from src.prime_generator import PrimeNumberGenerator


def main() -> None:
    generator = PrimeNumberGenerator()
    primes = generator.generate_primes(10)
    for prime in primes:
        print(prime)


if __name__ == "__main__":
    main()
