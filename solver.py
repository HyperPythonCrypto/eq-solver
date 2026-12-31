from parser import eps


def solve_eqs(equations):
    eqs = [{"vars": dict(eq["vars"]), "constant": eq["constant"]} for eq in equations]

    variables = ()
    for eq in eqs:
        for var in eq["vars"]:
            if var not in variables:
                variables += (var,)
    n = len(variables)

    if len(eqs) != n:
        return (
            f"{n} equations for {n} variables are needed; you supplied only {len(eqs)}!"
        )

    for step, var in enumerate(variables):
        found_row = None
        for row in range(step, n):
            if abs(eqs[row]["vars"].get(var, 0.0)) > eps:
                found_row = row
                break

        if found_row is None:
            return "No unique solution (equations are parallel or dependent)"

        eqs[step], eqs[found_row] = eqs[found_row], eqs[step]
        current_eq = eqs[step]

        divider = current_eq["vars"].get(var)
        for name in current_eq["vars"]:
            current_eq["vars"][name] /= divider
        current_eq["constant"] /= divider

        for row in range(step + 1, n):
            target_eq = eqs[row]
            multiplier = target_eq["vars"].get(var, 0.0)
            if abs(multiplier) < eps:
                continue

            for name, coeff in current_eq["vars"].items():
                target_eq["vars"][name] = (
                    target_eq["vars"].get(name, 0.0) - multiplier * coeff
                )
            target_eq["constant"] -= multiplier * current_eq["constant"]

    solution = {}
    for i in range(n - 1, -1, -1):
        var = variables[i]
        eq = eqs[i]

        rhs = -eq["constant"]

        for j in range(i + 1, n):
            later_var = variables[j]
            rhs -= eqs[i]["vars"].get(later_var, 0.0) * solution[later_var]

        coeff = eq["vars"].get(var, 0.0)
        solution[var] = round(rhs / coeff, 10)

    return solution
