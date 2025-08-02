import random
import string

def generate_password(length, use_upper=True, use_digits=True, use_special=True):
    # Basic character set includes lowercase letters
    characters = string.ascii_lowercase

    # Add character types based on user preference
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    if length < 1:
        return "Password length must be at least 1."
    if not characters:
        return "No characters available to generate the password."

    # Randomly select characters to form the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Enter desired password length: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # Optional complexity preferences
    use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include digits? (y/n): ").lower() == 'y'
    use_special = input("Include special characters? (e.g., !@#) (y/n): ").lower() == 'y'

    # Generate and display the password
    password = generate_password(length, use_upper, use_digits, use_special)
    print(f"Generated password: {password}")

if __name__ == "__main__":
    main()
