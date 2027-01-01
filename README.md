# Equate
### Zero-dependency linear equation parser and solver in Python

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

### Example 1 (3x3 System)

```text
How many equations do you have? 3
Enter equation 1: 2(x + y) - z = 9
Enter equation 2: x - 2y + 3z = 14
Enter equation 3: 3x + y = 2z + 3

Simplified Equations:
  2x + 2y - z = 9
  x - 2y + 3z = 14
  3x + y - 2z = 3

Solution:
  x = 2
  y = 3
  z = 4
----------------------------------------
```

### Example 2 (5x5 System with Chained Equations)

```text
How many equations do you have? 4
Enter equation 1: 2(a + b) - c + d - e = 6
Enter equation 2: a - b + 2(c - d) + 3e = 12
Enter equation 3: 3a + 2b - c - 2d + e = 4
Enter equation 4: a + b + c = 2d - e + 8 = 15

Simplified Equations:
  2a + 2b - c + d - e = 6
  a - b + 2c - 2d + 3e = 12
  3a + 2b - c - 2d + e = 4
  a + b + c = 15
  2d - e = 7

Solution:
  a = 1
  b = 2
  c = 12
  d = 5
  e = 3
----------------------------------------
```

## Current Limitations & Future Work

- Currently supports addition, subtraction, and constant scalar multiplication (parentheses).
- Next steps: add fractional/division parsing (e.g., `1/2x`), partial pivoting, and an exact rational `Fraction` mode alongside floating-point mode.
