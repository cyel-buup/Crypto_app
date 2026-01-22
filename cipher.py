import string

ALPHABET = string.ascii_uppercase
BASE = 26 * 26
MULT = 7  # harus coprime dengan 26


def char_to_num(c):
    return ALPHABET.index(c)


def num_to_chars(n):
    return ALPHABET[n // 26] + ALPHABET[n % 26]


def key_seed(key):
    return sum(char_to_num(c) for c in key.upper() if c in ALPHABET) % BASE


def encrypt(plaintext, key):
    plaintext = plaintext.upper()
    seed_prev = key_seed(key)
    cipher = ""

    for i, char in enumerate(plaintext):
        if char not in ALPHABET:
            continue

        rotor_offset = (seed_prev + i * i) % 26
        p = (char_to_num(char) + rotor_offset) % 26

        seed = (MULT * p + seed_prev + i) % BASE
        letters = num_to_chars(seed)

        digit = (seed + seed_prev + i) % 10
        cipher += letters + str(digit)

        seed_prev = seed

    return cipher


def decrypt(ciphertext, key):
    seed_prev = key_seed(key)
    plaintext = ""

    for i in range(0, len(ciphertext), 3):
        block = ciphertext[i:i+3]
        if len(block) < 3:
            break

        l1, l2, d = block
        seed = char_to_num(l1) * 26 + char_to_num(l2)

        expected_digit = (seed + seed_prev + (i // 3)) % 10
        if int(d) != expected_digit:
            raise ValueError("Ciphertext rusak / dimodifikasi")

        raw_p = (seed - seed_prev - (i // 3)) * pow(MULT, -1, BASE) % 26
        rotor_offset = (seed_prev + (i // 3) ** 2) % 26
        p = (raw_p - rotor_offset) % 26

        plaintext += ALPHABET[p]
        seed_prev = seed

    return plaintext
