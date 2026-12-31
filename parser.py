eps = 1e-12


def to_zero_forms(eq):
    if "=" not in eq:
        return [eq.strip()]
    sides = [s.strip() or "0" for s in eq.split("=")]
    return [f"({sides[i]}) - ({sides[i + 1]})" for i in range(len(sides) - 1)]


def simplify_signs(eq):
    eq = eq.replace(" ", "")

    while any(op in eq for op in ("--", "++", "-+", "+-")):
        eq = (
            eq.replace("--", "+")
            .replace("++", "+")
            .replace("+-", "-")
            .replace("-+", "-")
        )

    return eq


def to_float(num):
    if num in ("", "+"):
        return 1.0
    elif num == "-":
        return -1.0
    return float(num)


def split_term(term):
    j = 0
    while j < len(term) and (term[j].isdigit() or term[j] in ".+-"):
        j += 1
    num_part, var = term[:j], term[j:]
    return to_float(num_part), var


def expand_parentheses(eq):
    while "(" in eq:
        end = eq.find(")")
        start = eq.rfind("(", 0, end)
        expr = eq[start + 1 : end]

        i = start - 1
        while i >= 0 and (eq[i].isdigit() or eq[i] in "."):
            i -= 1
        if i >= 0 and eq[i] in "+-":
            i -= 1
        coeff = eq[i + 1 : start]

        multiply_factor = to_float(coeff)

        expr = simplify_signs(expr).replace("-", "+-")
        if expr.startswith("+-"):
            expr = expr[1:]

        expanded_terms = []
        for term in expr.split("+"):
            if not term:
                continue

            num_val, var = split_term(term)
            result = round(num_val * multiply_factor, 10)
            sign = "+" if result >= 0 else ""

            expanded_terms.append(f"{sign}{result}{var}")

        expanded_expr = "".join(expanded_terms)
        eq = simplify_signs(eq[: i + 1] + expanded_expr + eq[end + 1 :])

    return eq


def simplify_eq(tokens):
    const_sum = 0.0
    var_sums = {}

    for term in tokens:
        if not term:
            continue

        coeff, var = split_term(term)

        if var:
            var_sums[var] = round(var_sums.get(var, 0.0) + coeff, 10)
        else:
            const_sum = round(const_sum + coeff, 10)

    var_sums = {var: coeff for var, coeff in var_sums.items() if abs(coeff) > eps}
    return {"vars": var_sums, "constant": const_sum}


def parse_eq(eq):
    parsed_equations = []

    for zero_eq in to_zero_forms(eq):
        clean = simplify_signs(zero_eq)
        clean = expand_parentheses(clean)
        clean = clean.replace("-", "+-")

        if clean.startswith(("+-", "+")):
            clean = clean[1:]

        tokens = [term for term in clean.split("+") if term]
        parsed_equations.append(simplify_eq(tokens))

    return parsed_equations
