"""QR codes for the test clips, drawn without outside libraries.

One size only: version 4 (33 x 33 modules), error correction M, bytes. It holds up to 62 characters, enough for the address of a test,
and every code of the pack has the same size on the screen. Standard: ISO/IEC 18004.
"""
SIDE, ROOM = 33, 62
DATA, CHECK, BLOCKS = 64, 18, 2  # bytes of data, check bytes for each block, blocks

EXP = [1]
for _ in range(254):
    EXP.append(EXP[-1] << 1 ^ (0x11D if EXP[-1] & 128 else 0))
LOG = {value: power for power, value in enumerate(EXP)}


def times(a, b):
    return EXP[(LOG[a] + LOG[b]) % 255] if a and b else 0


def check_bytes(block):
    """Reed-Solomon remainder of a block."""
    generator = [1]
    for i in range(CHECK):
        generator = [a ^ times(b, EXP[i]) for a, b in zip(generator + [0], [0] + generator)]
    rest = [0] * CHECK
    for byte in block:
        first = byte ^ rest[0]
        rest = [a ^ times(first, g) for a, g in zip(rest[1:] + [0], generator[1:])]
    return rest


def bits_of(text):
    data = text.encode("ascii")
    if len(data) > ROOM:
        raise ValueError(f"too long for the code: {text}")
    bits = f"0100{len(data):08b}" + "".join(f"{b:08b}" for b in data) + "0000"
    stream = [int(bits[i:i + 8].ljust(8, "0"), 2) for i in range(0, len(bits), 8)][:DATA]
    stream += [(0xEC, 0x11)[i % 2] for i in range(DATA - len(stream))]
    size = DATA // BLOCKS
    blocks = [stream[i * size:(i + 1) * size] for i in range(BLOCKS)]
    checks = [check_bytes(b) for b in blocks]
    mixed = [b[i] for i in range(size) for b in blocks] + [c[i] for i in range(CHECK) for c in checks]
    return "".join(f"{b:08b}" for b in mixed) + "0" * 7


MASKS = (lambda r, c: (r + c) % 2, lambda r, c: r % 2, lambda r, c: c % 3, lambda r, c: (r + c) % 3, lambda r, c: (r // 2 + c // 3) % 2,
         lambda r, c: r * c % 2 + r * c % 3, lambda r, c: (r * c % 2 + r * c % 3) % 2, lambda r, c: ((r + c) % 2 + r * c % 3) % 2)


def frame():
    """The fixed parts: {(row, column): dark}. The places of the format are taken, and filled later."""
    fixed = {}
    for top, left in ((0, 0), (0, SIDE - 7), (SIDE - 7, 0)):
        for r in range(-1, 8):
            for c in range(-1, 8):
                if 0 <= top + r < SIDE and 0 <= left + c < SIDE:
                    fixed[top + r, left + c] = max(abs(r - 3), abs(c - 3)) in (0, 1, 3)
    for r in range(-2, 3):
        for c in range(-2, 3):
            fixed[26 + r, 26 + c] = max(abs(r), abs(c)) != 1
    for i in range(8, SIDE - 8):
        fixed[6, i] = fixed[i, 6] = i % 2 == 0
    for first, second in zip(*format_places()):
        fixed[first] = fixed[second] = False
    fixed[SIDE - 8, 8] = True
    return fixed


def format_places():
    """Where the 15 bits of the format go, twice, from the most significant one."""
    one = [(8, c) for c in (0, 1, 2, 3, 4, 5, 7, 8)] + [(r, 8) for r in (7, 5, 4, 3, 2, 1, 0)]
    two = [(SIDE - 1 - i, 8) for i in range(7)] + [(8, SIDE - 8 + i) for i in range(8)]
    return one, two


def format_bits(mask):
    value = rest = mask << 10  # error correction M is 00
    for i in range(4, -1, -1):
        if rest >> (i + 10) & 1:
            rest ^= 0b10100110111 << i
    return f"{(value | rest) ^ 0b101010000010010:015b}"


def penalty(grid):
    """How hard a code is to read: long runs, 2 x 2 blocks, shapes like the corners, too much of one color."""
    total = 0
    for line in [*grid, *zip(*grid)]:
        text = "".join("1" if v else "0" for v in line)
        run = 1
        for a, b in zip(text, text[1:] + "x"):
            if a == b:
                run += 1
            else:
                total += run - 2 if run >= 5 else 0
                run = 1
        total += 40 * sum(text[i:i + 11] in ("10111010000", "00001011101") for i in range(SIDE - 10))
    total += 3 * sum(grid[r][c] == grid[r + 1][c] == grid[r][c + 1] == grid[r + 1][c + 1] for r in range(SIDE - 1) for c in range(SIDE - 1))
    dark = sum(map(sum, grid)) * 100 / SIDE ** 2
    return total + 10 * int(abs(dark - 50) // 5)


def code(text):
    """The QR code as rows of True (dark) and False (light), without the light border of four modules."""
    fixed, bits = frame(), bits_of(text)
    path, up = [], True
    for right in (*range(SIDE - 1, 6, -2), 5, 3, 1):
        for r in (range(SIDE - 1, -1, -1) if up else range(SIDE)):
            path += [(r, c) for c in (right, right - 1) if (r, c) not in fixed]
        up = not up
    assert len(path) == len(bits)
    best = None
    for mask, rule in enumerate(MASKS):
        cells = dict(fixed)
        for (r, c), bit in zip(path, bits):
            cells[r, c] = (bit == "1") != (rule(r, c) == 0)
        for places in format_places():
            for place, bit in zip(places, format_bits(mask)):
                cells[place] = bit == "1"
        grid = [[cells[r, c] for c in range(SIDE)] for r in range(SIDE)]
        score = penalty(grid)
        if best is None or score < best[0]:
            best = score, grid
    return best[1]
