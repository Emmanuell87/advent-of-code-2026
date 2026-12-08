import sys
from math import inf

LIMIT = 9999


def press(button, value):
    op = button[1:-1]
    if op == "bksp":
        return value // 10
    if op == "oct":
        return int(f"{value:o}")
    if "->" in op:
        old, new = op.split("->")
        return int(str(value).replace(old, new))
    if op.startswith("/"):
        return value // int(op[1:])
    if op.startswith("*"):
        return value * int(op[1:])
    return int(str(value) + op)


def reachable(buttons, max_presses=inf, limit=inf):
    step = 0 if max_presses == inf else 1
    depth = {0: 0}
    stack = [0]
    while stack:
        value = stack.pop()
        if depth[value] >= max_presses:
            continue
        for button in buttons:
            result = press(button, value)
            presses = depth[value] + step
            if result <= limit and presses < depth.get(result, inf):
                depth[result] = presses
                stack.append(result)
    return set(depth)


buttons = sys.stdin.read().split()

print("Part 1:", sum(reachable(buttons, max_presses=3)))
print("Part 2:", sum(reachable(buttons, limit=LIMIT)))
