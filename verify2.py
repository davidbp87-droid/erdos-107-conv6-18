import itertools, json
# Implementation 2 (independent): point-in-triangle convexity; orientation-sign recount
pts=[tuple(p) for p in json.load(open('witness18.json'))['points']]
def orient(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def convex(S):
    for i in S:
        others=[j for j in S if j!=i]
        for tri in itertools.combinations(others,3):
            signs=[orient(pts[tri[0]],pts[tri[1]],pts[i]),
                   orient(pts[tri[1]],pts[tri[2]],pts[i]),
                   orient(pts[tri[2]],pts[tri[0]],pts[i])]
            if all(s>0 for s in signs) or all(s<0 for s in signs): return False
            if 0 in signs: return False
    return True
hexes=[s for s in itertools.combinations(range(18),6) if convex(s)]
print('impl2 convex_hexagons',len(hexes),hexes); assert len(hexes)==7
assert all(orient(pts[a],pts[b],pts[c])!=0 for a,b,c in itertools.combinations(range(18),3))
# signotope recount via x-order cup/cap-free criterion: 6-set convex iff no 4-subset has a point inside triangle of others, in sign terms
d=json.load(open('signotope18.json')); O={tuple(t):s for t,s in zip(d['triples'],d['signs'])}
def osign(a,b,c):
    if a<b<c: return O[a,b,c]
    # permute with sign
    p=[a,b,c]; inv=sum(1 for i in range(3) for j in range(i+1,3) if p[i]>p[j])
    return O[tuple(sorted(p))]*(-1 if inv%2 else 1)
def sconv(S):
    for i in S:
        for tri in itertools.combinations([j for j in S if j!=i],3):
            signs=[osign(tri[0],tri[1],i),osign(tri[1],tri[2],i),osign(tri[2],tri[0],i)]
            if all(s>0 for s in signs) or all(s<0 for s in signs): return False
    return True
shex=[s for s in itertools.combinations(range(18),6) if sconv(s)]
print('impl2 signotope_convex_hexagons',len(shex),shex); assert len(shex)==2
print('VERIFY2 OK')
