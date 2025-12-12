#Task: Email Validator
import re

def is_valid_email(email):
    # Define a regular expression pattern for validating an email
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$'
    
    # Use re.match to check if the email matches the pattern
    if re.match(pattern, email):
        return True
    else:
        return False

# Example usage:
emails = ["user@example.com", "invalid-email@", "@domain.com", "name@domain", "hello@domain.co"]
for e in emails:
    print(f"{e}: {'Valid' if is_valid_email(e) else 'Invalid'}")
