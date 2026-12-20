from src.generator import PrimeGenerator

def main():
    """
    Application entry point.
    Orchestrates prime generation: initializes generator, iterates until 10 primes found,
    prints results to stdout.
    """
    generator = PrimeGenerator()
    
    target_count = 10
    while generator.count < target_count:
        generator.next_prime()
    
    primes = generator.get_primes()
    print(f"First {target_count} prime numbers:")
    print(primes)
    print(f"\nTotal primes found: {len(primes)}")

if __name__ == "__main__":
    main()
