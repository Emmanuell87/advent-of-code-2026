import sys
from fractions import Fraction


def read_equations(lines):
    # an equation (terms, (x, y)) means: sum of coefficient * name = constant
    equations = []
    for line in lines:
        words = line.split()
        location = words[0]
        if words[2] == "at":
            terms = {location: 1}
            constant = tuple(map(int, words[3].split(",")))
        elif words[3] == "from":
            terms = {location: 1, words[4]: -1}
            constant = tuple(map(int, words[2].split(",")))
        else:
            terms = {location: 2, words[3]: -1, words[5]: -1}
            constant = (0, 0)
        equations.append((terms, constant))
    return equations


def substitute(terms, constant, table):
    while pending := [name for name in terms if name in table]:
        name = pending[0]
        coefficient = terms.pop(name)
        row, (x, y) = table[name]
        for other, value in row.items():
            terms[other] = terms.get(other, 0) + value * coefficient
        constant = (constant[0] - x * coefficient, constant[1] - y * coefficient)
    return {name: value for name, value in terms.items() if value != 0}, constant


def build_table(equations):
    # table[name] = (row, (x, y)) means: name = sum of the row + constant
    table = {}
    for terms, constant in equations:
        terms, constant = substitute(terms, constant, table)
        if terms:
            name, coefficient = terms.popitem()
            row = {other: -Fraction(value, coefficient) for other, value in terms.items()}
            table[name] = (row, tuple(Fraction(n, coefficient) for n in constant))
    return table


table = build_table(read_equations(sys.stdin.read().splitlines()))

for part, location in enumerate(("SHOVEL", "X"), start=1):
    # the query is the equation "location = 0", so the value comes back negated
    terms, (x, y) = substitute({location: 1}, (0, 0), table)
    if not terms:
        print(f"Part {part}: {-x},{-y}")
