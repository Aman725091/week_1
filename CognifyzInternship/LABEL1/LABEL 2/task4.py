#fibonacci serise

def generate_fibonacci(n):
    if n <= 0:
        return "Please enter a positive integer."
    
    sequence = []
    a, b = 0, 1
    
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    
    return sequence

# Example usage
try:
    terms = int(input("Enter the number of Fibonacci terms to generate: "))
    result = generate_fibonacci(terms)
    print("Fibonacci sequence:")
    print(result)
except ValueError:
    print("Invalid input. Please enter an integer.")
