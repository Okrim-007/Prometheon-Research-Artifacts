from src.generator import generate_first_n_primes

def main():
    """
    Application entry point. Generates and displays the first 10 prime numbers.
    """
    primes = generate_first_n_primes(10)
    print("First 10 prime numbers:")
    for prime in primes:
        print(prime)

if __name__ == "__main__":
    main()
