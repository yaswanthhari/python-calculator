"""Command-line calculator: + - * / % ** with history."""

import math
import os

# ANSI colour codes (no external libraries needed)
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus by zero.")
    return a % b


def power(a, b):
    result = a ** b
    if isinstance(result, complex):
        raise ValueError("Result is not a real number.")
    return result


# Menu choice -> (name, symbol, function)
OPERATIONS = {
    "1": ("Addition", "+", add),
    "2": ("Subtraction", "-", subtract),
    "3": ("Multiplication", "*", multiply),
    "4": ("Division", "/", divide),
    "5": ("Modulus", "%", modulus),
    "6": ("Power", "**", power),
}


def format_number(value):
    """Show 8.0 as 8, and trim floating-point noise (0.1 + 0.2 -> 0.3)."""
    return f"{value:.12g}"


def show_menu():
    line = "=" * 36
    print(f"\n{CYAN}{line}")
    print(f"{BOLD}          PYTHON CALCULATOR{RESET}{CYAN}")
    print(f"{line}{RESET}")
    for key, (name, symbol, _) in OPERATIONS.items():
        print(f"  {YELLOW}[{key}]{RESET} {name:<18}{symbol}")
    print(f"  {YELLOW}[h]{RESET} History")
    print(f"  {YELLOW}[q]{RESET} Quit")
    print(f"{CYAN}{'-' * 36}{RESET}")


def get_number(prompt, last_result):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip().lower()
        if text == "ans":
            if last_result is not None:
                return last_result
            print(f"{RED}No previous answer yet.{RESET}")
            continue
        try:
            number = float(text)
        except ValueError:
            print(f"{RED}Invalid input. Please enter a number.{RESET}")
            continue
        if math.isfinite(number):
            return number
        print(f"{RED}Please enter a finite number.{RESET}")


def show_history(history):
    if not history:
        print(f"{YELLOW}No calculations yet.{RESET}")
        return
    print(f"\n{BOLD}History{RESET}")
    for index, entry in enumerate(history, start=1):
        print(f"  {index}. {entry}")


def main():
    os.system("")  # enables ANSI colours in the Windows terminal
    history = []
    last_result = None

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            break
        if choice == "h":
            show_history(history)
            continue
        if choice not in OPERATIONS:
            print(f"{RED}Invalid choice. Try again.{RESET}")
            continue

        _, symbol, operation = OPERATIONS[choice]
        print("Tip: type 'ans' to reuse the last result.")
        first = get_number("First number : ", last_result)
        second = get_number("Second number: ", last_result)

        try:
            result = operation(first, second)
            if not math.isfinite(result):
                raise OverflowError
        except (ZeroDivisionError, ValueError) as error:
            print(f"{RED}Error: {error}{RESET}")
        except OverflowError:
            print(f"{RED}Error: Result is too large.{RESET}")
        else:
            last_result = result
            entry = (f"{format_number(first)} {symbol} "
                     f"{format_number(second)} = {format_number(result)}")
            history.append(entry)
            print(f"\n{GREEN}{BOLD}Result: {entry}{RESET}")

    print(f"{CYAN}Thanks for using the calculator. Goodbye!{RESET}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
