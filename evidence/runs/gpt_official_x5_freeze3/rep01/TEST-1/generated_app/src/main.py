from src.prime_generator import PrimeNumberGenerator


def main() -> None:
    limit = 100
    generator = PrimeNumberGenerator()
    primes = generator.generate_primes(limit)
    print(f"Prime numbers up to {limit}:")
    print(primes)


if __name__ == "__main__":
    main()
