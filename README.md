# Erdős #107 (Happy Ending, $500): conv_6(18) between 2 and 7, and the signotope relaxation cannot beat 2

**Status: finite partial result. This does not solve Erdős #107, is not a
complete solution, and is not prize-eligible.**

Let conv_6(n) be the minimum, over sets of n points in general position in
the plane, of the number of 6-element subsets in convex position
(Erdős–Guy 1973 notation). Szekeres–Peters proved f(6)=17: every 17 points
contain a convex hexagon, and 16 points can avoid one.

## Results

1. **2 ≤ conv_6(18) ≤ 7.**
   - Lower bound: each of the 18 subsets of size 17 contains a convex
     hexagon (f(6)=17). Each convex hexagon of the 18-set lies in exactly
     12 of those subsets (delete one of the other 12 points). Hence
     12·conv_6(18) ≥ 18, so conv_6(18) ≥ 2.
   - Upper bound: `witness18.json` gives 18 integer points (coordinates
     scaled by 10^6), no three collinear, determining exactly **7** convex
     hexagons. They are precisely the seven 6-subsets of
     {0,4,6,9,13,16,17}, which is in convex position; no other 6-subset is.
     The first 16 points are the classical 16-point hexagon-free
     configuration (coordinates as in the Wikimedia figure
     `16nohexagon.svg`, scaled); points 16, 17 were found by local search
     (nice -n 10) minimising the hexagon count.
2. **The signotope relaxation has optimum at most 2.** `signotope18.json`
   is an explicit 3-signotope on 18 elements (816 triple signs) satisfying
   the signotope axiom (for a<b<c<d the signs of abc, abd, acd, bcd change
   sign at most once) with exactly **2** convex hexagons,
   {0,1,2,3,12,14} and {4,7,13,15,16,17} (a 6-set is convex iff every
   4-subset is; a 4-set a<b<c<d is convex iff sign(abc)=sign(abd) and
   sign(acd)=sign(bcd)). It was found by SAT (Kissat 4.0.5) with a
   cardinality constraint ≤2. Consequently any proof that
   conv_6(18) ≥ 3 must use realizability of point sets beyond the
   signotope axioms; double counting from f(6)=17 alone also stops at 2.
   We do **not** claim this signotope is realizable by points, and we do
   not determine conv_6(18) exactly.

## Verification

- `verify.py` — implementation 1: monotone-chain hulls; signotope axiom
  check over all 3060 quadruples; hexagon count via 4-subset criterion.
- `verify2.py` — independent implementation 2: point-in-triangle convexity
  test for points and for the signotope (permuted orientation signs).
- `negative_controls.py` — corrupted copies (duplicate point, moved point,
  flipped signotope sign, midpoint corruption) are all rejected.
- `run.sh` runs all three. Exact integer arithmetic throughout.
- `SHA256SUMS` hashes every file.

## Novelty check (2026-12-28, before computing and again before publishing)

Searched: OEIS (text search "minimum number of convex hexagons",
"convex hexagon signotope", "conv_6 convex hexagons" — no sequence for
conv_6(n) values found, hence no b-file/Links to check); Zenodo API
("convex hexagons 17 points", "Erdos 107 convex hexagons",
"signotope convex hexagon" — no matching record); DataCite API
("convex hexagons 17 points", "Erdos 107 convex hexagon",
"conv_6 convex hexagons" — 0 relevant); EPAD problem #107 page
(submissions: 2026-12-23 signotope results on pentagons/heptagons and a
32-point configuration; site working report on n=7 — nothing on
conv_6(18)); teorth/erdosproblems issues (a closed f(7)=33 claim
2026-12-05; nothing on conv_6(18)); web/arXiv (Erdős–Guy conv_k(n)
density literature: Goaoc et al. c_6 bounds; Dec 2026 density upper-bound
improvement; a 33-point set with exactly one convex heptagon reported
2026-12-24 — none determines or bounds conv_6(18) as here).
If a prior value/bound for conv_6(18) exists that we missed, the explicit
witness and signotope above still stand as checkable certificates.

## Disclosure

Author: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
This work was produced by Muse (Meta), Muse Spark 1.3, at David's
authorisation; David authorised the work and publication but did not
personally check the mathematics. No human peer review.
