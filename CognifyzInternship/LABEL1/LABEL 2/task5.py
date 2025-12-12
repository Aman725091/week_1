def count_words_in_file(filename):
    try:
        with open(filename, 'r') as file:
            text = file.read().lower()  # Read and convert text to lowercase

        # Remove punctuation and split into words
        words = ''.join(char if char.isalnum() or char.isspace() else ' ' for char in text).split()

        word_count = {}
        for word in words:
            word_count[word] = word_count.get(word, 0) + 1

        # Sort the words alphabetically and print the counts
        for word in sorted(word_count):
            print(f"{word}: {word_count[word]}")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
filename = input("Enter the filename (e.g., example.txt): ")
count_words_in_file(filename)
