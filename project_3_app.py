import string
import secrets


def build_character_pool(use_lower: bool, use_upper: bool,
                         use_digits: bool, use_symbols: bool) -> str:
    """Create a string of all possible characters based on user choices."""
    pool = ""
    if use_lower:
        pool += string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation
    return pool


def generate_password(length: int, pool: str) -> str:
    """Generate a random password of given length using the character pool."""
    if length <= 0:
        raise ValueError("Password length must be positive.")
    if not pool:
        raise ValueError("Character pool is empty.")

    # secrets.choice is more secure than random.choice
    return "".join(secrets.choice(pool) for _ in range(length))


def ask_yes_no(prompt: str) -> bool:
    """Simple yes/no question, returns True for yes, False for no."""
    while True:
        ans = input(prompt + " (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please answer with 'y' or 'n'.")


def main():
    print("=== Random Password Generator (Python) ===")

    while True:
        length_str = input("\nEnter desired password length (or 'exit' to quit): ").strip()
        if length_str.lower() in ("exit", "quit"):
            print("Goodbye! 👋")
            break

        try:
            length = int(length_str)
            if length <= 0:
                print("Length must be a positive integer.")
                continue
        except ValueError:
            print("Please enter a valid integer.")
            continue

        print("\nChoose character types to include:")
        use_lower = ask_yes_no("Include lowercase letters (a-z)?")
        use_upper = ask_yes_no("Include uppercase letters (A-Z)?")
        use_digits = ask_yes_no("Include digits (0-9)?")
        use_symbols = ask_yes_no("Include special symbols (!,@,#,...) ?")

        pool = build_character_pool(use_lower, use_upper, use_digits, use_symbols)

        if not pool:
            print("You must select at least one character type.")
            continue

        try:
            password = generate_password(length, pool)
        except ValueError as e:
            print("Error:", e)
            continue

        print("\nGenerated Password:")
        print(password)
        print("\nTip: Copy this password and store it safely.")

        again = ask_yes_no("Generate another password?")
        if not again:
            print("Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
