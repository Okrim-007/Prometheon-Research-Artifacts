from src.prime_generator import PrimeNumberGenerator, generate_primes

def main() -> None:
    count = 10  # Number of primes to generate
    prime_gen = PrimeNumberGenerator(count)
    prime_gen.primes = generate_primes(prime_gen.count)
    print(f"First {prime_gen.count} prime numbers:")
    for prime in prime_gen.primes:
        print(prime)


if __name__ == "__main__":
    main()
