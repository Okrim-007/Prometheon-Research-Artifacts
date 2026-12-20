from prime_generator import PrimeNumberGenerator

def main() -> None:
    limit = 100
    generator = PrimeNumberGenerator(limit)
    primes = generator.generate_primes()
    print(f"Prime numbers up to {limit}:")
    print(primes)

if __name__ == "__main__":
    main()
