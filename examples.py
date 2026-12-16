"""Independent direct checks of selected graphs, not part of the proof.
Only integers. All activities and q expressed with a common denominator.
"""
from itertools import combinations
from collections import Counter


def graph(*bags):
    return sorted({ij for bag in bags for ij in combinations(sorted(bag),2)})


def run(name, n, edges, probe, p, r, phase):
    # z_i = integer / r, q=p/r. Every weight scaled by r^(n+m).
    pairs = list(combinations(range(n),2))
    m = len(edges)
    if probe not in edges:
        raise ValueError(probe)
    z = [1+(i*17+phase*7+i*i*3)%37 for i in range(m)]
    dist = Counter()
    def visit(i, ids, wt, state):
        if i == m:
            h = len(set(ids))
            dist[state,ids] += wt*p**h*r**(n-h)
            return
        u,v = edges[i]
        visit(i+1, ids, wt*r, state)
        visit(i+1, ids.replace(ids[u], ids[v]), wt*z[i], state or edges[i]==probe)
    visit(0,''.join(map(chr,range(n))),1,False)
    total = [0,0]
    singles = [[0]*len(pairs) for _ in range(2)]
    both = Counter()
    for (state, lab), val in dist.items():
        total[state] += val
        active = [i for i,(u,v) in enumerate(pairs) if lab[u]==lab[v]]
        for i in active:
            singles[state][i] += val
        for i,j in combinations(active,2):
            both[state,i,j] += val
    checks = chords = 0
    for i,j in combinations(range(len(pairs)),2):
        a,b = (singles[s][i] for s in range(2))
        c,d = (singles[s][j] for s in range(2))
        h,l = both[0,i,j],both[1,i,j]
        Z,W = total
        if (Z+W)*(h+l) < (a+b)*(c+d):
            raise ArithmeticError('covariance')
        checks += 1
        if name=='shortcut' and len(set(pairs[i]+pairs[j]))==4 and all(
                len(set(uv).intersection(probe))==1 for uv in [pairs[i],pairs[j]]):
            if min(Z*h-a*c, W*l-b*d, Z*l+W*h-a*d-b*c)<0:
                raise ArithmeticError('shortcut')
            chords += 1
    if name!='shortcut':
        if any(a*total[1]>b*total[0] for a,b in zip(*singles)):
            raise ArithmeticError('leaf edge')
    print(name, str(p)+'/'+str(r), 'subsets',2**m,'pair tests',checks,
          'shortcut triples',chords,'leaf comparisons',len(pairs) if name!='shortcut' else 0)


if __name__=='__main__':
    chain = graph((0,1,2,3),(2,3,4,5),(4,5,6,7))
    for phase,(p,r) in enumerate([(1,97),(2,5),(96,97)]):
        run('chain',8,chain,(0,1),p,r,phase)
        run('shortcut',8,chain+[(0,7)],(0,7),p,r,phase)
        run('fork',9,graph((0,1,2,3),(2,3,4,5),(2,3,6,7),(6,7,8)),(0,1),p,r,phase)
        mixed=graph((0,1,2,3),(2,3,4),(2,4,5,6),(3,4,7,8))
        run('mixed',9,[uv for uv in mixed if uv not in [(0,1),(2,4),(4,8)]],(0,2),p,r,phase)
    print('PASS')
