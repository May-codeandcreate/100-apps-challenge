
from shared.calculator import calculate


def main():

    print("=== Expression Calculator ===")
    print("Enter a mathematical expression.")
    print("Type 'q' to quit.")

    while True:

        expression = input("\nExpression: ")

        # Exit the calculator
        if expression.lower() == "q":
            print("Goodbye!")
            break

        try:
            result = calculate(expression)
            print(f"Result: {result}")

        except (ValueError, SyntaxError,
                ZeroDivisionError, OverflowError,
                RecursionError) as error:

            print(f"Error: {error}")


if __name__ == "__main__":
    main()
