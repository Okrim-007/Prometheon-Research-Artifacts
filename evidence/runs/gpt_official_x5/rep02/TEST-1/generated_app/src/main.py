from src.prime_generator import PrimeNumberGenerator

def main() -> None:
    count = 10  # Generate first 10 primes
    generator = PrimeNumberGenerator(count)
    generator.generate_primes()
    for prime in generator.primes:
        print(prime)

if __name__ == '__main__':
    main()
