"""Exact local certificates. Python 3.10+, standard library, no floating point."""
from itertools import combinations
from collections import Counter
from math import comb
from hashlib import sha256


EDGES = list(combinations(range(4), 2))[1:]  # a,b,c,d,e = 02,03,12,13,23
TARGETS = ((0,), (1,), (0, 1))


def tables(wired):
    out = []
    for mask in range(32):
        bits = tuple((mask >> j) & 1 for j in range(5))
        # Transitive closure of the adjacency matrix by bit masks.
        rows = [1, 2, 4, 8]
        if wired:
            rows[0] = rows[1] = 3
        for bit, (i, j) in zip(bits, EDGES):
            if bit:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        for v in range(4):
            for i in range(4):
                if rows[i] & (1 << v):
                    rows[i] |= rows[v]
        out.append((bits, len(set(rows)) - 1, rows))
    return out


def score(rows, S, T):
    # x^2 I_i + (1-q) I_j + (2-q) x I_union + (1-q) x J
    mask = sum(1 << i for i in T)
    i, j = S
    left, right = int(bool(rows[i] & mask)), int(bool(rows[j] & mask))
    hit = max(left, right)
    two = left * right * int(rows[i] != rows[j])
    return {(2, 0): left, (0, 0): right, (0, 1): -right,
            (1, 0): 2 * hit + two, (1, 1): -hit - two}


def delta(S, T):
    P = Counter()
    for m, h, r in tables(False):
        for n, j, w in tables(True):
            head = tuple(a + b for a, b in zip(m, n))
            if S is None:  # opposite 23
                P[head + (0, h+j)] += int(w[2] == w[3]) - int(r[2] == r[3])
            else:
                a, b = score(r, S, T), score(w, S, T)
                for (i, p), val in b.items():
                    P[head + (i, h+j+p)] += val - a[i, p]
    return {m: a for m, a in P.items() if a}


def determinant(F, G, U):
    D = Counter()
    for poly1, poly2, sign in [(F, G, 1), (U, U, -1)]:
        for m, a in poly1.items():
            for n, b in poly2.items():
                key = tuple(i+j for i, j in zip(m, n))
                D[key] += sign*a*b
                if sign == 1:
                    D[key[:-1]+(key[-1]+1,)] -= a*b
    return {m: a for m, a in D.items() if a}


def certify(name, P, degree=14):
    # Multiply by (1+r)^degree after q=r/(1+r).
    C = Counter()
    for m, a in P.items():
        h = m[-1]
        if not 0 <= h <= degree:
            raise ArithmeticError((name, m))
        for j in range(degree-h+1):
            C[m[:-1]+(h+j,)] += a * comb(degree-h, j)
    if not C or min(C.values()) < 0:
        raise ArithmeticError((name, min(C.items(), key=lambda z: z[1])))
    items = sorted((m, a) for m, a in C.items() if a)
    digest = sha256(repr(items).encode('ascii')).hexdigest()
    print(name, len(items), 'positive, 0 negative, sha256', digest)
    return len(items)


def opposite():
    # Subtract q(1+e)(ad-bc)^2 from the unwired/wired cross difference.
    P = Counter(delta(None, None))
    for e in (0, 1):
        for i, v in enumerate([1, -2, 1]):
            P[2-i, i, i, 2-i, e, 0, 1] -= v
    if min(P.values()) < 0:
        raise ArithmeticError('opposite-port residual')
    print('Opposite-port residual:', len(+P), 'positive, 0 negative')


def main():
    total = 0
    for S in [(2, 3), (0, 2)]:
        F, G, U = [delta(S, T) for T in TARGETS]
        for label, poly in [('F', F), ('G', G), ('-U', {m:-v for m,v in U.items()}),
                            ('det', determinant(F, G, U))]:
            total += certify(str(S)+' '+label, poly)
    print('Eight transformed polynomials:', total, 'positive coefficients in total')
    opposite()
    print('PASS')


if __name__ == '__main__':
    main()
