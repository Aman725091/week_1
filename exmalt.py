import numpy as np

# Step 1: Accept matrix dimensions
m = int(input("Enter rows for Matrix A: "))
n = int(input("Enter columns for Matrix A: "))
p = int(input("Enter rows for Matrix B: "))
q = int(input("Enter columns for Matrix B: "))

# Step 2: Check matrix multiplication condition
if n != p:
    print("Matrix multiplication not possible. Columns of A must equal rows of B.")
else:
    # Step 3: Accept elements of matrix A
    print("Enter elements for Matrix A:")
    A = []
    for i in range(m):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        A.append(row)

    # Step 4: Accept elements of matrix B
    print("Enter elements for Matrix B:")
    B = []
    for i in range(p):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        B.append(row)

    # Step 5: Convert to NumPy arrays and multiply
    A = np.array(A)
    B = np.array(B)
    product = np.dot(A, B)

    # Step 6: Display result
    print("Matrix A:")
    print(A)
    print("Matrix B:")
    print(B)
    print("Product of A and B:")
    print(product)
