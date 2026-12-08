import sys


def min_instructions(barcode):
    color_masks = {}
    for position, color in enumerate(barcode):
        if color != "?":
            color_masks[color] = color_masks.get(color, 0) | 1 << position
    known = sum(color_masks.values())
    pairs = [(mask, known ^ mask) for mask in color_masks.values()]

    def conflicts(distance):
        return any(mask & (others >> distance) for mask, others in pairs)

    period = 1
    while any(conflicts(d) for d in range(period, len(barcode), period)):
        period += 1
    return period


barcodes = sys.stdin.read().splitlines()

print("Part 1:", sum(min_instructions(b) for b in barcodes))
print("Part 2:", min_instructions("".join(barcodes)))
