import sys

def min_instructions(barcode):
    known = [(i, c) for i, c in enumerate(barcode) if c != '?']
    if not known:
        return 1
    for period in range(1, len(barcode) + 1):
        slot_color = {}
        valid = True
        for pos, color in known:
            slot = pos % period
            if slot not in slot_color:
                slot_color[slot] = color
            elif slot_color[slot] != color:
                valid = False
                break
        if valid:
            return period

barcodes = sys.stdin.read().splitlines()

print("Part 1:", sum(min_instructions(b) for b in barcodes))
print("Part 2:", min_instructions("".join(barcodes)))
