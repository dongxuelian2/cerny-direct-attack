---
id: L-CERNY-SPECTRUM
status: proved
statement: "On C_n every pair distance from 1 through binom(n,2) occurs exactly once, with distance (r−1)n+1+j for the j-th backward rotation of {r−1,n−1} in its orbit."
requires: [D-ACTIONS]
---

# Exact barrier to terminal-window and rankwise worst-case budgets

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-terminal-window-cerny-barrier"></a>
<a id="direct-attack-terminal-window-cerny-barrier--exact-barrier-to-terminal-window-and-rankwise-worst-case-budgets"></a>

Date: 2026-10-01. **PROVED (paper)**. This is a reconstruction on
the classical Cerny family and an audit of the NEW terminal-window
method. No novelty or **FORMALLY VERIFIED** claim is made. The
unrestricted Cerny conjecture remains **OPEN**.

Let C_n have Q={0,...,n-1}, a:q->q+1 modulo n and b:n-1->0,
with b fixing all other states. Assume n>=2. For a pair P let
d(P) be its exact shortest merging length.

<a id="direct-attack-terminal-window-cerny-barrier--1-exactly-one-pair-at-every-distance"></a>
## 1. Exactly one pair at every distance

Put N=binom(n,2). For r=1,...,floor(n/2) set

    E_r={r-1,n-1},
    ell_r=n, except ell_(n/2)=n/2 when n is even,
    P_(r,j)=E_r a^(-j),  0<=j<ell_r.

These are the distinct a-orbits, classified by their shorter
circular separation r. They partition all unordered pairs. Exactly,

    d(P_(r,j))=(r-1)n+1+j.                              (1)

Here negative powers only specify states; the resetting words below
use positive a powers. To prove (1), assign the displayed value D
to each pair and zero to singletons. For j>0, a sends P_(r,j) to
P_(r,j-1), lowering D by one. For j=0, a sends it to the last
pair of its SAME orbit, so D(P)<=1+D(Pa) still holds.

Letter b fixes pairs not containing n-1. If it acts on E_r, then
r1 collapses and for r>=2 the result {0,r-1} is the last pair of
orbit r-1. Its value is (r-1)n, exactly one below D(E_r).
The only other n-1-containing pair in orbit r is {n-1-r,n-1},
at j=r. It is distinct from E_r unless r=n/2. Its b-image is
{0,n-1-r}. If r<floor(n/2), this is in orbit r+1 at j=r,
with larger D. The same is true for r=n/2-1 with n even.
If n=2r+1 and r is the last orbit, the b-image is the last pair
{0,r} of that SAME orbit, with value rn, again not smaller than
D(P)-1. Therefore

    D(P)<=1+D(Pa),  D(P)<=1+D(Pb)

for every pair. Telescoping along any merging word proves the lower
bound d(P)>=D(P). Conversely apply a^j b, then recursively merge
the last pair of orbit r-1; its length is j+1+(r-1)n. For r1
the pair collapses directly. This proves the upper bound and (1).

Consequently the exact pair distances are a permutation of
1,2,...,N. In particular the terminal graph F(b) of pairs merged
within b letters has

    |F(b)|=min(b,N).                                    (2)
