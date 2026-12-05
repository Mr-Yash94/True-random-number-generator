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
## References and Learning Resources

The following open-source repositories and official documentation were referred to while studying the concepts of True Random Number Generation, entropy sources, cryptographically secure random generation, and statistical testing.

1. **neoTRNG:** https://github.com/stnolting/neoTRNG  
   Referred to for understanding physical entropy sources, ring oscillators, and hardware TRNG architecture.

2. **Python Secrets Module:** https://github.com/python/cpython/blob/main/Doc/library/secrets.rst  
   Referred to for understanding OS-based cryptographically secure random number generation and Python's `secrets` module.

3. **NIST Statistical Test Suite:** https://github.com/terrillmoore/NIST-Statistical-Test-Suite  
   Referred to for learning about statistical testing of random-number generators.

4. **Secworks TRNG:** https://github.com/secworks/trng  
   Referred to for understanding entropy sources, CSPRNG architecture, and hardware TRNG design.
   
## Note
This is an educational software demonstration using the operating system's cryptographically secure random source. It does not directly implement a physical hardware TRNG.
