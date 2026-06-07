import secrets
import string
import math


def calculate_entropy(length: int, pool_size: int) -> float:
    """Calculate password entropy in bits.

    Entropy estimates how hard a password is to guess by measuring the
    number of possible combinations. Higher is better.
    """
    return length * math.log2(pool_size)


def get_password_length() -> int | None:
    """Ask the user for a password length and validate the input."""
    while True:
        user_input = input("Enter desired password length (or type 'quit' to exit): ").strip()
        if user_input.lower() == "quit":
            return None

        try:
            length = int(user_input)
        except ValueError:
            print("Please enter a whole number like 12 or 16.")
            continue

        if length <= 0:
            print("Password length must be greater than zero.")
            continue

        if length < 8:
            print("Warning: NIST recommends at least 15 characters for stronger passwords.")

        return length


def generate_password(length: int) -> str:
    """Generate a secure password using the secrets module."""
    # Use the secure secrets module because it uses OS entropy.
    # The random module is not safe for password generation because it is predictable.
    pool = string.ascii_letters + string.digits + string.punctuation
    password_chars: list[str] = []

    for _ in range(length):
        password_chars.append(secrets.choice(pool))

    # Use join() instead of += to avoid building strings in O(n^2) time.
    return "".join(password_chars)


def get_strength_label(entropy: float) -> str:
    """Return a human-friendly strength label based on entropy."""
    if entropy < 40:
        return "Weak"
    if entropy < 60:
        return "Fair"
    if entropy < 80:
        return "Strong"
    return "Excellent"


def main() -> None:
    """Main program loop for generating passwords."""
    pool_size = len(string.ascii_letters + string.digits + string.punctuation)

    while True:
        length = get_password_length()
        if length is None:
            print("Goodbye!")
            break

        password = generate_password(length)
        entropy = calculate_entropy(length, pool_size)
        strength = get_strength_label(entropy)

        print("\nGenerated password:", password)
        print(f"Entropy: {entropy:.2f} bits ({strength})\n")


if __name__ == "__main__":
    main()
