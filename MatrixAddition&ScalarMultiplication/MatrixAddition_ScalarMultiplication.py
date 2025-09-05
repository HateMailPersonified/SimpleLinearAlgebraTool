print("Welcome to the Matrix Addition and Scalar Multiplication Program!")

matrix1, matrix2 = None, None  # start as None

def print_matrix(matrix, name="Matrix"):
    print(f"{name}:")
    for row in matrix:
        print(" ".join(map(str, row)))

while True:
    print("\nMenu \n 1. Matrix 1 \n 2. Matrix 2 \n 3. Add Matrices \n 4. Scalar Multiplication \n 5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        rows = int(input("Enter number of rows for Matrix 1: "))
        cols = int(input("Enter number of columns for Matrix 1: "))
        matrix1 = []
        for i in range(rows):
            while True:
                row = list(map(int, input(f"Enter row {i + 1} (space-separated values): ").split()))
                if len(row) != cols:
                    print(f"Please enter exactly {cols} values.")
                else:
                    matrix1.append(row)
                    break
        print_matrix(matrix1, "Matrix 1")

    elif choice == '2':
        rows = int(input("Enter number of rows for Matrix 2: "))
        cols = int(input("Enter number of columns for Matrix 2: "))
        matrix2 = []
        for i in range(rows):
            while True:
                row = list(map(int, input(f"Enter row {i + 1} (space-separated values): ").split()))
                if len(row) != cols:
                    print(f"Please enter exactly {cols} values.")
                else:
                    matrix2.append(row)
                    break
        print_matrix(matrix2, "Matrix 2")

    elif choice == '3':
        if matrix1 is None or matrix2 is None:
            print("Please enter both matrices first.")
            continue
        if len(matrix1) != len(matrix2) or len(matrix1[0]) != len(matrix2[0]):
            print("Matrices must have the same dimensions for addition.")
            continue
        result = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(matrix1, matrix2)]
        print_matrix(result, "Result of Matrix Addition")

    elif choice == '4':
        if matrix1 is None or matrix2 is None:
            print("Please enter both matrices first.")
            continue
        scalar = int(input("Enter the scalar value for multiplication: "))
        result1 = [[element * scalar for element in row] for row in matrix1]
        result2 = [[element * scalar for element in row] for row in matrix2]
        print_matrix(result1, "Matrix 1 after scalar multiplication")
        print_matrix(result2, "Matrix 2 after scalar multiplication")

    elif choice == '5':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1–5.")
