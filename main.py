from parser import parse_eq
from solver import solve_eqs


def fetch_input(eq_count=None):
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


def format_eq(eq):
    terms = []
    for var, coeff in eq["vars"].items():
        val = int(coeff) if coeff.is_integer() else coeff

        if not terms:
            if val == 1:
                terms.append(var)
            elif val == -1:
                terms.append(f"-{var}")
            else:
                terms.append(f"{val}{var}")
        else:
            sign = "+" if val >= 0 else "-"
            abs_val = abs(val)
            coeff_str = "" if abs_val == 1 else str(abs_val)
            terms.append(f"{sign} {coeff_str}{var}")

    lhs = " ".join(terms) if terms else "0"
    rhs_val = -eq["constant"] or 0.0
    rhs = int(rhs_val) if rhs_val.is_integer() else rhs_val
    return f"{lhs} = {rhs}"


def run_system(equations, show_equations=True):
    parsed = []
    for eq_str in equations:
        for tokens in parse_eq(eq_str):
            parsed.append(tokens)

    solution = solve_eqs(parsed)
    if show_equations:
        print("\nSimplified Equations:")
        for eq in parsed:
            print(" ", format_eq(eq))

    if isinstance(solution, dict):
        print("\nSolution:")
        for var, val in solution.items():
            val = val or 0.0
            clean_val = int(val) if val.is_integer() else val
            print(f"  {var} = {clean_val}")
    else:
        print("\nResult:", solution)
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
