"""B: exact residue laws, signed moments and small finite selector runs.

Run from the repository root: python3 -B scripts/check_sparse_hexadecimal_slices.py.
The small selector runs compute the rank and centres only.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


# E’s finite byte-machine, used by B to compute the common rank.
ALPHABET = "><+[],.!"


def program_at(index):
    """Zero-based length-lexicographic order over ALPHABET, starting with the empty word."""
    width = 0
    size = 1
    while index >= size:
        index -= size
        width += 1
        size *= len(ALPHABET)
    digits = []
    for _ in range(width):
        index, digit = divmod(index, len(ALPHABET))
        digits.append(ALPHABET[digit])
    return "".join(reversed(digits))


def jump_table(program):
    stack = []
    jumps = {}
    for index, op in enumerate(program):
        if op == "[":
            stack.append(index)
        if op == "]":
            if not stack:
                return None
            left = stack.pop()
            jumps[left] = index
            jumps[index] = left
    return None if stack else jumps


def short_list(program, anchor, size, cap, steps):
    """Only output of the interpreted machine enters the list. Multiple outputs are distinct."""
    jumps = jump_table(program)
    if jumps is None or cap == 0:
        return set()
    input_stream = iter([int(bit) for bit in bin(anchor)[2:]] + [2])
    cells = {}
    pointer = pc = value = 0
    have_bits = False
    seen = set()
    while steps and pc < len(program):
        steps -= 1
        op = program[pc]
        byte = cells.get(pointer, 0)
        if op == ">":
            pointer += 1
        elif op == "<":
            pointer -= 1
        elif op == "+":
            cells[pointer] = (byte + 1) % 256
        elif op == "[" and byte == 0:
            pc = jumps[pc]
        elif op == "]" and byte:
            pc = jumps[pc]
        elif op == ",":
            cells[pointer] = next(input_stream, 0)
        elif op == ".":
            value = min(size, 2 * value + byte % 2)
            have_bits = True
        elif op == "!":
            if have_bits and value < size:
                seen.add(value)
                if len(seen) == cap:
                    break
            value = 0
            have_bits = False
        pc += 1
    return seen


def last_integer_root(number, degree):
    lo, hi = 0, 1 << ((number.bit_length() + degree - 1) // degree)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**degree <= number:
            lo = mid
        else:
            hi = mid - 1
    return lo


def digit_word(bits, radix):
    return sum(bit * radix ** pos for pos, bit in enumerate(bits))


def residues(radix, s):
    weights = [0] * radix
    for j in range(2 * s + 1):
        weights[(j - s) % radix] += comb(2 * s, j)
    assert weights[0] == max(weights) and sum(weights) == 4 ** s
    return weights


def verify_moment(d, spacing, width, s):
    radix = 16 ** spacing
    n = (d + spacing - 1) // spacing
    j = 0
    while radix ** j < width + 1:
        j += 1
    assert j <= n
    fixed = sum(16 ** i for i in range(d) if i % spacing and i % 2)
    all_bits = product(range(2), repeat=n)
    centres = [6 * (16 ** d + fixed + digit_word(bits, radix)) + 2 for bits in all_bits]
    # Choose a subset, and deliberately merge centres by pushing to the next grid line.
    subset = [c for i, c in enumerate(centres) if i % 5 != 2]
    stride = 2 * max(1, width // 2)
    chosen = [c + (-c) % stride for c in subset]
    assert all(0 <= t - c <= width and not t % 2 for c, t in zip(subset, chosen))
    sums = Counter({0: 1})
    for _ in range(s):
        next_sums = Counter()
        for u, count in sums.items():
            for t in chosen:
                next_sums[u + t] += count
        sums = next_sums
    moment = sum(a * a for a in sums.values())
    rho = Fraction(residues(radix, s)[0], 4 ** s)
    bound = (4 * s + 1) * len(centres) ** (2 * s) * rho ** (n - j)
    assert moment <= bound
    return len(subset), len(set(chosen)), moment


def first_separated_background(d, spacing, root):
    scale = 16 ** d
    radius = root(scale ** 3, 5)
    free = [i for i in range(d) if i % spacing == 0]
    fixed = [i for i in range(d) if i % spacing]

    def positions(code, indices):
        return sum(((code >> j) & 1) * 16 ** i for j, i in enumerate(indices))

    def far(centre):
        w = root(centre, 12)
        return min(centre - w ** 12, (w + 1) ** 12 - centre) > radius

    for code in range(1 << len(fixed)):
        background = positions(code, fixed)
        if all(far(6 * (scale + background + positions(a, free)) + 2)
               for a in range(1 << len(free))):
            return background
    return None


def selected_centres(d):
    # Integer spacing. For small d the lower cutoff is one digit.
    spacing = max(1, (d.bit_length() - 1) // 16)
    n = (d + spacing - 1) // spacing
    background = first_separated_background(d, spacing, last_integer_root)
    if background is None:
        background = 0
    classes = [[], []]
    for a in range(1 << n):
        free = digit_word(((a >> j) & 1 for j in range(n)), 16 ** spacing)
        value = 16 ** d + background + free
        residue = value % 35
        if residue < 2:
            classes[residue].append(6 * value + 2)
    size = min(len(values) for values in classes)
    if not size:
        return None
    excluded = set()
    cap = size // d ** 3
    if cap:
        for index in range(d):
            program = program_at(index)
            excluded.update(short_list(program, d, size, cap, 1 << (d ** 2)))
    rank = next(j for j in range(size) if j not in excluded)
    return classes[0][rank], classes[1][rank]


def main():
    for base in (2, 3, 5, 8, 16, 17, 30, 256):
        for s in range(1, 65):
            residues(base, s)
    rho = Fraction(residues(16, 141)[0], 4 ** 141)
    assert rho < Fraction(6303, 100000)
    assert 100000 ** 8670 > 16 ** 8641 * 6303 ** 8670
    print('512 residue laws; s=141 proves exponent > 1/34000')
    cases = [(5, 2, 92, 3), (8, 2, 620, 4), (7, 3, 130, 4), (6, 1, 192, 3)]
    for case in cases:
        print('d, spacing, width, s:', case, 'selected, distinct, moment:', verify_moment(*case))
    for d in (6, 8, 10):
        selected = selected_centres(d)
        if selected is not None:
            assert tuple(t % 210 for t in selected) == (2, 8)
        print('small selector, d and centres:', d, selected)


if __name__ == '__main__':
    main()
