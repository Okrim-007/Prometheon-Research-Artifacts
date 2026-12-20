from src.prime_generator import PrimeNumberGenerator, generate_primes


def main() -> None:
    limit = 100
    primes = generate_primes(limit)
    print(f"Prime numbers up to {limit}:")
    print(primes)


if __name__ == "__main__":
    main()
