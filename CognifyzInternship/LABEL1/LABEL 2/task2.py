#Task: Password Strength Checker
import re

def check_password_strength(password):
    strength = 0
    remarks = []

    # Check password length
    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Password should be at least 8 characters long.")

    # Check for uppercase letters
    if re.search(r'[A-Z]', password):
        strength += 1
    else:
        remarks.append("Include at least one uppercase letter.")

    # Check for lowercase letters
    if re.search(r'[a-z]', password):
        strength += 1
    else:
        remarks.append("Include at least one lowercase letter.")

    # Check for digits
    if re.search(r'\d', password):
        strength += 1
    else:
        remarks.append("Include at least one digit.")

    # Check for special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength += 1
    else:
        remarks.append("Include at least one special character (!@#$%^&* etc.).")

    # Determine strength level
    if strength == 5:
        return "Strong password."
    elif 3 <= strength < 5:
        return "Moderate password.\n" + "\n".join(remarks)
    else:
        return "Weak password.\n" + "\n".join(remarks)

# Example usage
user_password = input("Enter a password to check its strength: ")
print(check_password_strength(user_password))
