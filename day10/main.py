import operator
import os
from art import logo

operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv
}

def fmt(number):
    if number.is_integer():
        return str(int(number))
    return str(number)

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please try again.")

def pick_operation():
    while True:
        symbol = input(f"Pick an operation ({' '.join(operations)}): ")
        if symbol in operations:
            return symbol
        print(f"Invalid operation. Choose from: {', '.join(operations.keys())}")


def perform_operation(num1, symbol, num2):
    if symbol == "/" and num2 == 0:
        print("Error: Cannot divide by zero.")
        return num1
    answer = operations[symbol](num1, num2)
    print(f"{fmt(num1)} {symbol} {fmt(num2)} = {fmt(answer)}")
    return answer

def ask_continue(answer):
    while True:
        choice = input(f"Continue with {fmt(answer)}? (y / n / new): ").lower()
        if choice in ("y", "n", "new"):
            return choice
        print("Please type y, n or new.")

def calculator():
    while True:
        clear_screen()
        print(logo)
        num1 = get_number("What's the first number?: ")

        while True:
            symbol = pick_operation()
            num2 = get_number("What's the next number?: ")
            answer = perform_operation(num1, symbol, num2)

            continue_calc = ask_continue(answer)
            if continue_calc == 'y':
                num1 = answer
            elif continue_calc == 'n':
                print("\nGoodbye.")
                return
            elif continue_calc == 'new':
                break

if __name__ == "__main__":
    calculator()
