import mathlib

def main():
    print("----- Mathematical Operations using Dynamic Library -----")
    
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("\nResults:")
    print(f"Addition: {mathlib.add(a, b)}")
    print(f"Subtraction: {mathlib.subtract(a, b)}")
    print(f"Multiplication: {mathlib.multiply(a, b)}")
    print(f"Division: {mathlib.divide(a, b)}")

if __name__ == "__main__":
    main()
