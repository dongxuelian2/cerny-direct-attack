---
id: T-UNIFORM-COVER
status: proved
statement: "For m≥4,n≥2m,h≥1 in strongly connected synchronizing DFAs, τ(P_h)≥m implies c(S)≤h+2m−2 for every (n−m)-set."
requires: [L-CRITICAL-CYCLE, L-CYCLE-PRESERVATION, L-SHORT-SPAN]
---

# Uniform compression consequence

[Route](main-cover.md) · Uses [L-CRITICAL-CYCLE](lem-critical-cycle.md), [L-CYCLE-PRESERVATION](lem-cycle-preservation.md), [L-SHORT-SPAN](lem-short-span.md)

<a id="problem4-odd-cycle-span-refinement--uniform-compression-consequence"></a>

Let m>=4, n>=2m, h>=1. In a strongly connected synchronizing n-state
automaton, if the short-pair graph P_h has cover number at least m,
every (n-m)-set compresses within h+2m-2 letters.

If the cover number exceeds m there is no independent (n-m)-set and
compression takes at most h. Otherwise the independent sets of this
size are maximum and their row rank D is at most 2m-1. When D<=2m-2,
[Short-pair span pruning for Problem 4](lem-short-span.md#problem4-short-pair-span) gives the conclusion because D<n.

In the remaining case D=2m-1, the equality analysis of that rank lemma
forces U=C of size m and B=N_I(U) of size m-1. The alternative sizes
m,m give the smaller rank m+1<2m-1 and are excluded. All vertices
outside C union B are isolated. The graph on these 2m-1 variable vertices
has independence number m-1 and full maximum-set row rank 2m-1; its
fixed isolated coordinates are recovered from the core sum divided by
m-1. The preceding graph classification makes it the odd cycle C_(2m-1).

Suppose compression needed at least h+2m-1. Every image through depth
2m-2 would be an independent (n-m)-set, hence belong to the cycle's
2m-1-member family with all isolated vertices. The image families grow
strictly at each depth before compression, since a plateau gives an
invariant family of nonsingleton sets, incompatible with synchronization.
Through depth 2m-3 there are at least 2m-2 distinct members. Every letter
maps them into the same family by depth 2m-2, and its kernel is contained
in P1 subset P_h. The odd-cycle transformation lemma, with k=m-1>=3,
makes every letter a permutation, contradicting synchronization. This
proves the bound.

Equivalently, compression length at least h+2m-1 forces cover(P_h)<=m-1.
For m=4 this yields cover(P_h)<=3 at every h<=L-7 for a set whose
shortest compression has length L. In particular the accepted target-
twelve cut at h=5 now has a paper proof of the transformation step.
This is a necessary condition, not an exact value for F.
