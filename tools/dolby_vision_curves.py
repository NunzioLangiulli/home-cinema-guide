"""Write our own reshaping curves into Dolby Vision metadata (RPU), to hide words that only a Dolby Vision decoder can show.

Each of the three components of the picture has a curve with up to eight pieces. Every decoder must apply it before anything
else (the method is public: ETSI GS CCM 001). dovi_tool writes neutral curves and cannot draw others, so this module replaces
them, one RPU at a time, and leaves the rest of the metadata as it is.

A curve is a list of (first code, value): value None keeps the codes as they are, a number turns the whole piece into that code.
"""
START = b"\0\0\0\1"
NEUTRAL = [[(0, None)]] * 3
DENOMINATOR, CODE_BITS = 23, 10


class Reader:
    def __init__(self, data):
        self.bits, self.at = "".join(f"{b:08b}" for b in data), 0

    def u(self, n):
        self.at += n
        return int(self.bits[self.at - n:self.at] or "0", 2)

    def ue(self):  # Exp-Golomb
        zeros = 0
        while not self.u(1):
            zeros += 1
        return (1 << zeros) - 1 + self.u(zeros)


def ue(v):
    return "0" * ((v + 1).bit_length() - 1) + f"{v + 1:b}"


def crc32(data):
    """CRC-32/MPEG-2."""
    c = 0xFFFFFFFF
    for byte in data:
        c ^= byte << 24
        for _ in range(8):
            c = ((c << 1) ^ 0x04C11DB7 if c & 0x80000000 else c << 1) & 0xFFFFFFFF
    return c


def mapping(curves):
    """The bits of the three curves: first where the pieces begin, then a straight line for each piece."""
    bits = ""
    for curve in curves:
        starts = [first for first, _ in curve]
        assert starts[0] == 0 and starts == sorted(set(starts)) and len(curve) <= 8, curve
        bits += ue(len(curve) - 1)
        for before, here in zip([0] + starts, starts + [2 ** CODE_BITS - 1]):
            bits += f"{here - before:0{CODE_BITS}b}"
    bits += ue(0) + ue(0)
    for curve in curves:
        for _, value in curve:
            offset = 0 if value is None else round(value / (2 ** CODE_BITS - 1) * 2 ** DENOMINATOR)
            # polynomial, first order, no interpolation; then offset and slope, each as whole part (signed) and fraction
            bits += ue(0) + ue(0) + "0" + ue(0) + f"{offset:0{DENOMINATOR}b}" + ue(1 if value is None else 0) + "0" * DENOMINATOR
    return bits


def reshape(rpu, curves):
    """One RPU, with its neutral curves replaced."""
    data = rpu.replace(b"\0\0\3", b"\0\0")
    end = data.rindex(b"\x80")
    body, check = data[:end - 4], data[end - 4:end]
    assert body[0] == 0x19 and crc32(body[1:]) == int.from_bytes(check, "big"), "not a valid RPU"
    r = Reader(body)
    r.u(8 + 6 + 11 + 4 + 4)
    assert r.u(1) and not r.u(1) and r.u(2) == 0 and r.ue() == DENOMINATOR
    r.u(2 + 1)
    assert r.ue() == CODE_BITS - 8
    r.ue(), r.ue(), r.u(1 + 3 + 1)
    assert r.u(1) and r.u(1) and not r.u(1), "only one layer, with its own metadata"
    for _ in range(3):
        r.ue()
    start, old = r.at, mapping(NEUTRAL)
    assert r.bits[start:start + len(old)] == old, "the curves are not neutral"
    r.at = after = start + len(old)
    for _ in range(3):
        r.ue()
    r.u(9 * 16 + 3 * 32 + 9 * 16 + 3 * 16 + 32 + 5 + 2 + 2 + 2 + 12 + 12 + 10)  # matrices, curve of the screen, source levels
    r.ue()
    levels = r.at  # the blocks with the light levels begin at the next whole byte
    bits = r.bits[:start] + mapping(curves) + r.bits[after:levels]
    bits += "0" * (-len(bits) % 8) + r.bits[levels + -levels % 8:]
    data = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
    data += crc32(data[1:]).to_bytes(4, "big") + b"\x80"
    out, zeros = bytearray(), 0
    for byte in data:  # no start code may appear inside
        if zeros == 2 and byte <= 3:
            out.append(3)
            zeros = 0
        out.append(byte)
        zeros = zeros + 1 if byte == 0 else 0
    return bytes(out)


def reshape_file(source, target, curves):
    """A file of RPUs as dovi_tool writes it. Scenes repeat the same RPU, so each different one is computed once."""
    units = [u for u in source.read_bytes().split(START) if u]
    new = {u: reshape(u, curves) for u in set(units)}  # most pictures of a scene share the same RPU
    target.write_bytes(b"".join(START + new[u] for u in units))
