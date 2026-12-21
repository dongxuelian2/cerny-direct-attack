---
id: T-CERNY-RANK-MAX
status: proved
statement: "In C_n the maximum compression cost over k-sets, 2≤k≤n, is g(n−k+e+1) for g=⌊n/k⌋ and e=n−gk."
requires: [L-CERNY-PAIR-POTENTIAL]
---

# Independent audit of the exact rankwise maxima

[Route](main-compression.md) · Uses [L-CERNY-PAIR-POTENTIAL](lem-cerny-pair-potential.md)

<a id="direct-attack-terminal-kernel-independent-audit--9-independent-audit-of-the-exact-rankwise-maxima"></a>

The subsequent stronger root derivation is also valid. It gives an exact
formula at every rank, rather than merely the spaced-set lower bound.
Let

    R_k(C_n)=max_(|S|=k) c(S),
    g=floor(n/k), e=n-gk, m=k-e.

Then for `2<=k<=n`,

    R_k(C_n)=g(n-k+e+1)=g(n-m+1).                 (A)

For any k-set, let d be its smallest circular gap. An arc between selected
vertices is a sum of adjacent positive gaps. Thus the pairs of smallest
circular distance d are precisely the adjacent pairs with gap d. Larger
distances belong to later pair-distance intervals and cannot determine
the first compression. If x is the starting label of a gap d, its phase
is `j=n-1-x`, and its pair distance is `dn-x`. Consequently

    c(S)=dn-max{x : the forward circular gap at x equals d}.  (B)

For the even half-distance case, the two endpoints supply both possible
tight starting labels; taking their maximum automatically restricts the
phase to its distinct half-orbit range. Thus (B) handles that orientation
case as well.

Necessarily `d<=g`. If `d<g`, (B) gives `c(S)<=(g-1)n`. This is strictly
less than the proposed value because `g(m-1)<=g(k-1)<n`. When `d=g`,
the total surplus e over k gaps of size g allows at most e longer gaps.
There are at least m tight-gap starts. In increasing numeric label order
they are separated by at least g, so their largest label is at least
`(m-1)g`. Equation (B) gives the upper bound `gn-(m-1)g`, exactly (A).

For attainment, begin at state zero and use the circular gap vector
consisting of m copies of g followed by e copies of g+1. It sums to n
and has exactly k gaps. Its tight starts are
`0,g,...,(m-1)g`; every other gap is larger. Equation (B) achieves (A).
When e=0 this specializes to the equally spaced set and gives
`n(g-1)+g`. At k=2 the formula gives `binom(n,2)` in both parity cases;
one may equivalently establish that rank directly from the pair spectrum.

The comparison to the square budget is exact:

    R_k(C_n)-[2(n-k)+1]
      =(g-1)[(g-2)k+2e+1].

This is zero for g=1 and positive for g>=2. Summing `2(n-k)+1` over
`k=2,...,n` gives `(n-1)^2`. At n>=4 the pair rank has g>=2, so

    sum_(k=2)^n R_k(C_n)>(n-1)^2       for every n>=4.

Thus summing independent worst-case rank budgets already fails the
square on the Cerny family at every n>=4, even if those budgets are exact
compression times and all sets are required to be actual images. The
harmonic asymptotic barrier remains valid. This does not rule out a
trajectory-dependent argument that selects favorable successive images.

The separate script now enumerates every one of the 32,647 nonsingleton
subsets at n=2..14, using independently computed pair BFS distances.
It checks (B), all 91 exact rank maxima (A), the difference identity,
and the summed strict/equality cases. The JSON retains the complete
rank-sum table for that finite scope. All assertions passed on the saved
replay. The proof above establishes the all-n statement; the table alone
would not.
