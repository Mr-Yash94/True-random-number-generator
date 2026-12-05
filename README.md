# True-random-number-generator
A Python-based demonstration of cryptographically secure random bit generation using the operating system random source, with basic statistical analysis.
# True Random Number Generator (TRNG)

## Project Description
This project demonstrates cryptographically secure random bit generation using Python's `secrets` module.

The program obtains random bytes from the operating system's secure random source, converts them into binary bits, and performs basic statistical analysis.

## Features
- Secure random bit generation using Python `secrets`
- Random number generation within a specified range
- Frequency test to check the balance of zeros and ones
- Runs test to count consecutive groups of identical bits
- Shannon entropy calculation
- Comparison between PRNG and cryptographically secure random generation

## Technologies Used
- Python
- Python `secrets` module
- Python `random` module

## How to Run
1. Install Python.
2. Download or clone this repository.
3. Run:

```bash
python TRNG.py
```

## Note
This is an educational software demonstration using the operating system's cryptographically secure random source. It does not directly implement a physical hardware TRNG.
