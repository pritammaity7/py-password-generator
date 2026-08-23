#!/usr/bin/env python3
"""Generate random passwords using the secrets module."""
import argparse
import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+"


def generate(length=16, use_symbols=True):
    alphabet = LOWER + UPPER + DIGITS
    if use_symbols:
        alphabet += SYMBOLS
    # guarantee at least one of each class
    pool = [secrets.choice(LOWER), secrets.choice(UPPER),
            secrets.choice(DIGITS)]
    if use_symbols:
        pool.append(secrets.choice(SYMBOLS))
    pool += [secrets.choice(alphabet) for _ in range(length - len(pool))]
    secrets.SystemRandom().shuffle(pool)
    return "".join(pool)


def main():
    ap = argparse.ArgumentParser(description="Random password generator")
    ap.add_argument("-l", "--length", type=int, default=16)
    ap.add_argument("-n", "--count", type=int, default=1)
    ap.add_argument("--no-symbols", action="store_true")
    args = ap.parse_args()

    if args.length < 4:
        raise SystemExit("Length must be at least 4")
    for _ in range(args.count):
        print(generate(args.length, not args.no_symbols))


if __name__ == "__main__":
    main()