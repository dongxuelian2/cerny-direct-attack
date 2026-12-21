---
id: T-UNIFORM-RANK
status: proved
statement: "For a synchronizing DFA with strongly connected square-bounded quotient on m≥2 classes of equal size h≥2, any singular letter restriction of rank ≤2m+1 implies rt<(mh−1)²."
requires: [L-LOCAL-PROFILE]
---

# All-n exclusion of low class-restriction rank

[Route](main-quotients.md) · Uses [L-LOCAL-PROFILE](lem-local-profile.md)

<a id="direct-attack-return-monoid-independent-audit--4-all-n-exclusion-of-low-class-restriction-rank"></a>

**PROVED (paper).** Let A synchronize and its quotient be strongly
connected. Suppose its congruence is uniform with m>=2 classes of size
h>=2, and the quotient satisfies the square. If ANY letter has
a singular restriction of rank r<=2m+1 on ANY class, then

    rt(A) <= m(m-1)+1
             +m[binom(h+1,3)-binom(h-r+2,3)] < (mh-1)^2. (D)

The graph J can be disconnected. The restriction rank is measured on
one h-class, and is not the letter's rank on the full mh-state DFA.

The non-strict bound is (B) with L=1 and the telescoping binomial sum.
It remains to prove strictness for all integers m,h. The budget increases
with r. If h<=2m+2, use r<=h-1; its maximum is
`(m-1)^2+m binom(h+1,3)`. Its square gap equals

    m(h-1)[(h+1)(6m-h)-12]/6.

For 2<=h<=2m+2, the concave product `(h+1)(6m-h)` is bounded below
by the smaller of its two endpoint values, `18m-6` and
`8m^2+8m-6`. Both exceed 12 for m>=2. The gap is strictly positive.

If h>=2m+2, use r<=2m+1. Direct summation gives

    sum_(k=2)^(2m+1) binom(h-k+2,2)
       =m h^2-2m^2 h+m(4m^2-1)/3.

The square gap in (D) at this maximal r is

    2m(m^2-1)h+m-(4m^4+2m^2)/3.

It increases with h. At h=2m+2 it is
`m(8m^3+12m^2-14m-9)/3`, strictly positive for m>=2. This proves
(D) for every size, with no finite size assumption.

In particular, EVERY singular letter restriction in a state-minimal
counterexample with a uniform congruence must have rank at least
2m+2. This adds a local-rank barrier to the existing h>=6m restriction
and the SCC conditions. For m=2 it prohibits all singular ranks 1,...,5
on either class, regardless of how large h is. Equation (C) is the
stronger length-sensitive constraint for actual words, including those
that leave and revisit a bijective-edge SCC.

The counterexample corollary uses the complete strong-connectivity
reduction in [Necessary conditions, with quantifiers kept explicit](lem-minimal-counterexample.md#direct-attack-minimal-counterexample): state minimality forces the base
DFA to be strongly connected, so every quotient is strongly connected.
A square quotient without the routing hypothesis is not sufficient for
the arbitrary-source-class theorem.

This rank barrier covers alphabets whose full-DFA letters have large
rank. In the equal-two-class boundary family, both letters have full
rank h, but a has rank two on C; J is disconnected and (D) still applies.
For example h=13 gives n=26 and full letter ranks 13, despite local rank
two. The saved boundary controls explicitly check this distinction.

The threshold 2m+1 is the largest FIXED r for which this unsaved Frankl
budget can give an all-h exclusion. At r=2m+2 its h^2 coefficient is
`m(r-1)/2=m^2+m/2`, exceeding the square's m^2 coefficient. The saved
large-h controls show this budget failure. This is a limitation of the
bound; it is not a realizable automaton counterexample and does not
refute a stronger theorem using several terminal kernels or actual
trajectory restrictions.
