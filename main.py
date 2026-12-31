from parser import parse_eq
from solver import solve_eqs


def fetch_input(eq_count):
    if eq_count is None:
        while True:
            raw_count = input("How many equations do you have? ").strip()
            try:
                eq_count = int(raw_count)
                if eq_count <= 0:
                    print("Please enter a positive whole number.")
                    continue
                break
            except ValueError:
                print("Invalid number. Please enter an integer.")

    equations = []
    for i in range(1, eq_count + 1):
        while True:
            eq = input(f"Enter equation {i}: ").strip()
            if eq:
                equations.append(eq)
                break
            print("Equation cannot be empty. Please try again.")
    return equations


def run_system(equations, show_equations):
    parsed = [tokens for eq_str in equations for tokens in parse_eq(eq_str)]
    solution = solve_eqs(parsed)
    if show_equations:
        print("Equations:", *parsed, sep="\n")
    print("Solution:", solution)
    print("-" * 40)


def main():
    try:
        equations = fetch_input()
        run_system(equations, show_equations=len(equations) <= 10)
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
    except (ValueError, ZeroDivisionError) as exc:
        print(f"Error: {exc}")


main()
