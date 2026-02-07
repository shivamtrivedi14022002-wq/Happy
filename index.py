# Improved Password Generator
import secrets
import string

def generate_password(length, use_lowercase, use_uppercase, use_digits, use_specials):
    pools = []
    if use_lowercase:
        pools.append(string.ascii_lowercase)
    if use_uppercase:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_specials:
        pools.append(string.punctuation)

    if not pools:
        raise ValueError("No character types selected! Choose at least one type.")

    # Ensure length is at least the number of selected categories so each chosen type can appear at least once
    if length < len(pools):
        raise ValueError(f"Password length must be at least {len(pools)} to include each selected character type.")

    # Pick at least one char from each selected pool to guarantee presence
    password_chars = [secrets.choice(pool) for pool in pools]

    # Fill the rest from the combined pool
    combined = "".join(pools)
    remaining = length - len(password_chars)
    password_chars += [secrets.choice(combined) for _ in range(remaining)]

    # Shuffle securely and return
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def main():
    print("===== Password Generator =====")

    try:
        length = int(input("Enter the desired password length: "))
        if length <= 0:
            print("Length must be positive.")
            return
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    print("\nChoose character types to include:")
    use_lowercase = input("Include lowercase letters? (y/n): ").strip().lower() == 'y'
    use_uppercase = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
    use_digits = input("Include digits? (y/n): ").strip().lower() == 'y'
    use_specials = input("Include special characters? (y/n): ").strip().lower() == 'y'

    try:
        password = generate_password(length, use_lowercase, use_uppercase, use_digits, use_specials)
    except ValueError as e:
        print("Error:", e)
        return

    print("\nGenerated Password:")
    print(password)
    print("==============================")

if '_name_' == "_main_":
    main()