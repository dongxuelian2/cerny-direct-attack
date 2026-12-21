---
id: T-FIBER-ENVELOPE
status: proved
statement: "For a strongly connected synchronizing DFA with a nontrivial s-class congruence of minimum size b, the Fiber–Frankl term Σ_j J_b(c_j) is at most (5/96)n³. The quotient lift adds rt(A/σ)+s−1."
requires: [L-LOCAL-PROFILE, L-SHORT-RETURN-LIFT]
---

# The RV26 residual core and fibre envelope

[Route](main-rv26.md) · Uses [L-LOCAL-PROFILE](lem-local-profile.md), [L-SHORT-RETURN-LIFT](lem-short-return-lift.md)

<a id="direct-attack-rv26-structural-reductions"></a>
<a id="direct-attack-rv26-structural-reductions--rv26-synthesis-and-structural-complexity-reductions"></a>

**PROVED (paper) for all theorems below; finite witnesses COMPUTATIONALLY VERIFIED.**
This section synthesizes the residual-core structure theorem of Rodaro and
Venturi ([arXiv:2612.02285](https://arxiv.org/abs/2612.02285), hereafter RV26)
with the congruence quotient lifts, bijective-return monoids, and
obstruction families of this repository. All finite-domain invariants,
entropy strip inequalities, packing state floors, quadratic lifts, and
obstruction classifications are replayed by
`py run.py script scripts/direct_attack/check_rv26_structural_reductions.py`
using [`rv26_invariants.py`](../scripts/direct_attack/rv26_invariants.py).

Throughout, `A=(Q,Sigma,delta)` is an `n`-state synchronizing DFA (`n>=2`)
acting on the right, `M(A)` is its transition monoid, `V=Aug_C(Q)` is the
complex augmentation module (`dim V = n-1`), and `rt(A)` counts original
alphabet letters. Every statement distinguishes formal proof on paper from
bounded finite verification; unrestricted Cerny remains **OPEN**.

<a id="direct-attack-rv26-cubic-reduction"></a>
## 1. Sharpened cubic reductions and non-simple Fibre--Frankl envelope

<a id="direct-attack-rv26-cubic-reduction--fibre-frankl"></a>
### 1.1 Fibre--Frankl compression and the 5/96 cubic envelope

Let `sigma` be a proper nontrivial congruence of a strongly connected
synchronizing `n`-state DFA `A`, with `s=|Q/sigma|` classes of sizes
`c_1,...,c_s` and minimum class size `b = min_j c_j`. Define
`J_b(c) = binom(c+1,3) - binom(c-b+2,3)` (understanding `binom(m,k)=0` for
`m<k`, so `J_1(c)=0`). Then
```text
rt(A) <= rt(A/sigma) + (s-1) + sum_j J_b(c_j).                      (FF1)
```

*Proof.* First apply a shortest reset word of `A/sigma`, then route the
resulting singleton class of `A/sigma` along a shortest quotient path of length
at most `s-1` (available by strong connectivity) to a minimum class of size
`b`. Every subsequent word keeps the image inside one congruence class. When
compressing a current image `S` of size `k` (`2<=k<=b`) via a shortest
rank-lowering word of length `L`, each proper prefix `i=0,...,L-1` maps `S` to
a `k`-set `S_i` inside one `sigma`-class, and a final merged pair pulls back
to `P_i subset S_i` inside the same class. If `P_i subset S_j` for some
`j<i`, replacing the suffix after `j` by the suffix from `i` shortens the
compression word. Choosing general-position vectors in dimension `c-k+2` for
each class of size `c>=k` and pairing `P_i` against the exterior product of
the class complement of `S_i` yields a triangular evaluation matrix inside
that class, bounding occurrences in that class by `binom(c-k+2,2)`. Summing
over `k=2,...,b` (skipping ranks passed over in one step) telescopes to
`sum_j J_b(c_j)`.

For fixed `n, b>=2`, keeping one size-`b` class and repeatedly merging pairs of
remaining classes increases each `k`-term by `xy - binom(k-1,2) > 0` for
`x,y>=b`, so the exact discrete maximum equals
```text
G_n(b) = binom(b+1,3) + binom(n-b+1,3) - binom(n-2b+2,3),            (FF2)
```
whose first difference in `b` is `4b^2 - 3nb + (n^2+n)/2`. For `n>=8` the
unique maximizing integer (up to a boundary zero-difference tie) is
`ceil((3n - sqrt(n^2-8n))/8)`, and for `n=2,...,7` the maxima are
`0,0,2,4,8,13`. Passing to the continuous envelope `beta = b/n in [0,1/2]`
with `L_b(c) = [c^3-(c-b)^3]/6 >= J_b(c)`, merging non-minimum classes gains
`6bxy - b^3 > 0`, giving
```text
sum_j J_b(c_j) <= n^3 F(beta),    F(beta) = (8*beta^3 - 9*beta^2 + 3*beta)/6 <= 5/96,
```
with unique maximum `5/96` at `beta=1/4`. By comparison with RV26 Lemma 8.4,
`psi(beta) - F(beta) = beta^2(3-2*beta)/6 > 0` for all `beta in (0,1/2]`.

*Elimination of non-simple minimal cubic violations.* Fix any `a > 5/96`.
Then there exist `C >= 1` and `n_0(a)` such that any minimal-state strongly
connected counterexample to `f(n) = a*n^3 + C*n^2` is simple. Indeed, for any
nontrivial congruence of `A`:
- if `b=1`, `(FF1)` gives `rt(A) <= f(n-1) + n - 2 < f(n)` for large `n`;
- choosing integer `B` with `a/B^3 < (a - 5/96)/2`, if `b >= B` then `s <= n/B`
  and `f(s) + s + sum_j J_b(c_j) <= (a/B^3 + 5/96)n^3 + C(n/B)^2 + n < f(n)`;
- if `2 <= b < B`, then `s <= n/2` and `sum_j J_b(c_j) <= B binom(n,2)`, so
  `f(s) + s + sum_j J_b(c_j) <= a*n^3/8 + C*n^2/4 + O(n^2) < f(n)`.
A large enough `C` covers `n < n_0(a)` via Pin--Frankl's bound
`binom(n+1,3) - 1`. (Standalone non-simple automata inherit any cubic lower
coefficient of all SC DFAs by duplicating one state with redirected entry; the
`5/96` improvement concerns minimal violations.)

For a state-minimal counterexample to the **quadratic** conjecture `(n-1)^2`,
state minimality supplies `rt(B_C) <= (b-1)^2` for the minimum-class return
monoid `B_C` (since `b < n`) alongside the short-return cutoff `n-b+1`
([Short first returns](thm-short-class-returns.md#direct-attack-short-return-quotient-lift)), giving
the conditional suffix bound
`min{sum_j J_b(c_j), (n-b+1)(b-1)^2} <= n^3 max_{0<=beta<=1/2} min{F(beta), (1-beta)beta^2} = (1-beta_*)beta_*^2 n^3 + O(n^2)`,
where `beta_* = (15 - sqrt(57))/28` and `(1-beta_*)beta_*^2 = 0.051959633791...`.

## Verification sources

- [check_rv26_structural_reductions.py](../scripts/direct_attack/check_rv26_structural_reductions.py)
