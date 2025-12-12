#Task: Palindrome Checker
def is_palindrome(text):
    # Remove spaces and convert to lowercase for uniform comparison
    cleaned_text = ''.join(text.split()).lower()
    
    # Check if the cleaned text is the same forwards and backwards
    return cleaned_text == cleaned_text[::-1]

# Example usage:
examples = ["madam", "racecar", "hello", "A man a plan a canal Panama"]
for word in examples:
    print(f"'{word}': {'Palindrome' if is_palindrome(word) else 'Not a palindrome'}")
