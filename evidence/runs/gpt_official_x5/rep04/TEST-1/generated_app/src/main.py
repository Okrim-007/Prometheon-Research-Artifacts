from src.prime_generator import PrimeNumberGenerator

def main() -> None:
    generator = PrimeNumberGenerator()
    count = 20
    generator.generate(count)
    primes = generator.get_primes()
    print(f"First {count} prime numbers:")
    print(primes)

if __name__ == "__main__":
    main()
