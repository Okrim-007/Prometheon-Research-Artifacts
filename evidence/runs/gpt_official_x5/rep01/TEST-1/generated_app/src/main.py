from src.prime_generator import PrimeNumberGenerator

def main():
    generator = PrimeNumberGenerator()
    count = 10  # Generate first 10 primes
    primes = generator.generate_primes(count)
    for prime in primes:
        print(prime)

if __name__ == '__main__':
    main()
