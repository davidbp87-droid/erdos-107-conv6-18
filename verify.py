import itertools, json, sys
# Implementation 1: monotone-chain hulls for points; signotope axiom + quad-pattern count
def hullsize(q):
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    q=sorted(q); lo=[]; up=[]
    for p in q:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(q):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return len(set(lo+up))
pts=[tuple(p) for p in json.load(open('witness18.json'))['points']]
assert len(pts)==18 and len(set(pts))==18
coll=[t for t in itertools.combinations(range(18),3)
      if (pts[t[1]][0]-pts[t[0]][0])*(pts[t[2]][1]-pts[t[0]][1])==(pts[t[1]][1]-pts[t[0]][1])*(pts[t[2]][0]-pts[t[0]][0])]
hexes=[s for s in itertools.combinations(range(18),6) if hullsize([pts[i] for i in s])==6]
print('points',len(pts),'collinear_triples',len(coll),'convex_hexagons',len(hexes))
print('hexagons',hexes)
assert not coll and len(hexes)==7
# signotope
d=json.load(open('signotope18.json')); n=d['n']
O={tuple(t):s for t,s in zip(d['triples'],d['signs'])}
assert len(O)==816 and all(s in (1,-1) for s in O.values())
bad=0
for a,b,c,e in itertools.combinations(range(n),4):
    s=[O[a,b,c],O[a,b,e],O[a,c,e],O[b,c,e]]
    if sum(s[i]!=s[i+1] for i in range(3))>=2: bad+=1
print('signotope_axiom_violations',bad); assert bad==0
def quadconv(q):
    a,b,c,e=q; s=[O[a,b,c],O[a,b,e],O[a,c,e],O[b,c,e]]
    return s[0]==s[1] and s[2]==s[3]
shex=[s for s in itertools.combinations(range(n),6)
      if all(quadconv(q) for q in itertools.combinations(s,4))]
print('signotope_convex_hexagons',len(shex)); print('signotope_hexagons',shex)
assert len(shex)==2
print('VERIFY OK')
