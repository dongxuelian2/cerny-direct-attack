---
id: T-SINGLE-ANCHOR
status: proved
statement: "For C_n, n≥2, observing only 0 gives n−1, only n−1 gives 2n−3, and any single interior anchor gives n."
requires: [L-HIDDEN-ORBITS]
---

# A complete classification of one-anchor placements

[Route](main-anchors.md) · Uses [L-HIDDEN-ORBITS](lem-hidden-orbits.md)

<a id="anchors-layout-and-information-theorems--a-complete-classification-of-one-anchor-placements"></a>

Let B_{\{q\}}(n) record cardinality and just the member bit of q. Then

    B_{\{0\}}(n)=n-1;
    B_{\{n-1\}}(n)=2n-3;
    B_{\{q\}}(n)=n   for 1<=q<=n-2.

The first two statements hold for n>=2; the third for n>=3.

For q=0 the existing b chain proves n-1. For q=n-1 let v be its member bit.
The potential P(k,v)=2k-2-v for k>=2, and zero at k=1, is feasible: a can
change v by at most1; an ineffective b is a loop or changes v=1 to0;
an effective b sends (k,1) to(k-1,0), with potential drop1, including k=2.
At the full set its value is2n-3. A matching path starts with b, then
repeats a,b until a singleton: (k,0)->(k,1)->(k-1,0). The a witness
contains n-2 and excludes n-1; the b witness contains both endpoints.
They exist for every 2<=k<=n-1.

For an interior q, n-1 effective b letters alone cannot synchronize:
b preserves q membership, whereas a final effective b on a two-set must
use {0,n-1}, excluding q. Every path of length n-1 would have only those
effective b letters, so the lower bound is n. For the upper bound use b
edges from the full class to(k=2, marked=1), witnessed at each k>=3 by
sets containing {q,0,n-1}. Choose a two-set containing q but excluding
q-1; its a image has marked bit0. A final b edge is witnessed by{0,n-1}.
Total is n-2 initial b letters, one a, one final b. Such a two-set exists
because n>=3. Thus even one-anchor values depend on position.
