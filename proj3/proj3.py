import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements of {name} row-wise:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        matrix.append(row)
    return np.array(matrix)

def display_matrix(title, matrix):
    print(f"\n{title}:")
    print(matrix)

def main():
    print("=" * 45)
    print("        MATRIX OPERATIONS TOOL")
    print("=" * 45)
    A = input_matrix("Matrix A")
    while True:
        print("\nCurrent Matrix A:")
        print(A)
        print("\nChoose an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Transpose of A")
        print("5. Determinant of A")
        print("6. Change Matrix A")
        print("7. Exit")
        choice = input("Enter your choice (1–7): ")
        try:
            if choice == "1":
                B = input_matrix("Matrix B")
                result = A + B
                display_matrix("A + B", result)
            elif choice == "2":
                B = input_matrix("Matrix B")
                result = A - B
                display_matrix("A - B", result)
            elif choice == "3":
                B = input_matrix("Matrix B")
                result = np.dot(A, B)
                display_matrix("A × B", result)
            elif choice == "4":
                result = A.T
                display_matrix("Transpose of A", result)
            elif choice == "5":
                det = np.linalg.det(A)
                print(f"\nDeterminant of A: {det:.2f}")
            elif choice == "6":
                print("\nRe-enter Matrix A")
                A = input_matrix("Matrix A")
                print("Matrix A updated successfully!")
            elif choice == "7":
                print("\nExiting Matrix Operations Tool. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1–7.")
        except ValueError:
            print("Error: Invalid input or incompatible matrix dimensions.")
        except Exception as e:
            print(f"Error: {e}")
if __name__ == "__main__":
    main()
