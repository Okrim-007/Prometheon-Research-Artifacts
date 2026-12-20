from src.generator import generate_first_n_primes

def main():
    """Application entry point. Generate and display the first 10 primes."""
    primes = generate_first_n_primes(10)
    print("First 10 prime numbers:")
    print(primes)

if __name__ == "__main__":
    main()
