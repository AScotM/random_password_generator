#!/usr/bin/env python3
"""Generate cryptographically secure passwords using the Python standard library."""

import argparse
import secrets
import string

VERSION = '2.0.0'
SYMBOLS = '!@#$%^&*()-_=+[]{}:,.?'
AMBIGUOUS = 'O0Il1'


def generate_password(length=24, symbols=True, exclude_ambiguous=False):
    """Uniformly sample passwords that contain every enabled character class."""
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if symbols:
        groups.append(SYMBOLS)
    if exclude_ambiguous:
        groups = [''.join(c for c in group if c not in AMBIGUOUS)
                  for group in groups]
    if not len(groups) <= length <= 4096:
        raise ValueError(f'Length must be between {len(groups)} and 4096.')

    alphabet = ''.join(groups)
    # Reject candidates missing a required class to avoid composition bias.
    while True:
        password = ''.join(secrets.choice(alphabet) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-l', '--length', type=int, default=24)
    parser.add_argument('-n', '--count', type=int, default=1)
    parser.add_argument('--no-symbols', action='store_true')
    parser.add_argument('--exclude-ambiguous', action='store_true')
    parser.add_argument('--version', action='version', version=VERSION)
    args = parser.parse_args()
    if not 1 <= args.count <= 1000:
        parser.error('Count must be between 1 and 1000.')
    try:
        for _ in range(args.count):
            print(generate_password(args.length, not args.no_symbols,
                                    args.exclude_ambiguous))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
