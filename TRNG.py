
import secrets
import random
import math


# -----------------------------------------
# 1. Generate random bits using OS CSPRNG
# -----------------------------------------

def generate_random_bits(number_of_bits):
    """
    Generate cryptographically secure random bits
    using Python's secrets module.
    """
    number_of_bytes = (number_of_bits + 7) // 8

    random_bytes = secrets.token_bytes(number_of_bytes)

    bit_string = ''.join(
        format(byte, '08b') for byte in random_bytes
    )

    return bit_string[:number_of_bits]


# -----------------------------------------
# 2. Generate a random number
# -----------------------------------------

def generate_random_number(minimum, maximum):
    return secrets.randbelow(maximum - minimum + 1) + minimum


# -----------------------------------------
# 3. Frequency test
# -----------------------------------------

def frequency_test(bit_string):
    total_bits = len(bit_string)

    zeros = bit_string.count('0')
    ones = bit_string.count('1')

    zero_percentage = (zeros / total_bits) * 100
    one_percentage = (ones / total_bits) * 100

    print("\n--- Frequency Test ---")
    print("Total bits :", total_bits)
    print("Number of 0s:", zeros)
    print("Number of 1s:", ones)

    print(f"0 percentage: {zero_percentage:.2f}%")
    print(f"1 percentage: {one_percentage:.2f}%")

    difference = abs(zeros - ones)

    if difference < total_bits * 0.05:
        print("Result: Approximately balanced")
    else:
        print("Result: Noticeable imbalance")


# -----------------------------------------
# 4. Runs test (simple demonstration)
# -----------------------------------------

def runs_test(bit_string):
    runs = 1

    for i in range(1, len(bit_string)):
        if bit_string[i] != bit_string[i - 1]:
            runs += 1

    print("\n--- Runs Test ---")
    print("Number of runs:", runs)


# -----------------------------------------
# 5. Estimate Shannon entropy
# -----------------------------------------

def calculate_entropy(bit_string):
    total = len(bit_string)

    p0 = bit_string.count('0') / total
    p1 = bit_string.count('1') / total

    entropy = 0

    if p0 > 0:
        entropy -= p0 * math.log2(p0)

    if p1 > 0:
        entropy -= p1 * math.log2(p1)

    print("\n--- Bit Entropy Estimate ---")
    print(f"Shannon entropy: {entropy:.4f} bits per bit")

    return entropy


# -----------------------------------------
# 6. Demonstrate deterministic PRNG
# -----------------------------------------

def demonstrate_prng():
    print("\n--- PRNG Demonstration ---")

    generator1 = random.Random(12345)
    generator2 = random.Random(12345)

    sequence1 = [generator1.randint(0, 255) for _ in range(5)]
    sequence2 = [generator2.randint(0, 255) for _ in range(5)]

    print("PRNG sequence 1:", sequence1)
    print("PRNG sequence 2:", sequence2)

    if sequence1 == sequence2:
        print("Same seed produces the same sequence.")


# -----------------------------------------
# 7. Main program
# -----------------------------------------

def main():
    print("TRUE RANDOM NUMBER GENERATOR")
    print("Cryptographic Randomness Demonstration")
    print("-------------------------------------")

    number_of_bits = 10000

    bits = generate_random_bits(number_of_bits)

    print("\nFirst 64 random bits:")
    print(bits[:64])

    print("\nRandom number between 1 and 100:")
    print(generate_random_number(1, 100))

    frequency_test(bits)

    runs_test(bits)

    calculate_entropy(bits)

    demonstrate_prng()


if __name__ == "__main__":
    main()
