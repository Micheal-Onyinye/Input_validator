from Validators.email import email_validator
from Validators.password import password_validator
from Validators.integer import integer_validator

def main():
    print("=== Welcome to the Input Validator ===\n")

    #  Email
    while True:
        user_email = input("Enter your email: ").strip()
        is_valid, message = email_validator(user_email)
        print(message)
        if is_valid:
            break  # stop asking if valid

    #  Password
    while True:
        user_password = input("Enter your password: ").strip()
        is_valid, message = password_validator(user_password)
        print(message)
        if is_valid:
            break

    #  Quantity / integer input
    while True:
        user_quantity = input("Enter quantity: ").strip()
        is_valid, result = integer_validator(user_quantity)
        if is_valid:
            print(f"Valid integer: {result}")
            break
        else:
            print(f"Invalid input: {result}")

    print("\nAll inputs are valid!")
    print(f"Email: {user_email}")
    print(f"Password: {'*' * len(user_password)}")  # hide actual password
    print(f"Quantity: {result}")

if __name__ == "__main__":
    main()
