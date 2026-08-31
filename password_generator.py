import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()?"
    return "".join(random.sample(characters, length))

if __name__ == "__main__":
    try:
        user_len = int(input("Enter desired password length (e.g. 12): "))
        if user_len <= 0:
            print("Length must be greater than 0.")
        else:
            print("Generated Password:", generate_password(user_len))
    except ValueError:
        print("Please enter a valid integer.")
