"""Generate secure passwords."""
import string
import secrets
import argparse

def generate_password(length=16, include_symbols=True):
    chars = string.ascii_letters + string.digits
    if include_symbols:
        chars += string.punctuation
    return ''.join(secrets.choice(chars) for _ in range(length))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--length', type=int, default=16)
    parser.add_argument('--count', type=int, default=1)
    parser.add_argument('--no-symbols', action='store_true')
    args = parser.parse_args()
    for _ in range(args.count):
        print(generate_password(args.length, not args.no_symbols))
