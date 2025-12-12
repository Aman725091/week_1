#Task: Calculator Program
def calculator():
    print("Basic Calculator")
    
    try:
        # Input numbers
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /, %): ")
        num2 = float(input("Enter second number: "))
        
        # Perform calculation based on operator
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                return "Error: Division by zero is not allowed."
            result = num1 / num2
        elif operator == '%':
            if num2 == 0:
                return "Error: Modulo by zero is not allowed."
            result = num1 % num2
        else:
            return "Invalid operator. Please use one of +, -, *, /, %."
        
        return f"Result: {result}"
    
    except ValueError:
        return "Invalid input. Please enter numeric values."

# Run the calculator
print(calculator())
