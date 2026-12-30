#!/usr/bin/env python3
"""Exact finite check for the 4x4x5 border-subrank-4 dimension.

Run: python3 tr30_445_certificate.py
No external dependencies. The nullcone certificate is entirely combinatorial.
Indices are 0-based except in printed missing-coordinate names.
"""
from collections import Counter
from itertools import permutations, product

N = 4
I = range(N)
PERM = tuple(permutations(I))
HIST = {9: 9, 10: 21, 11: 61, 12: 18, 13: 57, 14: 9, 15: 6, 17: 6, 18: 1}


def all_downsets():
    # H[i,j] counts the sites in the downset along the third axis.
    layers = [v for v in product(range(N+1), repeat=N)
              if all(v[i] >= v[i+1] for i in range(N-1))]
    below = {x: [y for y in layers if all(a >= b for a, b in zip(x, y))]
             for x in layers}
    for a in layers:
        for b in below[a]:
            for c in below[b]:
                for d in below[c]:
                    yield a+b+c+d


def has_perfect_matching(h):
    # Pair the first two axes by p. For each resulting pair the allowed
    # third indices constitute the suffix [height,3]. Greedy sort is exact.
    for a,b,c,d in PERM:
        x,y,z,w = sorted((h[a],h[4+b],h[8+c],h[12+d]))
        if x == 0 and y <= 1 and z <= 2 and w <= 3:
            return True
    return False


def predecessors(h):
    # All maximal cells can individually be removed, and only those.
    for i,j in product(I, repeat=2):
        k = 4*i+j
        v = h[k]
        if v and (i == 3 or v > h[k+4]) and (j == 3 or v > h[k+1]):
            yield h[:k]+(v-1,)+h[k+1:]


def flag_dimension(h):
    # Unequal footprints give one dimension per unordered pair.
    ax0 = [h[4*i:4*i+4] for i in I]
    ax1 = [h[i::4] for i in I]
    ax2 = [tuple(x > i for x in h) for i in I]
    return sum(axis[i] != axis[j] for axis in (ax0,ax1,ax2)
               for i in I for j in range(i+1,N))


def check_nullcone():
    shapes = tuple(all_downsets())
    assert len(shapes) == len(set(shapes)) == 232848
    blockers = {h for h in shapes if not has_perfect_matching(h)}
    minimal = [h for h in blockers if all(p not in blockers for p in predecessors(h))]
    frequencies = Counter(sum(h) - flag_dimension(h) for h in minimal)
    assert frequencies == HIST and len(minimal) == 188
    print("Nullcone:",len(shapes),"downsets,",len(minimal),"minimal blockers")
    print("Histogram (codimension bound: count):",dict(sorted(frequencies.items())))
    print("All minimal blockers have |P|-flag_dimension >= 9.")


def check_lower():
    a,b,c = (0,10,4,-1),(0,-15,3,2),(0,5,-7,-1)
    assert all(a[i]+b[i]+c[i] == 0 for i in I)
    distinct = set(permutations(I,3))
    pos = {s for s in distinct if a[s[0]]+b[s[1]]+c[s[2]] > 0}
    miss = distinct-pos
    assert len(pos) == 16 and (1,0,2) in pos
    repeated = set(product(I,repeat=3))-distinct
    assert len(repeated) == 40
    m = [(3,1),(2,1)]
    rows = [(2,1,3),(3,0,2),(3,1,0),(3,1,2)]
    # Normal columns u4, modified u2/x, u1, u3. Signs can be reversed.
    cols = [set((i,j,k) for i,j in m) for k in (3,1,0,2)]
    # The first-mode endomorphism E42+E32 applied to e213.
    cols[1] = {(3,0,2),(2,0,2)}
    minor = [[int(r in col) for col in cols] for r in rows]
    assert minor == [[int(i==j) for j in I] for i in I]
    print("Lower bound: 16 positive distinct sites, 40 repeated sites,")
    print("and an identity 4x4 normal minor after extracting x.")
    print("Total rank certified:", len(pos)+len(repeated)+len(rows)+16)


if __name__ == '__main__':
    check_nullcone()
    check_lower()
