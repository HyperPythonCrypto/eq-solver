# Equation Solver (eq-solver)

A system of linear equations solver written from scratch in pure Python using zero external libraries. It parses raw algebraic equation strings for \(N\) arbitrary variables and solves them via Gaussian elimination.

## Features

- **Zero Dependencies:** Built entirely with core Python data structures (`str`, `list`, `tuple`, `dict`, `float`).
- **Dynamic \(N\)-Variable Support:** Automatically detects variable names across equations regardless of naming or term order.
- **Expression Simplification:** Expands nested parentheses, normalizes signs, moves variables to one side, and splits chained equations (e.g., `2x + y = x - z = 5`).
- **Numerical Stability:** Uses an epsilon tolerance (`1e-12`) to prevent floating-point rounding noise from causing false zero-division errors and catches singular/dependent systems.

## Project Structure

```text
eq_solver/
├── main.py      # CLI input loop and output formatting
├── parser.py    # String normalization, parenthesis expansion, and term extraction
└── solver.py    # Forward elimination and back-substitution engine
```

## Usage

Run `main.py` with Python 3:

```bash
python main.py
```

### Example

```text
How many equations do you have? 3
Enter equation 1: 2(x + y) - z = 9
Enter equation 2: x - 2y + 3z = 14
Enter equation 3: 3x + y = 2z + 3
Equations:
{'vars': {'x': 2.0, 'y': 2.0, 'z': -1.0}, 'constant': -9.0}
{'vars': {'x': 1.0, 'y': -2.0, 'z': 3.0}, 'constant': -14.0}
{'vars': {'x': 3.0, 'y': 1.0, 'z': -2.0}, 'constant': -3.0}
Solution: {'x': 2.0, 'y': 3.0, 'z': 4.0}
----------------------------------------
```

## Current Limitations & Future Work

- Currently supports addition, subtraction, and constant scalar multiplication (parentheses).
- Next steps: add fractional/division parsing (e.g., `1/2x`), partial pivoting, and an exact rational `Fraction` mode alongside floating-point mode.
