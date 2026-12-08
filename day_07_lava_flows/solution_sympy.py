import sys

from sympy import Symbol, linsolve


def read_equations(lines):
    x_equations, y_equations = [], []
    for line in lines:
        words = line.split()
        location = Symbol(words[0])
        if words[2] == "at":
            left = location
            dx, dy = map(int, words[3].split(","))
        elif words[3] == "from":
            left = location - Symbol(words[4])
            dx, dy = map(int, words[2].split(","))
        else:
            left = 2 * location - Symbol(words[3]) - Symbol(words[5])
            dx, dy = 0, 0
        x_equations.append(left - dx)
        y_equations.append(left - dy)
    return x_equations, y_equations


def solve_system(equations):
    symbols = set().union(*(equation.free_symbols for equation in equations))
    unknowns = sorted(symbols, key=str)
    values = next(iter(linsolve(equations, unknowns)))
    return dict(zip(unknowns, values))


x_equations, y_equations = read_equations(sys.stdin.read().splitlines())
x, y = solve_system(x_equations), solve_system(y_equations)

for part, name in enumerate(("SHOVEL", "X"), start=1):
    location = Symbol(name)
    if location in x:
        print(f"Part {part}: {x[location]},{y[location]}")
