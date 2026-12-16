"""Separate SymPy audit. Build formal boundary masses, not the replacement score.
Requires SymPy (tested with 1.14.0). Run with python audit.py.
"""
from itertools import combinations, product
from collections import Counter
from math import comb
from hashlib import sha256
from pathlib import Path
import sympy as sp

q, x = sp.symbols('q x')
k = 1-q
activities = sp.symbols('a b c d e')
edge_map = dict(zip(list(combinations(range(4), 2))[1:], activities))
gens = (*activities, x, q)
targets = [(0,), (1,), (0, 1)]


def direct(S, wired):
    i, j = S
    edges = [edge for edge in edge_map if edge != S]
    w = edge_map[S]
    a = x**2+k*x
    b = k+k*x
    H = a+b
    rho = w/q
    E = rho*H+(1+w)*x
    # Formal port mass, link status, vertex to which the mark belongs.
    rows = [(1-H, False, None), (a, False, i), (b, False, j),
            (rho-E, True, None), (E, True, i)]
    results = [0]*4
    for bits in product([0, 1], repeat=4):
        lab = '0023' if wired else '0123'
        m = 1
        for on, (u, v) in zip(bits, edges):
            if on:
                lab = lab.replace(lab[u], lab[v])
                m *= edge_map[u, v]
        m *= q**(len(set(lab))-1)
        for wt, linked, seed in rows:
            term = m*wt*(q if linked and lab[i] == lab[j] else 1)
            new = lab.replace(lab[i], lab[j]) if linked else lab
            results[0] += term
            if seed is not None:
                for ind, T in enumerate(targets, 1):
                    if any(new[seed] == new[t] for t in T):
                        results[ind] += term
    return [sp.Poly(sp.cancel(r), *gens) for r in results]


def digest(poly):
    data = Counter()
    for monomial, value in poly.terms():
        d = monomial[-1]
        if d > 14:
            raise ArithmeticError(d)
        for n in range(d, 15):
            data[monomial[:-1]+(n,)] += int(value)*comb(14-d, n-d)
    if min(data.values()) < 0:
        raise ArithmeticError('negative coefficient')
    entries = sorted((m,c) for m,c in data.items() if c != 0)
    return sha256(repr(entries).encode('ascii')).hexdigest()


def check():
    recorded = Path(__file__).with_name('verify.log').read_text().splitlines()
    for S in [(2, 3), (0, 2)]:
        Z, *free = direct(S, False)
        W, *wired = direct(S, True)
        F,G,U = [w*Z-f*W for w,f in zip(wired, free)]
        D = sp.Poly(k,*gens)*F*G-U**2
        for label, poly in zip(['F','G','-U','det'], [F,G,-U,D]):
            key = str(S)+' '+label+' '
            if not any(l.startswith(key) and l.endswith(digest(poly)) for l in recorded):
                raise ArithmeticError(key)
            print(key+'MATCH')
    print('PASS: all eight coefficient tables match the recorded integer calculation')


if __name__ == '__main__':
    check()
